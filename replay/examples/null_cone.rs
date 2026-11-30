//! Run with no arguments for the bundled case or pass a JSON input file.
use nalgebra::{DMatrix, DVector, Matrix2, Vector2};
use null_cone_replay::{
    ads, amplitudes,
    clock::{self, Shape},
    diamond, focusing,
    gluing::Kernel,
    jt, plane_wave,
    quantum::{self, AngularCell, QuantumShape},
    schwarzschild,
};
use num_complex::Complex64 as C;
use serde::Deserialize;
use serde_json::{json, Value};
use std::{env, f64::consts::PI, fs, process::ExitCode};

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Ray {
    solid_angle: f64,
    log_area_density: f64,
    z1: Vec<f64>,
    z2: Vec<f64>,
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Experiment {
    epsilon: f64,
    panels: usize,
    corner_area: f64,
    initial_affine_slope: f64,
    sky: Vec<Ray>,
    area_in_planck_units: f64,
    oscillator_levels: usize,
    clock_threshold: f64,
    other_area_ratios: Vec<f64>,
    max_angular_degree: u32,
    radial_basis: usize,
    symplectic_scale: f64,
    focusing_budget: f64,
    energy_bins: usize,
    inverse_temperature: f64,
    wave_end: f64,
    wave_mean: [f64; 2],
    wave_covariance: [[f64; 2]; 2],
    pair_coupling: f64,
    horizon_arms: [f64; 2],
    transverse_smearing: f64,
    schwarzschild_radius: f64,
    outer_wall_radius: f64,
    boost_rapidity: f64,
    shear_arm: [f64; 2],
    ads_radius: f64,
    ads_inverse_temperature: f64,
}

fn polynomial(coefficients: &[f64], v: f64) -> (f64, f64) {
    coefficients
        .iter()
        .rev()
        .fold((0.0, 0.0), |(value, derivative), c| {
            (value * v + c, derivative * v + value)
        })
}
impl Ray {
    fn profile(&self, v: f64) -> Shape {
        let (z1, dz1) = polynomial(&self.z1, v);
        let (z2, dz2) = polynomial(&self.z2, v);
        Shape { z1, z2, dz1, dz2 }
    }
}

fn clocks(e: &Experiment, ratio: f64) -> Result<(Value, Vec<f64>), String> {
    let area_input = e.corner_area * ratio;
    let entropy_area = e.area_in_planck_units * ratio;
    if e.sky.is_empty()
        || !(entropy_area > 0.0
            && entropy_area.is_finite()
            && area_input > 0.0
            && area_input.is_finite())
    {
        return Err("empty sky or invalid fixed area".into());
    }
    // Dense diagonalizations grow cubically in the product Hilbert dimension.
    if !(2..=8).contains(&e.oscillator_levels) {
        return Err("example supports 2..=8 levels per polarization".into());
    }
    let shifted = e
        .sky
        .iter()
        .map(|r| r.log_area_density)
        .fold(f64::NEG_INFINITY, f64::max);
    let norm: f64 = e
        .sky
        .iter()
        .map(|r| r.solid_angle * (r.log_area_density - shifted).exp())
        .sum();
    let mut samples = Vec::new();
    let mut generators = Vec::new();
    for r in &e.sky {
        let radius = (area_input * (r.log_area_density - shifted).exp() / norm).sqrt();
        let ray = clock::generator(e.epsilon, radius, e.initial_affine_slope, e.panels, |v| {
            r.profile(v)
        })?;
        let cut = ray.cuts.last().ok_or("missing corner")?;
        samples.push((r.solid_angle, radius, ray.clock));
        generators.push(json!({"radius":radius,"clock":ray.clock,"delta_u":cut.affine_interval,"Xi":cut.focusing_exponent,
            "outgoing_expansion":cut.expansion,"shear_squared":cut.shear_squared,"conformal_variation":ray.conformal_variation}));
    }
    let (area, average) = clock::corner(&samples)?;
    let (q, p) = quantum::oscillator(e.oscillator_levels)?;
    let one = DMatrix::<C>::identity(q.nrows(), q.ncols());
    let (q1, p1, q2, p2) = (
        q.kronecker(&one),
        p.kronecker(&one),
        one.kronecker(&q),
        one.kronecker(&p),
    );
    let dim = q1.nrows();
    let id = DMatrix::identity(dim, dim);
    let cells = e
        .sky
        .iter()
        .map(|r| AngularCell {
            solid_angle: r.solid_angle,
            log_density: &id * C::from(r.log_area_density),
        })
        .collect::<Vec<_>>();
    let amplitude = 1.0 / entropy_area.sqrt();
    let clock = quantum::clock_operator(area_input, e.epsilon, e.panels, &cells, |i, v| {
        let base = e.sky[i].profile(v);
        let angle = PI * (v - e.epsilon) / (1.0 - e.epsilon);
        let (s, c) = angle.sin_cos();
        let freq = PI / (1.0 - e.epsilon);
        // Independent + and × oscillators. The two real radial smearings
        // vanish at both ends: sin²(angle) and sin²(angle) cos(angle).
        let (f, g) = (s * s, s * s * c);
        let (df, dg) = (2.0 * s * c * freq, (2.0 * s * c * c - s * s * s) * freq);
        QuantumShape {
            z1: &id * C::from(base.z1) + (&q1 * C::from(f) + &p1 * C::from(g)) * C::from(amplitude),
            dz1: &id * C::from(base.dz1)
                + (&q1 * C::from(df) + &p1 * C::from(dg)) * C::from(amplitude),
            dz2: &id * C::from(base.dz2)
                + (&q2 * C::from(df) - &p2 * C::from(dg)) * C::from(amplitude),
        }
    })?;
    let mut vacuum = DVector::zeros(dim);
    vacuum[0] = C::from(1.0);
    let (rank, mass) = clock.reading(e.clock_threshold, &vacuum)?;
    let spectrum = clock.spectrum()?;
    Ok((
        json!({"angular_cells":generators,"area":area,"classical_clock":average,"quantum_clock_spectrum":spectrum,
        "area_operator_residual":(&clock.area_operator-id*C::from(area)).norm(),"threshold_rank":rank,"incoming_vacuum_probability":mass}),
        spectrum,
    ))
}

fn radiation(e: &Experiment) -> Result<Value, String> {
    if e.max_angular_degree < 2 {
        return Err("radiative modes begin at j=2".into());
    }
    let mut modes = Vec::new();
    let mut spectra = Vec::new();
    for j in 2..=e.max_angular_degree {
        let s = focusing::sector(
            e.epsilon,
            j,
            e.radial_basis,
            e.panels,
            e.symplectic_scale,
            true,
        )?;
        let g = 2 * (2 * u64::from(j) + 1);
        modes.extend(s.excitation_costs.iter().map(|&nu| (nu, g)));
        spectra.push(json!({"j":j,"multiplicity":g,"costs":s.excitation_costs,"unpaired_directions":s.null_directions}));
    }
    // Sew the Euclidean boundary kernels of the *derived* oscillators.
    // Subtract the vacuum energy to use the same convention as the Bose sum.
    let mut sewn_log_z = 0.0;
    let mut bose_log_z = 0.0;
    for &(nu, multiplicity) in &modes {
        let mass = DMatrix::identity(1, 1);
        let stiffness = DMatrix::from_element(1, 1, nu * nu);
        let slice = Kernel::time_slice(
            &mass,
            &stiffness,
            &DVector::zeros(1),
            e.inverse_temperature / e.panels as f64,
            1.0,
        )?;
        sewn_log_z += multiplicity as f64
            * (slice.repeat(e.panels)?.log_trace()? + e.inverse_temperature * nu / 2.0);
        bose_log_z -= multiplicity as f64 * (-(-e.inverse_temperature * nu).exp_m1()).ln();
    }
    let n = focusing::occupations(
        &modes,
        e.focusing_budget,
        e.energy_bins,
        e.inverse_temperature,
    )?;
    Ok(
        json!({"fixed_corner_connection":true,"spectra":spectra,"sewn_log_Z":sewn_log_z,"bose_log_Z":bose_log_z,"states_at_least":n.lower.to_string(),
        "states_at_most":n.upper.map(|x|x.to_string()),"canonical_log_bound":n.canonical_log_bound}),
    )
}

fn calculate(e: Experiment) -> Result<Value, String> {
    let (reference_clock, reference_spectrum) = clocks(&e, 1.0)?;
    let mut sectors = vec![(e.area_in_planck_units, reference_spectrum)];
    for &ratio in &e.other_area_ratios {
        let (_, spectrum) = clocks(&e, ratio)?;
        sectors.push((e.area_in_planck_units * ratio, spectrum));
    }
    let ensemble = if sectors
        .iter()
        .all(|(_, spectrum)| spectrum.iter().all(|v| *v > e.clock_threshold))
    {
        json!({"sector_ranks":vec![0;sectors.len()], "dimension":0, "entropy":null, "log_Z":null, "mean_area_units":null, "log_cyclic_ratio":null})
    } else {
        let ensemble = diamond::project(&sectors, e.clock_threshold, 2)?;
        json!({"sector_ranks":ensemble.ranks,"dimension":ensemble.dimension,"entropy":ensemble.entropy,"log_Z":ensemble.log_partition,"mean_area_units":ensemble.mean_area_units,"log_cyclic_ratio":ensemble.log_cyclic_ratio})
    };
    let jt = jt::diamond(e.ads_radius, 2.0 * e.ads_radius, e.epsilon)?;
    let (dilaton, slope) = jt::dilaton(jt.clock, 1.0, 0.25, e.panels, |u| 0.5 * u)?;
    let states = jt::states(jt.clock, 8 * e.panels, 4, 1.0, [0.12, 0.2], |u| {
        (PI * u / jt.clock).sin()
    })?;
    let modes = radiation(&e)?;
    let omega = 1.3_f64;
    let kernel = Kernel::time_slice(
        &DMatrix::identity(1, 1),
        &DMatrix::from_element(1, 1, omega.powi(2)),
        &DVector::from_element(1, 0.7),
        0.45 / e.panels as f64,
        1.0,
    )?
    .repeat(e.panels)?;
    let mut projections = Vec::new();
    for levels in [[3, 7], [15, 20], [32, 40]] {
        let out = kernel.boundary_projection([0.8, 1.4], levels)?;
        projections.push(json!({"levels":levels,"log_double":out.log_double,"omitted_probability":1.0-out.retained_probability}));
    }
    let c = e.wave_covariance;
    let w = plane_wave::propagate(
        e.wave_end,
        e.panels,
        Vector2::from(e.wave_mean),
        Matrix2::new(c[0][0], c[0][1], c[1][0], c[1][1]),
        |u| [(2.0 * u).cos(), (1.5 * u).sin()],
    )?;
    let end = w.cuts.last().ok_or("missing final wave cut")?;
    let correlator = w.two_point(e.panels / 2, e.panels)?;
    let a = amplitudes::graviton_pair(e.pair_coupling)?;
    let (h, h2) = amplitudes::horizon(e.horizon_arms[0], e.horizon_arms[1], e.transverse_smearing)?;
    let smear = null_cone_replay::shear::pair(
        (e.shear_arm[0], e.shear_arm[1]),
        (e.shear_arm[0], e.shear_arm[1]),
        e.boost_rapidity,
        e.transverse_smearing,
        [0.1, 0.1],
        e.panels,
    )?;
    let heat = schwarzschild::heat_coefficient();
    let temperature = e.ads_inverse_temperature / e.ads_radius;
    let ads_channel = |channel| -> Result<Value, String> {
        let trace = ads::thermal_trace(ads::Content::Channel(channel), temperature, 1e-13, 10000)?;
        let fd = ads::radial_frequency(channel, 2, 0, e.ads_radius, e.panels)?;
        let exact = ads::frequency(channel, 2, 0, e.ads_radius)?;
        Ok(
            json!({"lowest_frequency":exact,"finite_difference_frequency":fd,"log_Z":trace.log_z,
            "series_tail_bound":trace.series_tail,"terms":trace.terms}),
        )
    };
    let axial = ads_channel(ads::Polarization::Axial)?;
    let polar = ads_channel(ads::Polarization::Polar)?;
    let both = ads::thermal_trace(ads::Content::Both, temperature, 1e-13, 10000)?;
    Ok(json!({"clocks":reference_clock,
        "projected_area_ensemble":ensemble,
        "JT":{"clock":jt.clock,"corner_dilaton":dilaton,"corner_dilaton_slope":slope,"weyl_shifts":states.weyl_shifts,"log_trace_compression":states.log_trace_compression},"radiative_focusing":modes,"pair_amplitude":[a.re,a.im],
        "two_boundary_projection":projections,
        "horizon":{"shear_correlator":h,"connected_square":h2},
        "smeared_boost":{"G_LR":smear.cross,"boosted_G_LR":smear.boosted_cross,"sine_response":smear.boosted_expectation-smear.expectation},
        "global_ads_axial":axial,"global_ads_polar":polar,
        "global_ads_graviton":{"log_Z":both.log_z,"one_particle_trace":ads::one_particle(ads::Content::Both,temperature)?,
        "series_tail_bound":both.series_tail,"terms":both.terms},
        "rosen_wave":{"G_xx_xy_mid_end":correlator[(0,1)],"G_xy_xy_mid_end":correlator[(1,1)],
          "mean_metric_shift_xx":end.mean_metric_shift[(0,0)],"linear_Ruu_of_mean_shift":end.linear_ricci_of_shift,
          "quadratic_Ruu_source":end.quadratic_ricci_source,
          "max_backreaction_residual":w.cuts.iter().map(|c|(c.linear_ricci_of_shift+c.quadratic_ricci_source).abs()).fold(0.0,f64::max)},
        "schwarzschild":{"spin_two":heat.tensor_over_kretschmann.to_string(),"vector_ghost":heat.ghost_over_kretschmann.to_string(),
          "spin_two_minus_two_ghosts":heat.graviton_minus_two_ghosts.to_string(),"fixed_mass_log_area":heat.fixed_mass.to_string(),
          "saddle_q":heat.saddle_q.to_string(),"bulk_integral_to_wall":schwarzschild::bulk_curvature_integral(e.schwarzschild_radius,e.outer_wall_radius)?}}))
}

fn run() -> Result<(), String> {
    let args: Vec<_> = env::args_os().skip(1).collect();
    let raw = match args.as_slice() {
        [] => include_str!("../fixtures/native_cone.json").into(),
        [path] => fs::read_to_string(path).map_err(|e| e.to_string())?,
        _ => return Err("usage: null_cone [input.json]".into()),
    };
    let e = serde_json::from_str(&raw).map_err(|e| e.to_string())?;
    println!(
        "{}",
        serde_json::to_string_pretty(&calculate(e)?).map_err(|e| e.to_string())?
    );
    Ok(())
}
fn main() -> ExitCode {
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            eprintln!("{e}");
            ExitCode::FAILURE
        }
    }
}
