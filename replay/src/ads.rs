//! Reflecting global AdS₄ benchmark for (5.45), (5.46), (5.49).
//! Linearized vacuum with fixed boundary metric, ℓ≥2, ℏ=1.
//! For f=1+r²/L², x=arctan(r/L), the radial problem is
//! [-∂x² + ℓ(ℓ+1)/sin²x]ψ = (ωL)² ψ, regular at 0. At π/2 the axial master field vanishes and the polar master field has zero normal derivative.
use std::f64::consts::FRAC_PI_2;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Polarization {
    Axial,
    Polar,
}

impl Polarization {
    fn offset(self) -> f64 {
        match self {
            Self::Axial => 2.0,
            Self::Polar => 1.0,
        }
    }
}

/// The regular Gegenbauer solutions on the doubled interval have definite
/// parity about π/2. Retain odd degree for axial and even degree for polar.
pub fn frequency(channel: Polarization, l: u32, n: usize, length: f64) -> Result<f64, String> {
    if l < 2 || !(length > 0.0 && length.is_finite()) {
        return Err("require l>=2 and finite positive AdS radius".into());
    }
    crate::finite(
        (f64::from(l) + channel.offset() + 2.0 * n as f64) / length,
        "AdS frequency",
    )
}

/// Independent second-order radial discretization. Count eigenvalues below a
/// trial energy using an LDLᵀ Sturm recurrence, then bisect the requested one.
pub fn radial_frequency(
    channel: Polarization,
    l: u32,
    n: usize,
    length: f64,
    intervals: usize,
) -> Result<f64, String> {
    let neumann = channel == Polarization::Polar;
    let unknowns = intervals.saturating_sub(usize::from(!neumann));
    if l < 2 || !(length > 0.0 && length.is_finite()) || intervals < 3 || n >= unknowns {
        return Err("invalid radial eigenproblem".into());
    }
    let h = FRAC_PI_2 / intervals as f64;
    let off = 1.0 / (h * h);
    let coefficient = f64::from(l) * (f64::from(l) + 1.0);
    let diagonal: Vec<_> = (1..=unknowns)
        .map(|i| 2.0 * off + coefficient / (i as f64 * h).sin().powi(2))
        .collect();
    let below = |trial: f64| {
        let mut count = 0;
        let mut pivot = 0.0;
        for (i, &d) in diagonal.iter().enumerate() {
            pivot = if i == 0 {
                d - trial
            } else {
                // Reflect the last polar node evenly. Its half integration
                // weight gives a symmetric off-diagonal of −√2/h².
                let weight = if neumann && i + 1 == unknowns {
                    2.0
                } else {
                    1.0
                };
                d - trial - weight * off * off / pivot
            };
            if pivot.abs() < 1e-280 {
                pivot = -1e-280;
            }
            count += usize::from(pivot < 0.0);
        }
        count
    };
    let mut lo = 0.0;
    let mut hi = diagonal[0] + 3.0 * off;
    for _ in 0..100 {
        let mid = lo + (hi - lo) * 0.5;
        if mid == hi || mid == lo {
            break;
        }
        if below(mid) > n {
            hi = mid;
        } else {
            lo = mid;
        }
    }
    crate::finite(((lo + hi) * 0.5).sqrt() / length, "radial frequency")
}

#[derive(Debug)]
pub struct ThermalTrace {
    pub log_z: f64,
    /// Analytic truncation error bound on log Z (separate from rounding).
    pub series_tail: f64,
    pub terms: usize,
}

/// One-particle trace in units ℏ=1; each (ℓ,n) has 2ℓ+1 angular states.
/// Select one physical polarization or sum both. Lowest energy is 4/L
/// in the axial sector and 3/L in the polar sector.
#[derive(Debug, Clone, Copy)]
pub enum Content {
    Channel(Polarization),
    Both,
}

impl Content {
    fn gap(self) -> f64 {
        match self {
            Self::Channel(p) => 2.0 + p.offset(),
            Self::Both => 3.0,
        }
    }
}

pub fn one_particle(content: Content, beta_over_length: f64) -> Result<f64, String> {
    let x = beta_over_length;
    if !x.is_finite() || x <= 0.0 {
        return Err("inverse temperature / AdS radius must be positive".into());
    }
    let z = (-x).exp();
    let angular = (5.0 - 3.0 * z) / (-(-x).exp_m1()).powi(2);
    let radial = (-content.gap() * x).exp() / (-(-2.0 * x).exp_m1());
    let parity = match content {
        Content::Both => 1.0 + z,
        Content::Channel(_) => 1.0,
    };
    crate::finite(angular * radial * parity, "one-particle trace")
}

/// Sum the Bose Fock trace over unrestricted radial, angular and occupation
/// numbers. Vacuum energy subtracted. Bound the remainder by the geometric
/// series from the lowest excitation energy of the selected field content.
pub fn thermal_trace(
    content: Content,
    beta_over_length: f64,
    tolerance: f64,
    max_terms: usize,
) -> Result<ThermalTrace, String> {
    let x = beta_over_length;
    if !(x.is_finite() && x > 0.0 && tolerance.is_finite() && tolerance > 0.0) || max_terms == 0 {
        return Err("invalid thermal trace controls".into());
    }
    let mut sum = 0.0;
    let mut correction = 0.0;
    for m in 1..=max_terms {
        let m_f = m as f64;
        let term = one_particle(content, m_f * x)? / m_f;
        let delta = term - correction;
        let next = sum + delta;
        correction = (next - sum) - delta;
        sum = next;
        let tail = one_particle(content, (m_f + 1.0) * x)?
            / ((m_f + 1.0) * (-(-content.gap() * x).exp_m1()));
        if tail <= tolerance {
            return Ok(ThermalTrace {
                log_z: crate::finite(sum, "thermal log Z")?,
                series_tail: tail,
                terms: m,
            });
        }
    }
    Err("thermal series did not reach the requested tolerance".into())
}
