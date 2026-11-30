use super::{amplitude, horizon_resolved, integral, radial_sum, C, PI};

// The connected matrix element of Q U Q in the three-mode tensor-product vacuum.
// Apply Q = sum(q_k²) using ladder matrix elements; rotate the whole occupation
// vector between insertions, then subtract <Q>². Cutoffs count occupations.
fn fock_overlap(g: f64, max_occupation: usize) -> C {
    let base = max_occupation + 1;
    let mut after = vec![0.0; base.pow(3)];
    for mode in 0..3 {
        let stride = base.pow(mode);
        let variance = g / (2.0 * f64::from(mode + 1));
        // First q maps the vacuum to |1>; the second lowers or raises.
        after[0] += variance;
        if max_occupation >= 2 {
            after[2 * stride] += 2.0_f64.sqrt() * variance;
        }
    }
    let rotated = after.iter().enumerate().map(|(index, coefficient)| {
        let energy: usize = (0..3)
            .map(|m| (m + 1) * ((index / base.pow(m as u32)) % base))
            .sum();
        C::from_polar(coefficient.powi(2), -g * energy as f64)
    });
    rotated.sum::<C>() - after[0].powi(2)
}

#[test]
fn pair_phase_and_normalization_from_fock_space() {
    for g in [0.015, 0.137, 0.41, 0.5] {
        let actual = fock_overlap(g, 2);
        assert!((actual - radial_sum(g, 3)).norm() < 3e-16);
        assert!((actual - fock_overlap(g, 4)).norm() < 3e-16);
        assert!(actual.im < 0.0 && fock_overlap(g, 1).norm() < 3e-16);
    }
}

#[test]
fn dilogarithm_against_fourier_real_part_and_clausen_integral() {
    for g in [0.000001, 0.003, 0.079, 0.249, 0.4999, 0.5] {
        let theta = 2.0 * g;
        // Subtract log(t) analytically before integrating log(2 sin(t/2)).
        let regular = |t: f64| {
            if t == 0.0 {
                0.0
            } else {
                ((t / 2.0).sin() / (t / 2.0)).ln()
            }
        };
        let n = 512;
        let dx = theta / f64::from(n);
        let interior: f64 = (1..n)
            .map(|j| {
                let weight = if j % 2 == 0 { 2.0 } else { 4.0 };
                weight * regular(f64::from(j) * dx)
            })
            .sum();
        let im = theta * (theta.ln() - 1.0) + dx * (regular(theta) + interior) / 3.0;
        let re = PI * PI / 6.0 - PI * theta / 2.0 + theta * theta / 4.0;
        let computed = amplitude(g) * (2.0 / (g * g));
        assert!((computed.re - re).abs() < 5e-15);
        assert!(
            (computed.im - im).abs() < 2e-14 * im.abs(),
            "g={g}, Rust={:.17e}, log-sine={:.17e}, delta={:.3e}",
            computed.im,
            im,
            computed.im - im
        );
    }
}

#[test]
fn quadrupole_thermal_pair_and_horizon_integral() {
    for t in [0.15_f64, 0.7, 2.0] {
        let r = (-t).exp();
        // Sum <n-1,n-1|a_L a_R|n,n> against normalized Schmidt weights.
        let pairing = |n: i32| {
            let norm: f64 = (0..=n).map(|j| r.powi(2 * j)).sum();
            (1..=n)
                .map(|j| f64::from(j) * r.powi(2 * j - 1))
                .sum::<f64>()
                / norm
        };
        let exact = 0.5 / t.sinh();
        assert!((pairing(256) / exact - 1.0).abs() < 3e-14);
        assert!(pairing(2) < exact);
    }
    for log_ratio in [-12.0_f64, -5.0, 0.0, 5.0, 12.0] {
        let u = (log_ratio / 2.0).exp();
        let v = u.recip();
        let expected = -(u + v).powi(-2);
        assert!((integral(u, v, 4096) / expected - 1.0).abs() < 1e-10);
        assert!((integral(3.0 * u, 3.0 * v, 4096) * 9.0 / expected - 1.0).abs() < 1e-10);
    }
}

#[test]
fn report_horizon_accuracy_at_widely_separated_arms() {
    // uv=1 keeps the raw integral dimensionless. Absolute mesh agreement
    // alone cannot resolve exponentially small oscillatory integrals.
    for a in [16.0_f64, 30.0, 48.0] {
        let u = (a / 2.0).exp();
        let v = u.recip();
        let fine = integral(u, v, 4096);
        let coarse = integral(u, v, 2048);
        let exact = -(u + v).powi(-2);
        let relative_error = ((fine - exact) / exact).abs();
        println!("log(u/v)={a}, integral={fine:.9e}, exact={exact:.9e}, mesh difference={:.2e}, relative error={relative_error:.3e}", (fine-coarse).abs());
        // The fixed replay's absolute acceptance threshold would pass even
        // a computed zero at the two largest separations.
        if a >= 30.0 {
            assert!(exact.abs() < 1e-10);
        }
        assert!(!horizon_resolved(exact * 2.0, exact * 2.0, exact));
        assert!(!horizon_resolved(0.0, 0.0, exact));
        assert!(!horizon_resolved(-exact, -exact, exact));
        if relative_error >= 1e-10 {
            assert!(!horizon_resolved(fine, coarse, exact));
        }
        assert!(fine.is_finite());
    }
}
