use nalgebra::{DMatrix, DVector, Matrix2, Vector2};
use null_cone_replay::{
    ads, amplitudes,
    clock::{self, Shape},
    focusing, plane_wave,
    quantum::{self, AngularCell, Matrix, QuantumShape},
    schwarzschild,
};
use num_complex::Complex64 as C;
use std::f64::consts::PI;

fn near(a: f64, b: f64, rel: f64, abs: f64) {
    assert!(
        (a - b).abs() <= abs + rel * b.abs(),
        "{a:.16e} differs from {b:.16e}"
    );
}
fn id(n: usize) -> Matrix {
    Matrix::identity(n, n)
}

#[test]
fn optical_tensors_and_clock_match_integrated_log_shear() {
    let eps = 0.3_f64;
    let r = 1.7;
    let gamma = 0.8_f64;
    let profile = |v: f64| Shape {
        z1: 0.0,
        z2: gamma * (v / eps).ln(),
        dz1: 0.0,
        dz2: gamma / v,
    };
    let c = gamma * gamma / 4.0;
    let expected = r * (eps.powf(-c) - eps) / (1.0 + c);
    let mut error = 1.0;
    for n in [16, 32, 64, 128] {
        let ray = clock::generator(eps, r, 2.5, n, profile).unwrap();
        let e = (ray.clock - expected).abs();
        assert!(e < error / 8.0, "refinement {e} vs {error}");
        error = e;
        let cut = ray.cuts.last().unwrap();
        let inverse = cut.metric.try_inverse().unwrap();
        near((inverse * cut.shear).trace(), 0.0, 0.0, 3e-15);
        near(
            (inverse * cut.null_extrinsic_curvature).trace(),
            cut.expansion,
            2e-15,
            0.0,
        );
        near(
            (inverse * cut.shear * inverse * cut.shear).trace(),
            cut.shear_squared,
            1e-14,
            0.0,
        );
        near(cut.affine_interval * 2.5, ray.clock, 1e-15, 0.0);
        near(
            ray.conformal_variation,
            2.0_f64.sqrt() * gamma * (1.0 / eps).ln(),
            2e-5,
            0.0,
        );
    }
    let a = clock::corner(&[(PI, 1.0, 2.0), (3.0 * PI, 2.0, 4.0)]).unwrap();
    near(a.0, 13.0 * PI, 1e-15, 0.0);
    near(a.1, 26.0 / 7.0, 1e-15, 0.0);
    assert!(clock::generator(eps, r, -1.0, 64, profile).is_err());
}

#[test]
fn quantum_clock_agrees_with_both_scalar_channels() {
    let eps = 0.25_f64;
    let gamma = 0.7_f64;
    let cells = [AngularCell {
        solid_angle: 4.0 * PI,
        log_density: id(2) * C::from(700.0),
    }];
    let mut prev = 10.0;
    for n in [32, 64, 128] {
        let q = quantum::clock_operator(4.0 * PI, eps, n, &cells, |_, v| QuantumShape {
            z1: Matrix::zeros(2, 2),
            dz1: Matrix::zeros(2, 2),
            dz2: Matrix::from_diagonal(&DVector::from_vec(vec![C::from(0.0), C::from(gamma / v)])),
        })
        .unwrap();
        let c = gamma * gamma / 4.0;
        let expected = (eps.powf(-c) - eps) / (1.0 + c);
        let vals = q.spectrum().unwrap();
        near(vals[0], 1.0 - eps, 1e-13, 0.0);
        let delta = (vals[1] - expected).abs();
        assert!(delta < prev / 3.0);
        prev = delta;
        let psi = DVector::from_vec(vec![C::new(0.6, 0.0), C::new(0.0, 0.8)]);
        let (rank, mass) = q.reading((vals[0] + vals[1]) * 0.5, &psi).unwrap();
        assert_eq!(rank, 1);
        near(mass, 0.36, 1e-13, 0.0);
    }
}

