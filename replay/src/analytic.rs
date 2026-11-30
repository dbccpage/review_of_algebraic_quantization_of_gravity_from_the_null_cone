use crate::{q, Replay, Q};
use num_complex::Complex64 as C;
use num_traits::Zero;
use serde_json::json;
use std::f64::consts::PI;

fn trapezoid(values: &[f64], dx: f64) -> f64 {
    values.windows(2).map(|p| (p[0] + p[1]) * dx / 2.0).sum()
}

// Use the reference grid and its one-sided endpoint differences.
fn weyl(mode: u32) -> [f64; 2] {
    let n = 2000;
    let dx = 0.95 / (n - 1) as f64;
    let u: Vec<_> = (0..n).map(|i| 0.05 + i as f64 * dx).collect();
    let h: Vec<_> = u.iter().map(|&x| (PI * (x - 0.05) / 0.95).sin()).collect();
    let norm = trapezoid(&h.iter().map(|x| x * x).collect::<Vec<_>>(), dx).sqrt();
    let h: Vec<_> = h.iter().map(|x| x / norm).collect();
    let mut cumulative = 0.0;
    let phase = 2.0 * PI * f64::from(mode);
    let psi: Vec<_> = (0..n)
        .map(|i| {
            if i > 0 {
                cumulative += dx * (h[i - 1].powi(2) + h[i].powi(2)) / 2.0;
            }
            C::from_polar(h[i], phase * cumulative)
        })
        .collect();
    let density: Vec<_> = (0..n)
        .map(|i| {
            let a = i.saturating_sub(1);
            let b = (i + 1).min(n - 1);
            let dpsi = (psi[b] - psi[a]) / ((b - a) as f64 * dx);
            (psi[i].conj() * C::new(0.0, -1.0) * (u[i] * dpsi + 0.5 * psi[i])).re
        })
        .collect();
    let fourth: Vec<_> = (0..n).map(|i| u[i] * h[i].powi(4)).collect();
    [trapezoid(&density, dx), phase * trapezoid(&fourth, dx)]
}

fn radial_sum(g: f64, n: usize) -> C {
    (1..=n)
        .map(|k| {
            let k = k as f64;
            C::from_polar(g * g / (2.0 * k * k), -2.0 * k * g)
        })
        .sum()
}

// Euler reflection Li₂(z)=π²/6−log(z)log(1−z)−Li₂(1−z).
// All inputs below have 0<g<=1/2, hence |1-exp(-2ig)|<1.
fn amplitude(g: f64) -> C {
    assert!(g > 0.0 && g <= 0.5);
    let w = C::new(2.0 * g.sin().powi(2), (2.0 * g).sin());
    let radius = w.norm();
    let mut power = w;
    let mut li = C::zero();
    for k in 1..=10000 {
        li += power / (k as f64).powi(2);
        power *= w;
        let tail = power.norm() / ((k + 1) as f64).powi(2) / (1.0 - radius);
        // Near g=0 the imaginary part is small. Scale the absolute
        // remainder of Li₂(w) to its leading term w on this disk.
        if tail < 2e-16 * radius {
            return (PI * PI / 6.0 - C::new(0.0, -2.0 * g) * w.ln() - li) * (g * g / 2.0);
        }
    }
    unreachable!("reflection series failed to converge on the replay domain")
}

fn integral(u: f64, v: f64, n: usize) -> f64 {
    assert!(n > 0 && n % 2 == 0 && u > 0.0 && v > 0.0);
    let a = (u / v).ln();
    let h = 35.0 / n as f64;
    let f = |x: f64| {
        if x == 0.0 {
            1.0 / PI
        } else {
            x * (a * x).cos() / (PI * x).sinh()
        }
    };
    let middle: f64 = (1..n)
        .map(|i| {
            if i % 2 == 0 {
                2.0 * f(i as f64 * h)
            } else {
                4.0 * f(i as f64 * h)
            }
        })
        .sum();
    -(f(0.0) + middle + f(35.0)) * h / (3.0 * u * v)
}

// The closed kernel can be much smaller than an absolute tolerance. Require
// the expected sign, grid agreement and accuracy relative to the signal.
fn horizon_resolved(fine: f64, coarse: f64, expected: f64) -> bool {
    expected < 0.0
        && fine < 0.0
        && coarse < 0.0
        && ((fine - coarse) / expected).abs() < 1e-10
        && ((fine - expected) / expected).abs() < 1e-10
}

