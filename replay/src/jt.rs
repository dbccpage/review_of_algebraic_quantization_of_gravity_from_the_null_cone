//! JT clock with matter flux, and phase-modulated states on its full reading
//! interval. Coordinates and dilaton use (2.3)–(2.5); ℏ and both charges are inputs.
use crate::finite;
use num_complex::Complex64 as C;
use std::f64::consts::TAU;

pub struct Diamond {
    pub sigma_corner: f64,
    pub cap_affine: f64,
    pub clock: f64,
    pub scalar_curvature: f64,
}
pub fn diamond(length: f64, width: f64, epsilon: f64) -> Result<Diamond, String> {
    if !(length > 0.0
        && width > 0.0
        && length.is_finite()
        && width.is_finite()
        && (0.0..1.0).contains(&epsilon))
    {
        return Err("invalid JT length, width or cap".into());
    }
    let s = width / (2.0 * length);
    let cap = epsilon * s;
    // sinh(s)−sinh(cap) = 2cosh((s+cap)/2)sinh((s−cap)/2).
    let clock = length * 2.0 * ((s + cap) / 2.0).cosh() * ((s - cap) / 2.0).sinh() / cap.cosh();
    Ok(Diamond {
        sigma_corner: s.sinh().atan(),
        cap_affine: finite(length * cap.sinh(), "cap affine position")?,
        clock: finite(clock, "JT clock")?,
        scalar_curvature: finite(-2.0 / length / length, "JT curvature")?,
    })
}

/// Integrate the null constraint for supplied affine scalar derivative. The
/// second returned value is the outgoing dilaton slope on the cap-normalized grid.
pub fn dilaton(
    u: f64,
    initial: f64,
    slope: f64,
    panels: usize,
    dphi: impl Fn(f64) -> f64,
) -> Result<(f64, f64), String> {
    if !(u >= 0.0 && u.is_finite() && initial.is_finite() && slope.is_finite())
        || panels < 2
        || panels % 2 != 0
    {
        return Err("invalid dilaton data".into());
    }
    let dx = u / panels as f64;
    let mut flux = 0.0;
    let mut moment = 0.0;
    for k in 0..=panels {
        let x = k as f64 * dx;
        let w = if k == 0 || k == panels {
            1.0
        } else if k % 2 == 0 {
            2.0
        } else {
            4.0
        };
        let df = w * dx / 3.0 * dphi(x).powi(2);
        flux += df;
        moment += (u - x) * df;
    }
    Ok((
        finite(initial + slope * u - moment, "dilaton")?,
        finite(slope - flux, "dilaton slope")?,
    ))
}

pub struct ClockStates {
    pub gram: nalgebra::DMatrix<C>,
    pub weyl_shifts: Vec<f64>,
    pub log_trace_compression: f64,
}

/// Ψ_n=h exp(2πinF). Compute overlaps by integrating the actual sampled
/// states, and the Weyl-generator shift from the normalized fourth moment.
pub fn states(
    clock: f64,
    panels: usize,
    modes: usize,
    hbar: f64,
    charges: [f64; 2],
    envelope: impl Fn(f64) -> f64,
) -> Result<ClockStates, String> {
    if !(clock > 0.0 && clock.is_finite() && hbar > 0.0 && hbar.is_finite())
        || modes == 0
        || panels < 2
        || modes > panels / 2
        || !charges.iter().all(|q| q.is_finite())
    {
        return Err("invalid JT clock-state parameters or insufficient samples".into());
    }
    let h = clock / panels as f64;
    let square: Vec<_> = (0..=panels)
        .map(|j| envelope(j as f64 * h).powi(2))
        .collect();
    if square[0].max(square[panels]) > 1e-24 || !square.iter().all(|s| s.is_finite()) {
        return Err("finite envelope must vanish at both endpoints".into());
    }
    let mut f = vec![0.0];
    for pair in square.windows(2) {
        f.push(f.last().unwrap() + 0.5 * h * (pair[0] + pair[1]));
    }
    let norm = f[panels];
    if !(norm > 0.0 && norm.is_finite()) {
        return Err("singular envelope".into());
    }
    let mut differences = vec![C::new(0.0, 0.0); modes];
    let mut fourth = 0.0;
    for (j, raw) in square.into_iter().enumerate() {
        let weight = h * if j == 0 || j == panels { 0.5 } else { 1.0 };
        let p = raw / norm;
        let phase = TAU * f[j] / norm;
        fourth += weight * (j as f64 * h) * p * p;
        for (k, z) in differences.iter_mut().enumerate() {
            *z += C::from_polar(weight * p, k as f64 * phase);
        }
    }
    let gram = nalgebra::DMatrix::from_fn(modes, modes, |i, j| {
        if i <= j {
            differences[j - i]
        } else {
            differences[i - j].conj()
        }
    });
    Ok(ClockStates {
        gram,
        weyl_shifts: (0..modes).map(|n| TAU * n as f64 * hbar * fourth).collect(),
        log_trace_compression: finite(
            (modes as f64).ln() - TAU * (charges[0] + charges[1]) / hbar,
            "JT compressed trace",
        )?,
    })
}
