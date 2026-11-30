//! Native calculations for Chandrasekaran, arXiv:2611.34924v1.
pub mod amplitudes;
pub mod clock;
pub mod focusing;
pub mod quantum;

fn finite(x: f64, name: &str) -> Result<f64, String> {
    x.is_finite()
        .then_some(x)
        .ok_or_else(|| format!("{name} is not representable"))
}

fn grid(epsilon: f64, panels: usize) -> Result<f64, String> {
    if !(0.0..1.0).contains(&epsilon) || panels < 2 || panels % 2 != 0 {
        return Err("require 0 <= epsilon < 1 and a positive even panel count".into());
    }
    Ok((1.0 - epsilon) / panels as f64)
}
pub mod ads;
pub mod characteristic;
pub mod diamond;
pub mod gluing;
pub mod jt;
pub mod plane_wave;
pub mod schwarzschild;
pub mod shear;