#[test]
fn quantum_ordering_is_covariant_for_complex_noncommuting_area_data() {
    let (x, p) = quantum::oscillator(2).unwrap();
    let a = Matrix::from_row_slice(2, 2, &[C::from(1.0), C::i(), C::i(), C::from(1.0)])
        * C::from(0.5_f64.sqrt());
    let solve = |u: &Matrix| {
        let rotate = |m: &Matrix| u * m * u.adjoint();
        let cells = [
            AngularCell {
                solid_angle: PI,
                log_density: rotate(&x),
            },
            AngularCell {
                solid_angle: 3.0 * PI,
                log_density: rotate(&p),
            },
        ];
        quantum::clock_operator(3.0, 0.2, 24, &cells, |i, v| QuantumShape {
            z1: rotate(&(&x * C::from(v * 0.3))),
            dz1: rotate(&(&x * C::from(0.3))),
            dz2: rotate(&((&p + &x * C::from(0.4)) * C::from(0.5 + i as f64 * v))),
        })
        .unwrap()
    };
    assert!((&x * &p - &p * &x).norm() > 0.1);
    let q = solve(&id(2));
    let t = solve(&a);
    assert!((&q.area_operator - id(2) * C::from(3.0)).norm() < 2e-12);
    assert!((&t.clock - &a * &q.clock * a.adjoint()).norm() < 2e-12);
    assert!(q.spectrum().unwrap()[0] >= 0.8 * (3.0 / (4.0 * PI)).sqrt() - 1e-13);
}

#[test]
fn transverse_normal_connection_matches_independent_initial_value_integral() {
    let (eps, j, k) = (0.25_f64, 4_u32, 3_usize);
    let length = 1.0 - eps;
    let tj = (((j - 1) * (j + 2)) as f64 / 2.0).sqrt();
    let s = focusing::sector(eps, j, k, 1024, 1.0, false).unwrap();
    let n = 8192;
    let h = length / n as f64;
    let derivative = |v: f64, m: usize| {
        let w = m as f64 * PI / length;
        let a = w * (v - eps);
        w * a.cos() / v - a.sin() / v.powi(2)
    };
    let (mut conn, mut energy, mut ibp_lhs, mut ibp_rhs, mut pairing) = (0.0, 0.0, 0.0, 0.0, 0.0);
    for i in 0..n {
        let v = eps + (i as f64 + 0.5) * h;
        let dh = derivative(v, k);
        let dg = derivative(v, 2);
        let hv = (k as f64 * PI * (v - eps) / length).sin() / v;
        let gv = (2.0 * PI * (v - eps) / length).sin() / v;
        let inc = -0.5 * tj * h * v * v * dh;
        let omega = (conn + inc * 0.5) / (v * v);
        conn += inc;
        energy += h * (omega * omega + v * v * dh * dh / 8.0);
        ibp_lhs += h * v * v * dh * gv;
        ibp_rhs += h * 2.0 / tj * v * v * omega * dg;
        pairing += h * v * v * (dh * gv - dg * hv);
    }
    let mut c = vec![0.0; k];
    c[k - 1] = 1.0;
    near(s.quadratic_cost(&c).unwrap(), energy, 1e-7, 0.0);
    near(ibp_lhs, ibp_rhs, 1e-7, 0.0);
    near(s.symplectic[(k - 1, 1)], pairing, 1e-7, 0.0);
    assert_eq!(s.null_directions, 1);
    let fixed = focusing::sector(eps, j, 5, 128, 1.0, true).unwrap();
    for c in fixed.basis.column_iter() {
        let end: f64 = c
            .iter()
            .enumerate()
            .filter(|(i, _)| i % 2 == 0)
            .map(|(i, v)| v / (i + 1) as f64)
            .sum();
        near(end, 0.0, 0.0, 1e-15);
    }
    let refined = focusing::sector(eps, j, 5, 512, 2.0, true).unwrap();
    for (a, b) in fixed.excitation_costs.iter().zip(refined.excitation_costs) {
        near(*a, 2.0 * b, 8e-6, 0.0);
    }
}

#[test]
fn occupancy_bins_enclose_explicit_bosonic_counts() {
    let n = focusing::occupations(&[(1.0, 2), (2.0, 1)], 4.0, 32, 0.8).unwrap();
    let total = (0..=4)
        .flat_map(|a| (0..=4 - a).map(move |b| 1 + (4 - a - b) / 2))
        .sum::<u32>();
    assert_eq!(n.lower, total.into());
    assert_eq!(n.upper, Some(n.lower.clone()));
    assert!(n.canonical_log_bound > f64::from(total).ln());
    let edge = f64::from_bits(1.0_f64.to_bits() + 1);
    let n = focusing::occupations(&[(edge, 1)], 3.0, 3, 1.0).unwrap();
    assert!(n.lower <= 3u32.into() && n.upper.unwrap() >= 3u32.into());
    assert!(focusing::occupations(&[(0.001, 1)], 1.0, 8, 1.0)
        .unwrap()
        .upper
        .is_none());
}

