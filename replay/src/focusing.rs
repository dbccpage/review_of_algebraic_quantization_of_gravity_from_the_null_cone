//! Appendix D.3 radiative focusing, symplectic reduction and bosonic occupations.
use crate::{finite, grid};
use nalgebra::{DMatrix, DVector};
use num_bigint::BigUint;
use num_rational::BigRational;
use num_traits::{One, ToPrimitive, Zero};
use std::f64::consts::PI;

#[derive(Debug)]
pub struct Sector {
    pub angular_degree: u32,
    /// Columns map reduced real coordinates into the sine coefficients of x=v h.
    pub basis: DMatrix<f64>,
    /// Q(c)=cᵀ K c, without a factor 1/2.
    pub energy: DMatrix<f64>,
    /// Integral in (D.42a) times the supplied overall normalization.
    pub symplectic: DMatrix<f64>,
    /// Positive frequencies of the Hamiltonian vector field, in units ℏ=1.
    pub excitation_costs: Vec<f64>,
    pub null_directions: usize,
}

/// x(v)=sin(kπ(v−ε)/(1−ε)); h=x/v. Integrating (D.39) by parts
/// gives v²ϖ=−t_j(v x−2∫x)/2 for zero connection at the inner cap.
fn mode(v: f64, eps: f64, k: usize, tj: f64) -> (f64, f64) {
    let w = k as f64 * PI / (1.0 - eps);
    let phase = w * (v - eps);
    let x = phase.sin();
    let derivative = w * phase.cos() / v - x / (v * v);
    let integral_x = 2.0 * (phase * 0.5).sin().powi(2) / w;
    let connection = -tj * 0.5 * (v * x - 2.0 * integral_x) / (v * v);
    (derivative, connection)
}

/// Assemble Q from the constrained normal connection and shear; independently
/// integrate the skew form analytically. An optional endpoint condition
/// imposes ϖ(1)=0 as well as h(ε)=h(1)=ϖ(ε)=0.
pub fn sector(
    eps: f64,
    j: u32,
    radial: usize,
    panels: usize,
    omega_scale: f64,
    fixed_connection: bool,
) -> Result<Sector, String> {
    let step = grid(eps, panels)?;
    if eps == 0.0
        || j < 2
        || radial == 0
        || panels / 4 < radial
        || !(omega_scale > 0.0 && omega_scale.is_finite())
    {
        return Err("require a positive cap, j>=2, radial>=1, at least four panels per mode and a positive symplectic normalization".into());
    }
    let jf = f64::from(j);
    let tj = ((jf - 1.0) * (jf + 2.0) / 2.0).sqrt();
    let mut raw = DMatrix::zeros(radial, radial);
    for i in 0..=panels {
        let v = eps + i as f64 * step;
        let weight = step / 3.0
            * if i == 0 || i == panels {
                1.0
            } else if i % 2 == 0 {
                2.0
            } else {
                4.0
            };
        let values: Vec<_> = (1..=radial).map(|k| mode(v, eps, k, tj)).collect();
        for a in 0..radial {
            for b in a..radial {
                let (da, wa) = values[a];
                let (db, wb) = values[b];
                raw[(a, b)] += weight * (wa * wb + v * v * da * db / 8.0);
            }
        }
    }
    for a in 0..radial {
        for b in 0..a {
            raw[(a, b)] = raw[(b, a)];
        }
    }
    let skew = DMatrix::from_fn(radial, radial, |a, b| {
        if a % 2 == b % 2 {
            return 0.0;
        }
        let (m, n) = ((a + 1) as f64, (b + 1) as f64);
        omega_scale * 4.0 * m * n / (n * n - m * m)
    });
    // The boundary connection is proportional to ∫x, nonzero for odd k
    // with coefficient 1/k. Eliminate the first coefficient exactly.
    let basis = if fixed_connection {
        DMatrix::from_fn(radial, radial - 1, |r, c| {
            if r == c + 1 {
                1.0
            } else if r == 0 && (c + 2) % 2 == 1 {
                -1.0 / (c + 2) as f64
            } else {
                0.0
            }
        })
    } else {
        DMatrix::identity(radial, radial)
    };
    let energy = basis.transpose() * raw * &basis;
    let symplectic = basis.transpose() * skew * &basis;
    let dim = basis.ncols();
    let mut costs = vec![];
    if dim > 0 {
        let lower = energy
            .clone()
            .cholesky()
            .ok_or("focusing form lost positivity")?
            .l();
        // W=L^-1 Ω L^-T has paired singular values σ. Since H=Q (not Q/2),
        // each symplectic plane has frequency 2/σ.
        let inv = lower
            .solve_lower_triangular(&DMatrix::identity(dim, dim))
            .ok_or("singular energy basis")?;
        let whitened = &inv * &symplectic * inv.transpose();
        let sv = whitened.svd(false, false).singular_values;
        let tol = sv[0] * 128.0 * f64::EPSILON * dim as f64;
        for pair in sv.as_slice().chunks_exact(2) {
            if pair[1] > tol {
                if (pair[0] - pair[1]).abs() > tol {
                    return Err("unresolved symplectic pair".into());
                }
                costs.push(finite(4.0 / (pair[0] + pair[1]), "frequency")?);
            }
        }
    }
    let null_directions = dim - 2 * costs.len();
    Ok(Sector {
        angular_degree: j,
        basis,
        energy,
        symplectic,
        excitation_costs: costs,
        null_directions,
    })
}

