//! Graviton pair amplitude (4.32)–(4.34) and thermal horizon (5.75)–(5.77).
use crate::finite;
use num_complex::Complex64;
use std::f64::consts::{PI, TAU};

/// Full single-channel amplitude for positive g=1/s. Evaluate on the
/// principal unit circle by integrating the imaginary Fourier series.
pub fn graviton_pair(g: f64) -> Result<Complex64, String> {
    if !(g > 0.0 && g.is_finite()) {
        return Err("g must be finite and positive".into());
    }
    // Argument reduction via libm avoids reducing a large g with a rounded π.
    let phase = finite(2.0 * g, "pair phase")?;
    let signed = phase.sin().atan2(phase.cos());
    let theta = signed.abs();
    let real = PI * PI / 6.0 - theta * (TAU - theta) / 4.0;
    let im = if theta == 0.0 {
        0.0
    } else if theta > PI / 2.0 {
        // The imaginary part vanishes at π. Integrate from that endpoint
        // to avoid subtracting two O(1) integrals to recover a tiny value.
        let distance = phase.sin().abs().atan2(-phase.cos());
        -signed.signum() * simpson(0.0, distance, 256, |s| (2.0 * (s / 2.0).cos()).ln())
    } else {
        // ∫₀^θ log(2 sin(t/2)) dt = θ(log θ − 1) plus a smooth integral.
        let regular = |t: f64| {
            let u = t * 0.5;
            if u.abs() < 1e-3 {
                -u * u / 6.0 - u.powi(4) / 180.0
            } else {
                (u.sin() / u).ln()
            }
        };
        signed.signum() * (theta * (theta.ln() - 1.0) + simpson(0.0, theta, 256, regular))
    };
    let scale = 0.5 * g * g;
    Ok(Complex64::new(
        finite(real * scale, "pair real part")?,
        finite(im * scale, "pair imaginary part")?,
    ))
}

fn simpson(a: f64, b: f64, n: usize, f: impl Fn(f64) -> f64) -> f64 {
    let h = (b - a) / n as f64;
    let mut sum = f(a) + f(b);
    for i in 1..n {
        sum += f(a + i as f64 * h) * if i % 2 == 0 { 2.0 } else { 4.0 };
    }
    sum * h / 3.0
}

/// Shear two-point kernel with the transverse normalization c_perp, and its
/// connected Gaussian square. For separated arms integrate on the residue
/// side of the contour before multiplying by the dimensional factors.
pub fn horizon(u: f64, v: f64, c_perp: f64) -> Result<(f64, f64), String> {
    if ![u, v, c_perp].iter().all(|x| x.is_finite() && *x > 0.0) {
        return Err("arms and smearing must be positive and finite".into());
    }
    let a = (u.ln() - v.ln()).abs();
    let scaled = if a >= 1.0 {
        let t = u.min(v) / u.max(v);
        // I(a)/exp(-a)=Σ (-1)^(k-1) k exp(-(k-1)a), avoiding catastrophic cancellation.
        let (mut sum, mut power) = (0.0, 1.0);
        for k in 1..=128 {
            sum += k as f64 * power;
            power *= -t;
            if (k + 1) as f64 * power.abs() < 2e-16 {
                break;
            }
        }
        sum
    } else {
        let f = |x: f64| {
            if x == 0.0 {
                1.0 / PI
            } else {
                x * (a * x).cos() / (PI * x).sinh()
            }
        };
        a.exp() * simpson(0.0, 24.0, 2048, f)
    };
    let arm = u.max(v);
    let kernel = finite(-c_perp / arm * scaled / arm, "horizon correlator")?;
    let square = finite(2.0 * kernel * kernel, "connected fourth moment")?;
    if kernel == 0.0 || square == 0.0 {
        return Err("horizon output underflows binary64".into());
    }
    Ok((kernel, square))
}