#[test]
fn backreaction_matches_an_exact_gaussian_tidal_perturbation() {
    let variance = 0.03;
    let w = plane_wave::propagate(
        1.5,
        64,
        Vector2::zeros(),
        Matrix2::new(variance, 0.0, 0.0, 0.0),
        |_| [1.0, 1.0],
    )
    .unwrap();
    let u = 1.5_f64;
    let last = w.cuts.last().unwrap();
    // a=cosh(sqrt(c)u), b=cos(sqrt(c)u). The c² term of either squared
    // scale factor is u⁴/3. Average it over centered c of variance Σ.
    near(
        last.mean_metric_shift[(0, 0)],
        variance * u.powi(4) / 3.0,
        1e-12,
        0.0,
    );
    near(
        last.linear_ricci_of_shift,
        -4.0 * variance * u * u,
        1e-12,
        0.0,
    );
    near(
        last.quadratic_ricci_source,
        4.0 * variance * u * u,
        1e-12,
        0.0,
    );
    near(
        w.two_point(32, 64).unwrap()[(0, 3)],
        -variance * (u / 2.0).powi(2) * u * u,
        1e-12,
        0.0,
    );
    let mean = Vector2::new(0.15, 0.04);
    let shift = Vector2::new(0.0001, 0.0);
    let solve = |p| {
        plane_wave::propagate(1.5, 96, p, Matrix2::zeros(), |v| [(2.0 * v).cos(), v.sin()]).unwrap()
    };
    let (a, b, m) = (solve(mean + shift), solve(mean - shift), solve(mean));
    let fd = (a.cuts[96].metric - b.cuts[96].metric) / (2.0 * shift[0]);
    assert!((fd - m.cuts[96].metric_derivatives[0]).norm() < 1e-8);
    assert!(
        plane_wave::propagate(3.0, 128, Vector2::new(1.0, 0.0), Matrix2::zeros(), |_| [
            1.0, 0.0
        ])
        .is_err()
    );
}

#[test]
fn schwarzschild_spin_and_ghost_traces_and_radial_integral() {
    use schwarzschild::Rational as R;
    let a = schwarzschild::heat_coefficient();
    assert_eq!(a.tensor_over_kretschmann, R::new(19, 18));
    assert_eq!(a.ghost_over_kretschmann, R::new(-11, 180));
    assert_eq!(a.fixed_mass, R::new(106, 45));
    assert_eq!(a.saddle_q, R::new(257, 302));
    for r in [0.7, 2.0, 10.5] {
        near(
            schwarzschild::kretschmann(r, 3.0 * r).unwrap(),
            12.0 * r * r / (3.0 * r).powi(6),
            1e-14,
            0.0,
        );
        near(
            schwarzschild::bulk_curvature_integral(r, f64::INFINITY).unwrap(),
            64.0 * PI * PI,
            1e-14,
            0.0,
        );
    }
}

