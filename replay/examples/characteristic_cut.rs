//! Evolve a regular axisymmetric null hypersurface; vary both grids independently.
//! cargo run --example characteristic_cut -- [shear amplitude [angles [affine steps]]]
use null_cone_replay::characteristic::{integrate, OpticalData};
use serde_json::json;
use std::{env, f64::consts::PI, process::ExitCode};

fn run() -> Result<(), String> {
    let args: Vec<_> = env::args().skip(1).collect();
    if args.len() > 3 {
        return Err("expected [amplitude [angular_intervals [affine_steps]]]".into());
    }
    let amplitude = args
        .first()
        .map_or(Ok(0.20), |s| s.parse::<f64>().map_err(|e| e.to_string()))?;
    let angles = args
        .get(1)
        .map_or(Ok(64), |s| s.parse::<usize>().map_err(|e| e.to_string()))?;
    let steps = args
        .get(2)
        .map_or(Ok(96), |s| s.parse::<usize>().map_err(|e| e.to_string()))?;
    if steps < 2 {
        return Err("need two time steps for the endpoint derivative".into());
    }
    let end = 0.9;
    let lambda = -0.15;
    let cone = integrate(
        end,
        steps,
        angles,
        lambda,
        |_| OpticalData {
            radius: 2.0,
            slope: 1.0,
            normal_connection_x: 0.0,
            ingoing_expansion: -0.5,
            ingoing_shear_mixed_xx: 0.0,
        },
        |u, x| {
            let a = amplitude * (1.0 + 0.5 * x);
            (a * (1.5 * u).sin(), 1.5 * a * (1.5 * u).cos())
        },
    )?;
    let history = cone.surfaces;
    let last = history[steps];
    let du = (3.0 * last.integrated_ingoing_expansion
        - 4.0 * history[steps - 1].integrated_ingoing_expansion
        + history[steps - 2].integrated_ingoing_expansion)
        / (2.0 * end / steps as f64);
    let rhs = -4.0 * PI + last.connection_norm_integral + lambda * last.area;
    let data = cone.final_data[angles / 2];
    println!(
        "{}",
        json!({"angular_intervals":angles,"affine_steps":steps,"area":last.area,"integral_R":last.integrated_scalar_curvature,
        "integral_connection_squared":last.connection_norm_integral,"D38_integrated_LHS":du,"D38_integrated_RHS":rhs,"D38_residual":du-rhs,
        "sample_cos_theta":cone.angles_cos[angles/2],"transverse_expansion":data.ingoing_expansion,"transverse_shear_mixed_xx":data.ingoing_shear_mixed_xx})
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
