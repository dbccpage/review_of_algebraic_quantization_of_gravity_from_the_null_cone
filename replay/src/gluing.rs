//! Gaussian gluing with endpoints left open, plus the independent operation
//! of closing the trace. Finite positive Euclidean Hessian sector of (D.8).
use crate::finite;
use nalgebra::{Cholesky, DMatrix, DVector, Dyn};
use std::f64::consts::TAU;
type M = DMatrix<f64>;
type V = DVector<f64>;

fn positive(a: &M) -> Result<Cholesky<f64, Dyn>, String> {
    if a.nrows() == 0
        || !a.is_square()
        || !a.iter().all(|z| z.is_finite())
        || (a - a.transpose()).norm() > 1e-12 * a.norm()
    {
        return Err("invalid symmetric Gaussian form".into());
    }
    ((a + a.transpose()) * 0.5)
        .cholesky()
        .ok_or_else(|| "Gaussian integral has a zero or negative direction".into())
}

// Resolution for cancelling endpoint blocks in a dense n-dimensional form.
fn endpoint_resolution(left: &M, right: &M, cross: &M) -> f64 {
    let block_scale = left.amax().max(right.amax()).max(cross.amax());
    32.0 * f64::EPSILON * left.nrows() as f64 * block_scale
}

// Check whether the Hessian stays positive at the resolution of its input blocks.
// The shifted form only tests the margin. Integrate using the original Hessian.
fn positive_at_resolution(
    form: &M,
    resolution: f64,
    integral: &str,
) -> Result<Cholesky<f64, Dyn>, String> {
    let mut shifted = form.clone();
    for i in 0..shifted.nrows() {
        shifted[(i, i)] -= resolution;
    }
    positive(&shifted).map_err(|_| {
        format!("{integral} is nonpositive or its positivity is unresolved at endpoint precision")
    })?;
    positive(form)
}

#[derive(Clone)]
pub struct Kernel {
    left: M,
    right: M,
    cross: M,
    j_left: V,
    j_right: V,
    log_norm: f64,
    // Exact coordinate translations of the quadratic action on every input slice.
    free_axes: Vec<bool>,
    endpoint_resolution: f64,
}
impl Kernel {
    /// One time slice of the Euclidean action with endpoint trapezoidal
    /// potential. Mass is positive definite, K is symmetric. A negative
    /// direction in a subsequent integral is rejected at that integral.
    pub fn time_slice(mass: &M, k: &M, source: &V, delta: f64, hbar: f64) -> Result<Self, String> {
        let chol = positive(mass)?;
        let n = mass.nrows();
        if k.shape() != mass.shape()
            || source.len() != n
            || !source.iter().chain(k.iter()).all(|x| x.is_finite())
            || (k - k.transpose()).norm() > 1e-12 * k.norm()
            || !(delta > 0.0 && delta.is_finite() && hbar > 0.0 && hbar.is_finite())
        {
            return Err("invalid Gaussian time slice".into());
        }
        let cross = mass / (delta * hbar);
        let left = &cross + k * (delta / (2.0 * hbar));
        let j = source * (delta / (2.0 * hbar));
        let log_norm = 0.5 * (chol.ln_determinant() - n as f64 * (TAU * hbar * delta).ln());
        let free_axes = (0..n)
            .map(|i| (0..n).all(|j| k[(i, j)] == 0.0 && k[(j, i)] == 0.0))
            .collect();
        Ok(Self {
            free_axes,
            endpoint_resolution: endpoint_resolution(&left, &left, &cross),
            right: left.clone(),
            left,
            cross,
            j_left: j.clone(),
            j_right: j,
            log_norm: finite(log_norm, "slice normalization")?,
        })
    }

    pub fn glue(&self, next: &Self) -> Result<Self, String> {
        if self.right.shape() != next.left.shape() {
            return Err("incompatible cut dimensions".into());
        }
        // Both endpoints can already be Schur complements of earlier cuts.
        let inherited_resolution = self.endpoint_resolution + next.endpoint_resolution;
        let shared = &self.right + &next.left;
        let chol =
            positive_at_resolution(&shared, inherited_resolution, "shared Gaussian boundary")?;
        let j = &self.j_right + &next.j_left;
        let linear = chol.solve(&j);
        let right_solve = chol.solve(&next.cross);
        let left = &self.left - &self.cross * chol.solve(&self.cross.transpose());
        let right = &next.right - next.cross.transpose() * &right_solve;
        let cross = &self.cross * right_solve;
        let n = j.len() as f64;
        Ok(Self {
            free_axes: self
                .free_axes
                .iter()
                .zip(&next.free_axes)
                .map(|(&a, &b)| a && b)
                .collect(),
            endpoint_resolution: inherited_resolution + endpoint_resolution(&left, &right, &cross),
            left: (&left + left.transpose()) * 0.5,
            right: (&right + right.transpose()) * 0.5,
            cross,
            j_left: &self.j_left + &self.cross * &linear,
            j_right: &next.j_right + next.cross.transpose() * &linear,
            log_norm: finite(
                self.log_norm
                    + next.log_norm
                    + 0.5 * (n * TAU.ln() - chol.ln_determinant() + j.dot(&linear)),
                "glued normalization",
            )?,
        })
    }