#[test]
fn ads_radial_solver_and_unrestricted_bose_sum() {
    use ads::{
        Content,
        Polarization::{Axial, Polar},
    };
    for channel in [Axial, Polar] {
        for (l, n) in [(2, 0), (3, 1), (8, 4)] {
            let exact = ads::frequency(channel, l, n, 1.3).unwrap();
            let mut prior = 10.0;
            for grid in [64, 128, 256] {
                let err = (ads::radial_frequency(channel, l, n, 1.3, grid).unwrap() - exact).abs();
                assert!(err < prior / 3.4);
                prior = err;
            }
        }
    }
    for x in [0.36_f64, 0.8, 2.0] {
        let mut both = 0.0;
        for channel in [Axial, Polar] {
            let mut log_z = 0.0;
            let mut z1 = 0.0;
            for l in 2..160 {
                for n in 0..160 {
                    let b = (-x * ads::frequency(channel, l, n, 1.0).unwrap()).exp();
                    z1 += f64::from(2 * l + 1) * b;
                    log_z -= f64::from(2 * l + 1) * (-b).ln_1p();
                }
            }
            let content = Content::Channel(channel);
            near(ads::one_particle(content, x).unwrap(), z1, 3e-13, 0.0);
            let z = ads::thermal_trace(content, x, 1e-14, 1000).unwrap();
            near(z.log_z, log_z, 3e-13, 1e-14);
            assert!(z.series_tail <= 1e-14);
            both += log_z;
        }
        // Conserved spin-2 boundary primary: five components at Δ=3
        // and three null divergence descendants at Δ=4, in d=3.
        let q = (-x).exp();
        let character = q.powi(3) * (5.0 - 3.0 * q) / (1.0 - q).powi(3);
        near(
            ads::one_particle(Content::Both, x).unwrap(),
            character,
            3e-14,
            0.0,
        );
        near(
            ads::thermal_trace(Content::Both, x, 1e-14, 1000)
                .unwrap()
                .log_z,
            both,
            3e-13,
            1e-14,
        );
    }
    assert!(ads::thermal_trace(Content::Both, 0.01, 1e-15, 1).is_err());
}

#[test]
fn horizon_extreme_arm_and_unit_circle_pair_branches() {
    for a in [-48.0_f64, -24.0, -1.0, -0.99, 0.0, 1.01, 24.0, 48.0] {
        let u = (a / 2.0).exp();
        let v = u.recip();
        let (h, c) = amplitudes::horizon(u, v, 2.5).unwrap();
        near(h, -2.5 / (u + v).powi(2), 2e-14, 0.0);
        near(c, 2.0 * h * h, 1e-15, 0.0);
    }
    for g in [0.2, 1.7, 3.4, 8.5] {
        let series: C = (1..=10000)
            .map(|j| {
                let k = f64::from(j);
                C::from_polar(0.5 * g * g / (k * k), -2.0 * k * g)
            })
            .sum();
        let value = amplitudes::graviton_pair(g).unwrap();
        assert!((series - value).norm() < g * g / (2.0 * 10000.0));
    }
    let a = amplitudes::graviton_pair(PI / 2.0).unwrap();
    near(a.re, -PI.powi(4) / 96.0, 2e-14, 0.0);
    near(a.im, 0.0, 0.0, 5e-13);
}

#[test]
fn gaussians_glue_with_sources_and_the_free_cylinder_has_a_zero_mode() {
    use null_cone_replay::gluing::Kernel;
    let beta = 1.3;
    let m = DMatrix::identity(2, 2);
    let k = DMatrix::from_row_slice(2, 2, &[2.5, -1.5, -1.5, 2.5]); // frequencies 1,2
    let j = DVector::from_vec(vec![0.3, -0.2]);
    let expected = -[1.0_f64, 2.0]
        .iter()
        .map(|x| (2.0 * (beta * x / 2.0).sinh()).ln())
        .sum::<f64>()
        + 0.5 * beta * j.dot(&(k.clone().try_inverse().unwrap() * &j));
    let mut prev = 1.0;
    for n in [8, 16, 32, 64] {
        let slice = Kernel::time_slice(&m, &k, &j, beta / n as f64, 1.0).unwrap();
        let joined = slice.repeat(n).unwrap();
        let err = (joined.log_trace().unwrap() - expected).abs();
        assert!(err < prev / 3.5);
        prev = err;
        let split = slice
            .repeat(3)
            .unwrap()
            .glue(&slice.repeat(n - 3).unwrap())
            .unwrap();
        near(
            split.log_amplitude(&j, &(-&j)).unwrap(),
            joined.log_amplitude(&j, &(-&j)).unwrap(),
            1e-12,
            1e-12,
        );
    }
    let free = Kernel::time_slice(&m, &DMatrix::zeros(2, 2), &DVector::zeros(2), 0.5, 1.0).unwrap();
    assert!(free.log_amplitude(&j, &j).unwrap().is_finite());
    assert!(free.log_trace().is_err());
}

