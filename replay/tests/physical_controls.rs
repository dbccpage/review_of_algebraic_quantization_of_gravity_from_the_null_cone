//! Independent finite controls for the classical clock, disjoint trace and boundary pairing.
use num_complex::Complex;
use std::process::Command;

#[test]
fn shear_clock_from_affine_evolution() {
    let eps = 0.2_f64;
    let radius = 1.7;
    for a in [0.0_f64, 0.9, -1.6] {
        // qbar(v) = diag(exp(a v), exp(-a v)); its contraction is 2a².
        let xi = |v: f64| a * a * (v * v - eps * eps) / 8.0;
        let n = 512;
        let dv = (1.0 - eps) / n as f64;
        let sum: f64 = (1..n)
            .map(|j| {
                let w = if j % 2 == 0 { 2.0 } else { 4.0 };
                w * xi(eps + j as f64 * dv).exp()
            })
            .sum();
        let clock = radius * dv * (1.0 + sum + xi(1.0).exp()) / 3.0;
        if a != 0.0 {
            assert!(clock > radius * (1.0 - eps));
        }
        for p in [0.5_f64, 1.0, 2.75] {
            for focusing in [1.0, -1.0] {
                // Evolve Eq. (3.25f) in affine time. Only the endpoint time
                // comes from the clock formula. Flip the focusing sign as control.
                let deriv = |r: f64, y: f64| (y, -focusing * r * (a * y / radius).powi(2) / 4.0);
                let h = clock / (p * n as f64);
                let (mut r, mut y) = (radius * eps, p);
                for _ in 0..n {
                    let k = deriv(r, y);
                    let l = deriv(r + h * k.0 / 2.0, y + h * k.1 / 2.0);
                    let m = deriv(r + h * l.0 / 2.0, y + h * l.1 / 2.0);
                    let s = deriv(r + h * m.0, y + h * m.1);
                    r += h * (k.0 + 2.0 * l.0 + 2.0 * m.0 + s.0) / 6.0;
                    y += h * (k.1 + 2.0 * l.1 + 2.0 * m.1 + s.1) / 6.0;
                }
                if focusing > 0.0 || a == 0.0 {
                    assert!((r / radius - 1.0).abs() < 2e-12);
                    assert!((y / p - (-xi(1.0)).exp()).abs() < 2e-12);
                } else {
                    assert!(r / radius > 1.01);
                }
            }
        }
    }
}

#[test]
fn thermal_cut_with_finite_energy_windows_crosses_a_trace_threshold() {
    // E_j=j, degeneracy 2^j, exp(-beta)=1/b. Scale all masses to
    // integers by b^N. Diamond probabilities (1/4,3/4), I={0}.
    for b in [2_i128, 4] {
        for n in [2_u32, 8, 16] {
            let denom = b.pow(n);
            let mut row_sum = 0;
            let mut absolute_sum = 0;
            let mut negative_only = 0;
            for j in 1..=n {
                let weight = 2_i128.pow(j) * b.pow(n - j);
                for c in [3, -3] {
                    // 16 times v_a (1_I - p)
                    let entry = c * weight;
                    row_sum += entry;
                    absolute_sum += entry.abs();
                    negative_only += entry.min(0);
                }
            }
            let trace = if b == 2 {
                i128::from(n) * denom
            } else {
                denom - denom / 2_i128.pow(n)
            };
            assert_eq!(row_sum, 0);
            assert_eq!(absolute_sum, 6 * trace);
            assert_eq!(negative_only, -3 * trace);
        }
    }
}

#[test]
fn product_completeness_depends_on_complex_phases_and_the_sample() {
    let i = Complex::new(0_i64, 1);
    let v = [Complex::new(1, 0), i];
    let w = v.map(|z| i * z);
    let inner = |a: [Complex<i64>; 2], b: [Complex<i64>; 2]| {
        a.iter()
            .zip(b)
            .map(|(x, y)| x.conj() * y)
            .sum::<Complex<i64>>()
    };
    let (a, b, c) = (inner(v, v), inner(v, w), inner(w, w));
    assert_eq!(a * c - b * b.conj(), Complex::new(0, 0));
    assert_eq!(a.re * c.re - b.re.pow(2), 4);
    // Feed the native real Gram checker a nonorthogonal, singular product
    // basis and two held-out fillings. Only the second has a hidden component.
    let vectors = [[1, 2, 0], [2, 4, 0], [1, 1, 0], [3, 1, 0], [3, 1, 2]];
    let gram: Vec<Vec<i32>> = vectors
        .iter()
        .map(|x| {
            vectors
                .iter()
                .map(|y| x.iter().zip(y).map(|(a, b)| a * b).sum())
                .collect()
        })
        .collect();
    let input =
        std::env::temp_dir().join(format!("null-cone-held-out-{}.json", std::process::id()));
    std::fs::write(
        &input,
        serde_json::json!({"gram":gram,"product_count":3}).to_string(),
    )
    .unwrap();
    let output = Command::new(env!("CARGO_BIN_EXE_null-cone-replay"))
        .arg("gram")
        .arg(&input)
        .output()
        .unwrap();
    std::fs::remove_file(input).unwrap();
    assert!(output.status.success());
    let result: serde_json::Value = serde_json::from_slice(&output.stdout).unwrap();
    assert_eq!(result["rank_product"], 2);
    assert_eq!(
        result["residual_gram"],
        serde_json::json!([["0", "0"], ["0", "4"]])
    );
}