    pub fn repeat(&self, n: usize) -> Result<Self, String> {
        if n == 0 {
            return Err("at least one slice required".into());
        }
        let mut remaining = n;
        let mut power = self.clone();
        let mut result: Option<Self> = None;
        while remaining > 0 {
            if remaining % 2 == 1 {
                result = Some(match result {
                    None => power.clone(),
                    Some(prev) => prev.glue(&power)?,
                });
            }
            remaining /= 2;
            if remaining > 0 {
                power = power.glue(&power)?;
            }
        }
        Ok(result.unwrap())
    }

    pub fn log_amplitude(&self, x: &V, y: &V) -> Result<f64, String> {
        if x.len() != self.left.nrows() || y.len() != self.right.nrows() {
            return Err("boundary vector dimension mismatch".into());
        }
        finite(
            self.log_norm - 0.5 * (x.dot(&(&self.left * x)) + y.dot(&(&self.right * y)))
                + x.dot(&(&self.cross * y))
                + self.j_left.dot(x)
                + self.j_right.dot(y),
            "boundary amplitude",
        )
    }

    pub fn log_trace(&self) -> Result<f64, String> {
        // A linear source along a flat real direction still gives a divergent integral.
        if self.free_axes.iter().any(|&flat| flat) {
            return Err("closed Gaussian has a translational zero mode".into());
        }
        let closed = &self.left + &self.right - &self.cross - self.cross.transpose();
        let chol = positive_at_resolution(&closed, self.endpoint_resolution, "closed Gaussian")?;
        let j = &self.j_left + &self.j_right;
        finite(
            self.log_norm
                + 0.5
                    * (j.len() as f64 * TAU.ln() - chol.ln_determinant() + j.dot(&chol.solve(&j))),
            "Gaussian trace",
        )
    }
}

#[derive(Debug)]
pub struct BoundaryProjection {
    /// Log of the norm squared, from sewing the kernel to its reflection.
    pub log_double: f64,
    /// Normalized amplitudes on the supplied left and right oscillator bases.
    pub coefficients: M,
    pub retained_probability: f64,
}

impl Kernel {
    /// Compute (5.70)–(5.73) on a two-boundary oscillator cylinder. Obtain
    /// the double by cyclic Gaussian integration. Separately integrate the
    /// open kernel against product Hermite wavefunctions, using their
    /// generating function; the finite projection may miss part of the norm.
    pub fn boundary_projection(
        &self,
        widths: [f64; 2],
        levels: [usize; 2],
    ) -> Result<BoundaryProjection, String> {
        if self.left.nrows() != 1
            || widths.iter().any(|x| !x.is_finite() || *x <= 0.0)
            || levels.contains(&0)
        {
            return Err(
                "need a scalar kernel, positive oscillator widths and nonempty cutoffs".into(),
            );
        }
        let reflected = Self {
            left: self.right.clone(),
            right: self.left.clone(),
            cross: self.cross.transpose(),
            j_left: self.j_right.clone(),
            j_right: self.j_left.clone(),
            log_norm: self.log_norm,
            free_axes: self.free_axes.clone(),
            endpoint_resolution: self.endpoint_resolution,
        };
        let log_double = self.glue(&reflected)?.log_trace()?;
        let b = M::from_row_slice(
            2,
            2,
            &[
                self.left[(0, 0)] + widths[0],
                -self.cross[(0, 0)],
                -self.cross[(0, 0)],
                self.right[(0, 0)] + widths[1],
            ],
        );
        let chol = positive(&b)?;
        let j = V::from_vec(vec![self.j_left[0], self.j_right[0]]);
        let scaling = M::from_diagonal(&V::from_vec(
            widths.iter().map(|x| (2.0 * x).sqrt()).collect(),
        ));
        let mu = &scaling * chol.solve(&j);
        let p = &scaling * chol.solve(&scaling) - M::identity(2, 2);
        let vacuum = self.log_norm
            + TAU.ln()
            + 0.25 * (widths[0].ln() + widths[1].ln() - 2.0 * std::f64::consts::PI.ln())
            + 0.5 * (j.dot(&chol.solve(&j)) - chol.ln_determinant() - log_double);
        let [left, right] = levels;
        let mut c = M::zeros(left, right);
        c[(0, 0)] = vacuum.exp();
        for n in 0..right - 1 {
            let lower = if n == 0 {
                0.0
            } else {
                (n as f64).sqrt() * c[(0, n - 1)]
            };
            c[(0, n + 1)] = (mu[1] * c[(0, n)] + p[(1, 1)] * lower) / ((n + 1) as f64).sqrt();
        }
        for m in 0..left - 1 {
            for n in 0..right {
                let a = if m == 0 {
                    0.0
                } else {
                    (m as f64).sqrt() * c[(m - 1, n)]
                };
                let b = if n == 0 {
                    0.0
                } else {
                    (n as f64).sqrt() * c[(m, n - 1)]
                };
                c[(m + 1, n)] =
                    (mu[0] * c[(m, n)] + p[(0, 0)] * a + p[(0, 1)] * b) / ((m + 1) as f64).sqrt();
            }
        }
        let retained_probability = finite(c.norm_squared(), "boundary projection probability")?;
        Ok(BoundaryProjection {
            log_double,
            coefficients: c,
            retained_probability,
        })
    }
}