#[test]
fn angular_hierarchy_closes_the_gauss_bonnet_and_cross_focusing_integrals() {
    use null_cone_replay::characteristic::{integrate, OpticalData};
    let r0 = 2.0;
    let lambda = -0.15;
    let initial = |_| OpticalData {
        radius: r0,
        slope: 1.0,
        normal_connection_x: 0.0,
        ingoing_expansion: -1.0 / r0,
        ingoing_shear_mixed_xx: 0.0,
    };
    let round = integrate(0.9, 48, 32, lambda, initial, |_, _| (0.0, 0.0)).unwrap();
    let r = r0 + 0.9;
    let theta = -1.0 / r + lambda * (r.powi(3) - r0.powi(3)) / (3.0 * r * r);
    near(round.final_data[5].ingoing_expansion, theta, 1e-8, 0.0);
    let solve = |n| {
        integrate(0.9, 64, n, lambda, initial, |u, x| {
            let a = 0.2 * (1.0 + 0.5 * x);
            (a * (1.5 * u).sin(), 1.5 * a * (1.5 * u).cos())
        })
        .unwrap()
    };
    let c = solve(64);
    let refined = solve(128);
    assert!(refined.final_data[64].ingoing_shear_mixed_xx.abs() > 0.005);
    let n = refined.surfaces.len() - 1;
    let last = refined.surfaces[n];
    assert!(last.connection_norm_integral > 0.1);
    near(last.integrated_scalar_curvature, 8.0 * PI, 1e-14, 0.0);
    near(
        c.surfaces[n].connection_norm_integral,
        last.connection_norm_integral,
        0.003,
        0.0,
    );
    let expected = -4.0 * PI + last.connection_norm_integral + lambda * last.area;
    let rate = (3.0 * last.integrated_ingoing_expansion
        - 4.0 * refined.surfaces[n - 1].integrated_ingoing_expansion
        + refined.surfaces[n - 2].integrated_ingoing_expansion)
        / (2.0 * last.u / n as f64);
    near(rate, expected, 5e-5, 0.0);
}

#[test]
fn jt_flux_clock_states_and_projected_area_entropy() {
    use null_cone_replay::{diamond, jt};
    let cone = jt::diamond(1.4, 2.3, 0.27).unwrap();
    let t = cone.clock;
    let (phi, slope) = jt::dilaton(t, 2.0, 0.4, 64, |u| 0.6 * u).unwrap();
    near(phi, 2.0 + 0.4 * t - 0.36 * t.powi(4) / 12.0, 1e-13, 0.0);
    near(slope, 0.4 - 0.36 * t.powi(3) / 3.0, 1e-13, 0.0);
    let states = jt::states(t, 2048, 12, 1.0, [0.21, 0.13], |u| (PI * u / t).sin()).unwrap();
    assert!((states.gram - id(12)).norm() < 2e-5);
    near(states.weyl_shifts[7], 2.0 * PI * 7.0 * 0.75, 1e-13, 0.0);
    near(
        states.log_trace_compression,
        (12.0_f64).ln() - 2.0 * PI * 0.34,
        1e-14,
        0.0,
    );
    let ensemble = diamond::project(
        &[(1000.0, vec![1.0, 1.5, 1.0]), (1001.0, vec![1.0, 1.25])],
        1.1,
        2,
    )
    .unwrap();
    assert_eq!(ensemble.ranks, [2, 1]);
    let z = 2.0 + (-1.0_f64).exp();
    let p = [1.0 / z, 1.0 / z, (-1.0_f64).exp() / z];
    near(
        ensemble.entropy,
        -p.iter().map(|x| x * x.ln()).sum::<f64>(),
        1e-14,
        0.0,
    );
    near(
        ensemble.log_cyclic_ratio,
        p.iter().map(|x| x * x).sum::<f64>().ln(),
        1e-14,
        0.0,
    );
    assert!(diamond::project(&[(2.0, vec![1.0])], 0.5, 2).is_err());
}