impl Sector {
    pub fn quadratic_cost(&self, coefficients: &[f64]) -> Result<f64, String> {
        if coefficients.len() != self.energy.nrows() {
            return Err("wrong number of radial coefficients".into());
        }
        let c = DVector::from_column_slice(coefficients);
        finite(c.dot(&(&self.energy * &c)), "quadratic cost")
    }
}

#[derive(Debug)]
pub struct Occupations {
    /// Bounds conditional on the supplied finite normal-mode energies.
    pub lower: BigUint,
    pub upper: Option<BigUint>,
    /// Upper bound β Q* − Σ g_i log(1−exp(−βν_i)) on log state count.
    pub canonical_log_bound: f64,
}

/// Coefficients of Π(1−z^e)^(-g), via its logarithmic derivative.
/// Repeated occupations and multiplicities are included without listing states.
fn partitions(levels: &[(usize, u64)], bins: usize) -> BigUint {
    let mut a = vec![BigUint::zero(); bins + 1];
    for &(e, g) in levels {
        for n in (e..=bins).step_by(e) {
            a[n] += BigUint::from(e) * g;
        }
    }
    let mut counts = vec![BigUint::zero(); bins + 1];
    counts[0] = BigUint::one();
    for n in 1..=bins {
        let sum: BigUint = (1..=n)
            .filter(|&k| !a[k].is_zero())
            .map(|k| &a[k] * &counts[n - k])
            .sum();
        counts[n] = sum / n;
    }
    counts.into_iter().sum()
}

pub fn occupations(
    modes: &[(f64, u64)],
    budget: f64,
    bins: usize,
    beta: f64,
) -> Result<Occupations, String> {
    if !(budget > 0.0 && budget.is_finite() && beta > 0.0 && beta.is_finite())
        || bins == 0
        || bins >= usize::MAX / 2
    {
        return Err("invalid energy budget, bins or inverse temperature".into());
    }
    let (mut up, mut down) = (vec![], vec![]);
    let mut upper_finite = true;
    let mut log_bound = beta * budget;
    for &(cost, g) in modes {
        if !(cost > 0.0 && cost.is_finite()) || g == 0 {
            return Err("invalid oscillator energy or multiplicity".into());
        }
        log_bound -= g as f64 * (-(-beta * cost).exp_m1()).ln();
        if cost > budget {
            continue;
        }
        // Round the supplied binary64 energies as exact rationals. An ulp
        // at an integer boundary can otherwise reverse a claimed state bound.
        let scaled = BigRational::from_float(cost).unwrap() * num_bigint::BigInt::from(bins)
            / BigRational::from_float(budget).unwrap();
        let lo = scaled.to_integer().to_usize().ok_or("bin index overflow")?;
        let hi = lo + usize::from(!scaled.is_integer());
        up.push((hi, g));
        if lo == 0 {
            upper_finite = false;
        } else {
            down.push((lo, g));
        }
    }
    Ok(Occupations {
        lower: partitions(&up, bins),
        upper: upper_finite.then(|| partitions(&down, bins)),
        canonical_log_bound: finite(log_bound, "canonical log bound")?,
    })
}
