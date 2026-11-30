//! Compact affine smearings for the single-polarization null shear vacuum.
//! Implements (5.28b,d), (5.29), (5.33) and (D.19)–(D.20) at one loop.
use crate::finite;
use std::f64::consts::PI;
fn shape(x: f64) -> f64 {
    (1.0 + (PI * x).cos()) / 2.0
}
/// Fourier transform of the normalized raised-cosine profile on [-1,1].
pub fn fourier(t: f64) -> f64 {
    let sinc = |u: f64| {
        if u.abs() < 1e-6 {
            1.0 - u * u / 6.0
        } else {
            u.sin() / u
        }
    };
    if (t.abs() - PI).abs() < 0.1 {
        sinc(t) + 0.5 * (sinc(t + PI) + sinc(t - PI))
    } else {
        PI * PI * sinc(t) / (PI * PI - t * t)
    }
}
fn rule(n: usize, i: usize) -> f64 {
    if i == 0 || i == n {
        1.0
    } else if i % 2 == 0 {
        2.0
    } else {
        4.0
    }
}

pub struct SmearedPair {
    pub var_left: f64,
    pub var_right: f64,
    pub cross: f64,
    pub boosted_cross: f64,
    pub expectation: f64,
    pub boosted_expectation: f64,
    /// Upper bound on the omitted dimensionless ∫ t |f̂(t)|² dt tail.
    pub variance_tail: f64,
}

/// Each (distance,width) describes a normalized profile supported strictly
/// on its own arm. Under boost the right arm moves by exp(η) and the shear
/// insertion picks up its affine Jacobian. Left and right insertions commute.
pub fn pair(
    left: (f64, f64),
    right: (f64, f64),
    eta: f64,
    c_perp: f64,
    sources: [f64; 2],
    panels: usize,
) -> Result<SmearedPair, String> {
    if panels < 16
        || panels % 2 != 0
        || !eta.is_finite()
        || !(c_perp > 0.0 && c_perp.is_finite())
        || ![left, right]
            .iter()
            .all(|(d, w)| d.is_finite() && w.is_finite() && *d > *w && *w > 0.0)
        || !sources.iter().all(|j| j.is_finite())
    {
        return Err("invalid widths, centers, sources or even quadrature".into());
    }
    let boost = eta.exp();
    if !(boost > 0.0 && boost.is_finite()) {
        return Err("boost outside binary64 range".into());
    }
    let points: Vec<_> = (0..=panels)
        .map(|i| {
            let x = -1.0 + 2.0 * i as f64 / panels as f64;
            (x, rule(panels, i) * shape(x) * 2.0 / (3.0 * panels as f64))
        })
        .collect();
    let cross = |b: f64| {
        let mut integral = 0.0;
        for &(x, wx) in &points {
            for &(y, wy) in &points {
                let separation = left.0 - left.1 * x + b * (right.0 + right.1 * y);
                integral -= wx * wy * c_perp * b / separation.powi(2);
            }
        }
        integral
    };
    // Independent frequency-domain evaluation of the diagonal distributions.
    // Extend the cutoff as the mesh refines while simultaneously decreasing dt.
    let end = PI * (panels as f64).sqrt();
    let n = panels.checked_mul(8).ok_or("frequency grid overflow")?;
    let dt = end / n as f64;
    let variance = (0..=n)
        .map(|i| {
            let t = i as f64 * dt;
            rule(n, i) * t * fourier(t).powi(2)
        })
        .sum::<f64>()
        * dt
        / 3.0;
    let vl = c_perp * variance / left.1.powi(2);
    let vr = c_perp * variance / right.1.powi(2);
    let [a, b] = sources;
    let sine_pair = |g: f64| {
        let damping = 0.5 * (a * a * vl + b * b * vr);
        let mixed = a * b * g;
        let magnitude = mixed.abs();
        // exp(-damping) sinh(mixed), retaining weak sources and avoiding sinh overflow.
        let difference = -(-2.0 * magnitude).exp_m1();
        (0.5 * difference * (magnitude - damping).exp()).copysign(mixed)
    };
    let g = cross(1.0);
    let gb = cross(boost);
    let obs = sine_pair(g);
    let boosted = sine_pair(gb);
    for value in [g, gb, obs, boosted, vl, vr] {
        finite(value, "smeared shear")?;
    }
    Ok(SmearedPair {
        var_left: vl,
        var_right: vr,
        cross: g,
        boosted_cross: gb,
        expectation: obs,
        boosted_expectation: boosted,
        variance_tail: 4.0 * PI.powi(4) / (9.0 * end.powi(4)),
    })
}