#[test]
fn null_shear_boost_with_disjoint_compact_support() {
    use null_cone_replay::shear::{fourier, pair};
    let p = pair((1.0, 0.2), (1.1, 0.28), 0.8, 1.0, [0.1, -0.1], 128).unwrap();
    let b = 0.8_f64.exp();
    // Independent positive-frequency cross contraction, as opposed to the
    // spatial double integral in the implementation.
    let h = 0.005;
    let spectral = |boost: f64| {
        (0..120000)
            .map(|i| {
                let k = (i as f64 + 0.5) * h;
                h * k
                    * boost
                    * fourier(k * 0.2)
                    * fourier(k * boost * 0.28)
                    * (k * (1.0 + boost * 1.1)).cos()
            })
            .sum::<f64>()
    };
    near(spectral(1.0), p.cross, 1e-5, 0.0);
    near(spectral(b), p.boosted_cross, 3e-5, 0.0);
    assert!(p.expectation > p.boosted_expectation && p.boosted_expectation > 0.0);
    near(fourier(PI), 0.5, 1e-14, 0.0);
    let narrow = pair((1.0, 0.004), (1.0, 0.004), 0.8, 1.0, [0.001, 0.001], 96).unwrap();
    near(
        narrow.boosted_cross / narrow.cross,
        4.0 * b / (1.0 + b).powi(2),
        1e-6,
        0.0,
    );
    assert!(pair((0.2, 0.3), (1.0, 0.1), 0.0, 1.0, [1.0, 1.0], 64).is_err());
}

#[test]
fn two_boundary_norm_and_product_overlaps_are_computed_separately() {
    use null_cone_replay::gluing::Kernel;
    let n = 128;
    let t = 0.45;
    let omega = 1.3_f64;
    let mass = DMatrix::identity(1, 1);
    let k = DMatrix::from_element(1, 1, omega * omega);
    let slab = Kernel::time_slice(&mass, &k, &DVector::zeros(1), t / n as f64, 1.0)
        .unwrap()
        .repeat(n)
        .unwrap();
    let p = slab.boundary_projection([omega, omega], [3, 7]).unwrap();
    near(p.log_double, -(2.0 * (t * omega).sinh()).ln(), 1e-5, 1e-6);
    near(
        1.0 - p.retained_probability,
        (-2.0 * t * omega * 3.0).exp(),
        1e-5,
        1e-8,
    );
    near(
        p.coefficients[(1, 1)] / p.coefficients[(0, 0)],
        (-t * omega).exp(),
        5e-6,
        0.0,
    );
    let shifted = Kernel::time_slice(&mass, &k, &DVector::from_element(1, 0.7), t / n as f64, 1.0)
        .unwrap()
        .repeat(n)
        .unwrap();
    let q = shifted.boundary_projection([0.8, 1.4], [3, 7]).unwrap();
    let medium = shifted.boundary_projection([0.8, 1.4], [15, 20]).unwrap();
    let full = shifted.boundary_projection([0.8, 1.4], [32, 40]).unwrap();
    assert!(q.coefficients[(1, 0)].abs() > 0.01);
    assert!(medium.retained_probability > q.retained_probability);
    assert!(full.retained_probability > medium.retained_probability);
    assert!(1.0 - medium.retained_probability > 8e-6);
    near(full.retained_probability, 1.0, 0.0, 3e-6);
}

#[test]
fn angular_radii_solve_the_affine_raychaudhuri_equation_at_each_latitude() {
    use null_cone_replay::characteristic::{integrate, OpticalData};
    let (end, rate) = (0.75, 0.4);
    let cone = integrate(
        end,
        48,
        24,
        0.0,
        |_| OpticalData {
            radius: 2.0,
            slope: 0.8,
            normal_connection_x: 0.0,
            ingoing_expansion: -0.5,
            ingoing_shear_mixed_xx: 0.0,
        },
        |u, _| (rate * u, rate),
    )
    .unwrap();
    for (&x, cut) in cone.angles_cos.iter().zip(&cone.final_data) {
        // γ=(1−x²) rate u. Along each ray r''+k²r=0 independently of
        // transverse curvature, connection and the integrated cut identities.
        let k = (1.0 - x * x) * rate;
        let (sin, cos) = (k * end).sin_cos();
        let r = if k == 0.0 {
            2.0 + 0.8 * end
        } else {
            2.0 * cos + 0.8 * sin / k
        };
        near(cut.radius, r, 1e-11, 1e-13);
        near(cut.slope, 0.8 * cos - 2.0 * k * sin, 1e-11, 1e-13);
    }
}