pub(crate) fn run(r: &mut Replay) {
    let w2 = weyl(2);
    let w3 = weyl(3);
    r.record(
        4,
        "JT Weyl dilation on 2000 grid points",
        [w2, w3].iter().all(|w| (w[0] - w[1]).abs() < 1e-2),
        json!([w2, w3]),
    );
    let mut trunc_ok = true;
    let mut errors = Vec::new();
    for (g, n) in [
        (0.2, 20),
        (0.2, 100),
        (0.2, 500),
        (0.2, 5),
        (0.2, 25),
        (0.5, 10),
        (0.5, 50),
        (0.2, 49999),
    ] {
        let err = (radial_sum(g, n) - amplitude(g)).norm();
        trunc_ok &= err <= g * g / (2.0 * n as f64) + 1e-15;
        errors.push(err);
    }
    r.record(
        8,
        "Dilogarithm radial sums and absolute tail bounds",
        trunc_ok,
        json!(errors),
    );
    let mut asymptotic_ok = true;
    let mut small = Vec::new();
    for g in [0.001_f64, 0.0005] {
        let a = amplitude(g);
        let expansion = C::new(
            PI * PI * g * g / 12.0 - PI * g.powi(3) / 2.0,
            g.powi(3) * ((2.0 * g).ln() - 1.0),
        );
        asymptotic_ok &= (a - expansion).norm() < 2.0 * g.powi(4);
        small.push([a.re, a.im]);
    }
    r.record(
        9,
        "Small-coupling logarithmic term",
        asymptotic_ok,
        json!(small),
    );
    let mut coeffs = Vec::new();
    let mut cubic_ok = true;
    for n in [1, 2, 3, 8, 16] {
        let cubic: Q = (1..=n).map(|k| q(1, 2 * k * k) * q(-2 * k, 1)).sum();
        let harmonic: Q = (1..=n).map(|k| q(1, k)).sum();
        cubic_ok &= cubic == -harmonic;
        coeffs.push(cubic.to_string());
    }
    r.record(
        10,
        "Imaginary cubic coefficient of the finite radial series",
        cubic_ok,
        json!(coeffs),
    );
    let harmonic: f64 = (1..=500).map(|k| 1.0 / f64::from(k)).sum();
    r.record(
        11,
        "Harmonic growth",
        (harmonic - 500_f64.ln() - 0.57721566).abs() < 0.01,
        json!(harmonic),
    );

    // For a=ln(3), t=e^-a=1/3. Sum actual alternating residues
    // against the derivative of the geometric series t/(1+t)^2.
    let t = q(1, 3);
    let one = q(1, 1);
    let partial: Q = (1..=64)
        .map(|n| q(if n % 2 == 0 { -n } else { n }, 1) * t.pow(n as i32))
        .sum();
    let res = &t / (&one + &t).pow(2);
    let rem = &partial - &res;
    // Multiply the finite residue polynomial by (1+t)^2. All interior
    // coefficients above degree one cancel. The last two are the exact tail.
    let n = 64;
    let mut numerator = vec![0i64; n + 3];
    for k in 1..=n {
        let c = if k % 2 == 0 { -(k as i64) } else { k as i64 };
        for (offset, factor) in [1, 2, 1].into_iter().enumerate() {
            numerator[k + offset] += c * factor;
        }
    }
    let polynomial_ok = numerator[0] == 0
        && numerator[1] == 1
        && numerator[2..=n].iter().all(|&c| c == 0)
        && numerator[n + 1] == -(n as i64 + 1)
        && numerator[n + 2] == -(n as i64);
    let equal = integral(0.5, 0.5, 4096);
    let reduced = &res / (&t * &one);
    r.record(
        19,
        "Horizon residue series, boundary substitution and equal arms",
        polynomial_ok
            && num_traits::Signed::abs(&rem) <= q(65, 1) * t.pow(65)
            && reduced == one / (&t + q(1, 1)).pow(2)
            && (equal + 1.0).abs() < 1e-10,
        json!([res.to_string(), equal]),
    );
    for (id, u, v) in [(20, 0.3_f64, 0.7_f64), (21, 1.2, 0.4)] {
        let value = integral(u, v, 4096);
        let coarse = integral(u, v, 2048);
        let closed = -1.0 / (u + v).powi(2);
        r.record(
            id,
            "Horizon cosine integral by composite Simpson quadrature",
            horizon_resolved(value, coarse, closed),
            json!(value),
        );
    }
}

#[cfg(test)]
#[path = "analytic_tests.rs"]
mod tests;
