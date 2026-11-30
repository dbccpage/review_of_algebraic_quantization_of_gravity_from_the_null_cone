//! Smeared one-loop propagation (6.6), (6.9)–(6.14) for the exact vacuum
//! Brinkmann plane-wave family H(u)=sum c_i H_i(u), trace H_i=0. In Rosen
//! coordinates g_AB=EᵀE, E''=H E. Units and Gaussian covariance are inputs.
use crate::finite;
use nalgebra::{Matrix2 as M2, Matrix4, Vector2};

type M = M2<f64>;
type State = [M; 8]; // E, ∂₁E, ∂₂E, (Σᵢⱼ∂ᵢ∂ⱼE)/2, followed by their u derivatives.
type Jet = [M; 3]; // value, ∂u, ∂u²

fn add_scaled(x: &State, y: &State, h: f64) -> State {
    std::array::from_fn(|i| x[i] + y[i] * h)
}

fn product(x: Jet, y: Jet) -> Jet {
    [
        x[0].transpose() * y[0],
        x[1].transpose() * y[0] + x[0].transpose() * y[1],
        x[2].transpose() * y[0] + 2.0 * x[1].transpose() * y[1] + x[0].transpose() * y[2],
    ]
}

// Coefficients through order two of R_uu(g+t b) for an arbitrary direction.
fn ricci(g: Jet, b: Jet) -> Result<[f64; 3], String> {
    let a = g[0].try_inverse().ok_or("singular Rosen cut")?;
    let a1 = -a * b[0] * a;
    let a2 = -a1 * b[0] * a;
    let k = a * g[1];
    let k1 = a1 * g[1] + a * b[1];
    let k2 = a2 * g[1] + a1 * b[1];
    Ok([
        (-0.5 * a * g[2] + 0.25 * k * k).trace(),
        (-0.5 * (a1 * g[2] + a * b[2]) + 0.25 * (k1 * k + k * k1)).trace(),
        (-0.5 * (a2 * g[2] + a1 * b[2]) + 0.25 * (k2 * k + k * k2 + k1 * k1)).trace(),
    ])
}

#[derive(Clone, Debug)]
pub struct WaveCut {
    pub u: f64,
    pub metric: M,
    pub metric_derivatives: [M; 2],
    pub mean_metric_shift: M,
    pub background_ricci_uu: f64,
    pub linear_ricci_of_shift: f64,
    pub quadratic_ricci_source: f64,
}

pub struct Wave {
    pub cuts: Vec<WaveCut>,
    covariance: M,
}

impl Wave {
    /// Connected G_(AB)(CD)(u,u') from the propagated incoming covariance.
    /// Row/column ordering of the index pairs is xx,xy,yx,yy.
    pub fn two_point(&self, left: usize, right: usize) -> Result<Matrix4<f64>, String> {
        let a = self.cuts.get(left).ok_or("invalid left cut")?;
        let b = self.cuts.get(right).ok_or("invalid right cut")?;
        Ok(Matrix4::from_fn(|p, q| {
            let mut total = 0.0;
            for i in 0..2 {
                for j in 0..2 {
                    total += a.metric_derivatives[i][(p / 2, p % 2)]
                        * self.covariance[(i, j)]
                        * b.metric_derivatives[j][(q / 2, q % 2)];
                }
            }
            total
        }))
    }
}

/// E(0)=1, E'(0)=0. profiles(u) supplies the + and × tidal envelopes.
/// Outputs end before a resolved conjugate point (Rosen coordinate singularity).
pub fn propagate(
    end: f64,
    steps: usize,
    mean: Vector2<f64>,
    covariance: M,
    profiles: impl Fn(f64) -> [f64; 2],
) -> Result<Wave, String> {
    if !(end > 0.0 && end.is_finite())
        || steps == 0
        || !mean.iter().chain(covariance.iter()).all(|x| x.is_finite())
        || covariance != covariance.transpose()
        || covariance.symmetric_eigen().eigenvalues.min() < 0.0
    {
        return Err(
            "require a positive interval and a symmetric positive-semidefinite covariance".into(),
        );
    }
    let sigma = covariance.symmetric_eigen();
    let rhs = |u: f64, s: &State| -> State {
        let [p, c] = profiles(u);
        let tides = [M::new(p, 0.0, 0.0, -p), M::new(0.0, c, c, 0.0)];
        let h = tides[0] * mean[0] + tides[1] * mean[1];
        let mut d = [M::zeros(); 8];
        d[..4].copy_from_slice(&s[4..]);
        for i in 0..4 {
            d[4 + i] = h * s[i];
        }
        for i in 0..2 {
            d[5 + i] += tides[i] * s[0];
            for j in 0..2 {
                d[7] += covariance[(i, j)] * tides[i] * s[1 + j];
            }
        }
        d
    };
    let mut s = [M::zeros(); 8];
    s[0] = M::identity();
    let h = end / steps as f64;
    let mut cuts = Vec::new();
    cuts.try_reserve(steps.checked_add(1).ok_or("too many cuts")?)
        .map_err(|_| "too many cuts")?;
    for k in 0..=steps {
        let u = k as f64 * h;
        if !(s[0].determinant() > 64.0 * f64::EPSILON * s[0].norm_squared()) {
            return Err("Rosen frame reached a singular or inverted cut".into());
        }
        let d = rhs(u, &s);
        let e: [Jet; 4] = std::array::from_fn(|i| [s[i], s[i + 4], d[i + 4]]);
        let g = product(e[0], e[0]);
        let dg: [Jet; 2] = std::array::from_fn(|i| {
            let p = product(e[0], e[i + 1]);
            p.map(|t| t + t.transpose())
        });
        let mut shift = product(e[0], e[3]).map(|t| t + t.transpose());
        for i in 0..2 {
            for j in 0..2 {
                let p = product(e[i + 1], e[j + 1]);
                for l in 0..3 {
                    shift[l] += covariance[(i, j)] * p[l];
                }
            }
        }
        let mut source = 0.0;
        for i in 0..2 {
            let direction = std::array::from_fn(|l| {
                dg[0][l] * sigma.eigenvectors[(0, i)] + dg[1][l] * sigma.eigenvectors[(1, i)]
            });
            source += sigma.eigenvalues[i] * ricci(g, direction)?[2];
        }
        let [r0, r1, _] = ricci(g, shift)?;
        for x in [r0, r1, source] {
            finite(x, "Ricci response")?;
        }
        cuts.push(WaveCut {
            u,
            metric: g[0],
            metric_derivatives: [dg[0][0], dg[1][0]],
            mean_metric_shift: shift[0],
            background_ricci_uu: r0,
            linear_ricci_of_shift: r1,
            quadratic_ricci_source: source,
        });
        if k < steps {
            let b = rhs(u + h / 2.0, &add_scaled(&s, &d, h / 2.0));
            let c = rhs(u + h / 2.0, &add_scaled(&s, &b, h / 2.0));
            let f = rhs(u + h, &add_scaled(&s, &c, h));
            s = std::array::from_fn(|i| s[i] + (d[i] + 2.0 * b[i] + 2.0 * c[i] + f[i]) * (h / 6.0));
        }
    }
    Ok(Wave { cuts, covariance })
}