#[test]
fn ordered_clock_recovers_the_noncommuting_rank_one_projector() {
    let a = 0.43_f64;
    let z = Matrix::from_diagonal(&DVector::from_vec(vec![C::from(a), C::from(-a)]));
    let d = Matrix::from_row_slice(
        2,
        2,
        &[
            C::from(1.0),
            C::new(0.0, -1.0),
            C::new(0.0, 1.0),
            C::from(1.0),
        ],
    );
    let cells = [AngularCell {
        solid_angle: 4.0 * PI,
        log_density: Matrix::zeros(2, 2),
    }];
    // D=2P with P a rank-one projector. The paper's order gives
    // D exp(2Z) D = 4 cosh(2a) P. The reversed positive factorization
    // has the same nonzero eigenvalue, but a different eigenspace.
    let k = (2.0 * a).cosh() / 2.0;
    let mut term = 1.0;
    let mut integral = 1.0;
    for n in 1..=40 {
        term *= k / f64::from(n);
        integral += term / f64::from(2 * n + 1);
    }
    let expected = id(2) + &d * C::from((integral - 1.0) / 2.0);
    let mut prior = 1.0;
    for steps in [32, 64, 128] {
        let q = quantum::clock_operator(4.0 * PI, 0.0, steps, &cells, |_, _| QuantumShape {
            z1: z.clone(),
            dz1: Matrix::zeros(2, 2),
            dz2: d.clone(),
        })
        .unwrap();
        let err = (&q.clock - &expected).norm();
        assert!(err < prior / 3.8, "matrix error {err} after {prior}");
        prior = err;
    }
    assert!(prior < 1e-5);
}

#[test]
fn sewn_free_particle_keeps_its_divergent_trace() {
    use null_cone_replay::gluing::Kernel;
    let free = Kernel::time_slice(
        &DMatrix::identity(1, 1),
        &DMatrix::zeros(1, 1),
        &DVector::zeros(1),
        1.0,
        1.0,
    )
    .unwrap();
    for count in [2, 3, 16, 257] {
        let joined = free.repeat(count).unwrap();
        near(
            joined
                .log_amplitude(&DVector::zeros(1), &DVector::zeros(1))
                .unwrap(),
            -0.5 * (2.0 * PI * count as f64).ln(),
            2e-12,
            0.0,
        );
        assert!(joined
            .log_trace()
            .unwrap_err()
            .contains("translational zero mode"));
    }
}

#[test]
fn free_reflected_double_cannot_normalize_boundary_coefficients() {
    use null_cone_replay::gluing::Kernel;
    let free = Kernel::time_slice(
        &DMatrix::identity(1, 1),
        &DMatrix::zeros(1, 1),
        &DVector::zeros(1),
        1.0,
        1.0,
    )
    .unwrap();
    assert!(free
        .boundary_projection([1.0, 1.0], [8, 8])
        .unwrap_err()
        .contains("translational zero mode"));
}

#[test]
fn closed_gaussian_distinguishes_shared_flat_directions_from_resolved_curvature() {
    use null_cone_replay::gluing::Kernel;
    let slice = |k: &DMatrix<f64>, scale: f64| {
        Kernel::time_slice(
            &(DMatrix::identity(2, 2) * scale),
            &(k * scale),
            &DVector::zeros(2),
            1.0,
            1.0,
        )
        .unwrap()
    };
    let first = DMatrix::from_diagonal(&DVector::from_vec(vec![0.0, 2.0]));
    let second = DMatrix::from_diagonal(&DVector::from_vec(vec![2.0, 0.0]));
    let rotated = DMatrix::from_row_slice(2, 2, &[1.0, -1.0, -1.0, 1.0]);
    for scale in [1e-10, 1.0, 1e10] {
        let a = slice(&first, scale);
        assert!(a
            .repeat(2)
            .unwrap()
            .log_trace()
            .unwrap_err()
            .contains("translational zero mode"));
        assert!(a
            .glue(&slice(&second, scale))
            .unwrap()
            .log_trace()
            .unwrap()
            .is_finite());
        assert!(slice(&rotated, scale)
            .repeat(7)
            .unwrap()
            .log_trace()
            .is_err());
        let soft = DMatrix::from_diagonal(&DVector::from_vec(vec![1e-17, 2.0]));
        assert!(slice(&soft, scale)
            .repeat(2)
            .unwrap()
            .log_trace()
            .unwrap_err()
            .contains("unresolved"));
        let resolved = &rotated + DMatrix::identity(2, 2) * 1e-7;
        assert!(slice(&resolved, scale)
            .repeat(7)
            .unwrap()
            .log_trace()
            .unwrap()
            .is_finite());
    }
}

