//! Classical expanding-cone constraint and corner average, (3.20)–(3.28).
use crate::{finite, grid};
use nalgebra::Matrix2;
use std::f64::consts::TAU;

/// Conformal metric coordinates and their derivatives with respect to v = ρ/ρ_S.
#[derive(Clone, Copy, Debug)]
pub struct Shape {
    pub z1: f64,
    pub z2: f64,
    pub dz1: f64,
    pub dz2: f64,
}

impl Shape {
    /// Unit-determinant metric and its coordinate derivative (4.21a).
    pub fn matrices(self) -> (Matrix2<f64>, Matrix2<f64>) {
        let a = self.z1.exp();
        let b = self.z2;
        let off = a * (b * self.dz1 + self.dz2);
        (
            Matrix2::new(a, a * b, a * b, a * b * b + 1.0 / a),
            Matrix2::new(
                a * self.dz1,
                off,
                off,
                (a * b * b - 1.0 / a) * self.dz1 + 2.0 * a * b * self.dz2,
            ),
        )
    }

    fn speed2(self) -> Result<f64, String> {
        if ![self.z1, self.z2, self.dz1, self.dz2]
            .into_iter()
            .all(f64::is_finite)
        {
            return Err("nonfinite conformal profile".into());
        }
        finite(
            self.dz1.powi(2) + (self.z1.exp() * self.dz2).powi(2),
            "DeWitt speed squared",
        )
    }
}

#[derive(Clone, Debug)]
pub struct Cut {
    pub v: f64,
    pub radius: f64,
    pub affine_interval: f64,
    pub focusing_exponent: f64,
    pub affine_slope: f64,
    pub expansion: f64,
    pub shear_squared: f64,
    pub metric: Matrix2<f64>,
    pub null_extrinsic_curvature: Matrix2<f64>,
    pub shear: Matrix2<f64>,
}

#[derive(Debug)]
pub struct Generator {
    pub cuts: Vec<Cut>,
    pub clock: f64,
    /// D(y) in (D.51).
    pub conformal_variation: f64,
}

/// Integrate Ξ'=v |z'|²/4 and (p Δu)'=ρ_S exp(Ξ) on the expanding branch.
/// The grid gives cuts at positive radius; a vertex at epsilon=0 has no
/// finite optical expansion, so its singular initial cut is omitted.
pub fn generator(
    epsilon: f64,
    radius: f64,
    initial_slope: f64,
    panels: usize,
    shape: impl Fn(f64) -> Shape,
) -> Result<Generator, String> {
    let h = grid(epsilon, panels)?;
    if !(radius.is_finite() && radius > 0.0 && initial_slope.is_finite() && initial_slope > 0.0) {
        return Err("corner radius and initial affine slope must be finite and positive".into());
    }
    let mut cuts = Vec::new();
    cuts.try_reserve(panels.checked_add(1).ok_or("too many cuts")?)
        .map_err(|_| "too many cuts")?;
    let (mut xi, mut clock, mut variation) = (0.0_f64, 0.0_f64, 0.0_f64);
    let mut left = shape(epsilon);
    let mut sl = left.speed2()?;
    for i in 0..=panels {
        let v = if i == panels {
            1.0
        } else {
            epsilon + i as f64 * h
        };
        if v > 0.0 {
            let rho = radius * v;
            let slope = initial_slope * (-xi).exp();
            let dv_du = slope / radius;
            let (q, dq) = left.matrices();
            let metric = q * rho.powi(2);
            let shear = dq * (0.5 * rho.powi(2) * dv_du);
            let expansion = 2.0 * slope / rho;
            let curvature = metric * (0.5 * expansion) + shear;
            let shear_squared = 0.5 * sl * dv_du.powi(2);
            let interval = clock / initial_slope;
            if slope <= 0.0
                || ![interval, expansion, shear_squared]
                    .iter()
                    .chain(metric.iter())
                    .chain(shear.iter())
                    .chain(curvature.iter())
                    .all(|x| x.is_finite())
            {
                return Err("affine cut outside floating-point range".into());
            }
            cuts.push(Cut {
                v,
                radius: rho,
                affine_interval: interval,
                focusing_exponent: xi,
                affine_slope: slope,
                expansion,
                shear_squared,
                metric,
                null_extrinsic_curvature: curvature,
                shear,
            });
        }
        if i == panels {
            break;
        }
        let right_v = if i + 1 == panels {
            1.0
        } else {
            epsilon + (i + 1) as f64 * h
        };
        let mid_v = (v + right_v) * 0.5;
        let mid = shape(mid_v).speed2()?;
        let right = shape(right_v);
        let sr = right.speed2()?;
        let (k1, k2, k4) = (v * sl / 4.0, mid_v * mid / 4.0, right_v * sr / 4.0);
        // Coupled RK4: Ξ' is independent of Ξ, but the clock derivative is not.
        clock += radius * h / 6.0
            * (xi.exp()
                + 2.0 * (xi + 0.5 * h * k1).exp()
                + 2.0 * (xi + 0.5 * h * k2).exp()
                + (xi + h * k2).exp());
        xi += h / 6.0 * (k1 + 4.0 * k2 + k4);
        variation += h / 6.0 * ((2.0 * sl).sqrt() + 4.0 * (2.0 * mid).sqrt() + (2.0 * sr).sqrt());
        left = right;
        sl = sr;
    }
    finite(variation, "conformal variation")?;
    Ok(Generator {
        cuts,
        clock,
        conformal_variation: variation,
    })
}

/// Solid-angle integral (3.28). Each tuple is (solid angle, ρ_S, u_*).
pub fn corner(rays: &[(f64, f64, f64)]) -> Result<(f64, f64), String> {
    let (mut omega, mut area, mut moment, mut norm) = (0.0, 0.0, 0.0, 0.0);
    for &(w, r, u) in rays {
        if ![w, r, u].iter().all(|x| x.is_finite() && *x > 0.0) {
            return Err("invalid angular sample".into());
        }
        omega += w;
        area += w * r * r;
        norm += w * r;
        moment += w * r * u;
    }
    if (omega - 2.0 * TAU).abs() > 1e-10 {
        return Err("solid angles must integrate to 4π".into());
    }
    Ok((
        finite(area, "corner area")?,
        finite(moment / norm, "averaged clock")?,
    ))
}