#[test]
fn weak_shear_sources_retain_the_relative_boost_signal() {
    use null_cone_replay::shear;
    for (a, b) in [(1e-9, 1e-9), (1e-8, 1e-8), (1e-9, -1e-9)] {
        let p = shear::pair((1.0, 0.2), (1.0, 0.2), 0.8, 1.0, [a, b], 128).unwrap();
        let envelope = (-0.5 * (a * a * p.var_left + b * b * p.var_right)).exp();
        let exact = |g: f64| envelope * (a * b * g).sinh();
        near(p.expectation, exact(p.cross), 3e-15, 0.0);
        near(p.boosted_expectation, exact(p.boosted_cross), 3e-15, 0.0);
        near(
            p.boosted_expectation - p.expectation,
            exact(p.boosted_cross) - exact(p.cross),
            8e-15,
            0.0,
        );
    }
    let strong = shear::pair((1.0, 0.2), (1.0, 0.2), 0.8, 1.0, [100.0, 100.0], 128).unwrap();
    assert_eq!(strong.expectation, 0.0);
    assert_eq!(strong.boosted_expectation, 0.0);
}

#[test]
fn open_sewing_checks_the_shared_hessian_before_integrating() {
    use null_cone_replay::gluing::Kernel;
    let eye = DMatrix::identity(2, 2);
    let zero = DVector::zeros(2);
    let k = DMatrix::from_row_slice(2, 2, &[0.0, 1.0, 1.0, -1.5]);
    // D/scale = [[2, 1], [1, 1/2]] + shift I. The unshifted null vector is (1, -2).
    for scale in [2.0_f64.powi(-40), 1.0, 2.0_f64.powi(40)] {
        let slice = |shift: f64| {
            Kernel::time_slice(
                &(&eye * scale),
                &((&k + &eye * shift) * scale),
                &zero,
                1.0,
                1.0,
            )
            .unwrap()
        };
        let resolved_shift = 0.01;
        let positive = slice(resolved_shift);
        let log_amplitude = positive
            .glue(&positive)
            .unwrap()
            .log_amplitude(&zero, &zero)
            .unwrap();
        // det(D) = scale^2 * shift * (2.5 + shift).
        let expected =
            (scale / (2.0 * PI)).ln() - 0.5 * (resolved_shift * (2.5 + resolved_shift)).ln();
        near(log_amplitude, expected, 0.0, 1e-13);
        for shift in [0.0, -0.01] {
            let bad = slice(shift);
            assert!(
                bad.glue(&bad).is_err(),
                "accepted shift {shift} at scale {scale}"
            );
        }
    }
}

#[test]
fn repeated_open_sewing_checks_the_inherited_endpoint_precision() {
    use null_cone_replay::gluing::Kernel;
    let zero = DVector::zeros(1);
    let slice = |shift: f64| {
        Kernel::time_slice(
            &DMatrix::from_element(1, 1, 2.0),
            &DMatrix::from_element(1, 1, -2.0 + shift),
            &zero,
            1.0,
            1.0,
        )
        .unwrap()
    };
    // With two slices the one internal pivot is 2. With three slices the
    // unreduced internal matrix has diagonal 2+shift and off-diagonal -2.
    let two = slice(0.0).repeat(2).unwrap();
    near(
        two.log_amplitude(&zero, &zero).unwrap(),
        -0.5 * PI.ln(),
        0.0,
        5e-15,
    );
    let shift = 1.0 / 32.0;
    let three = slice(shift).repeat(3).unwrap();
    let determinant = shift * (4.0 + shift);
    let expected = (2.0 * PI).ln() - 1.5 * PI.ln() - 0.5 * determinant.ln();
    near(
        three.log_amplitude(&zero, &zero).unwrap(),
        expected,
        0.0,
        2e-14,
    );
    for shift in [0.0, -1.0 / 32.0, 2.0_f64.powi(-49)] {
        assert!(slice(shift).repeat(3).is_err(), "accepted shift {shift}");
    }
}
