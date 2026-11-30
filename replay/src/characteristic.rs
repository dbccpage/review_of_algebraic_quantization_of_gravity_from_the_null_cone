//! Axisymmetric characteristic hierarchy (3.25), (3.56)–(3.57e).
//! In x=cosθ coordinates q=r² diag(1/b,b), b=(1−x²)exp(−2γ).
//! γ=(1−x²)F is prescribed; integrate at fixed angle and affine parameter.
use std::f64::consts::TAU;

#[derive(Clone, Copy, Debug)]
pub struct OpticalData {
    pub radius: f64,
    pub slope: f64,
    pub normal_connection_x: f64,
    pub ingoing_expansion: f64,
    pub ingoing_shear_mixed_xx: f64,
}
impl OpticalData {
    fn values(self) -> [f64; 5] {
        [
            self.radius,
            self.slope,
            self.normal_connection_x,
            self.ingoing_expansion,
            self.ingoing_shear_mixed_xx,
        ]
    }
    fn from_values(v: [f64; 5]) -> Self {
        Self {
            radius: v[0],
            slope: v[1],
            normal_connection_x: v[2],
            ingoing_expansion: v[3],
            ingoing_shear_mixed_xx: v[4],
        }
    }
}

#[derive(Clone, Copy, Debug)]
pub struct Surface {
    pub u: f64,
    pub area: f64,
    pub integrated_scalar_curvature: f64,
    pub integrated_ingoing_expansion: f64,
    pub connection_norm_integral: f64,
}
pub struct Cone {
    pub angles_cos: Vec<f64>,
    pub final_data: Vec<OpticalData>,
    pub surfaces: Vec<Surface>,
}

fn derivative(y: &[f64], dx: f64) -> Vec<f64> {
    let n = y.len() - 1;
    (0..=n)
        .map(|i| {
            if i == 0 {
                (y[1] - y[0]) / dx
            } else if i == n {
                (y[n] - y[n - 1]) / dx
            } else {
                (y[i + 1] - y[i - 1]) / (2.0 * dx)
            }
        })
        .collect()
}

fn add(y: &[OpticalData], d: &[[f64; 5]], h: f64) -> Vec<OpticalData> {
    y.iter()
        .zip(d)
        .map(|(v, k)| {
            let a = v.values();
            OpticalData::from_values(std::array::from_fn(|j| a[j] + h * k[j]))
        })
        .collect()
}

/// Initial data on an inner cut and F, ∂uF on the outgoing surface. The
/// angular difference and trapezoidal rule satisfy summation by parts, so
/// the divergence term of the closed cut cancels at the two regular axes.
pub fn integrate(
    end: f64,
    steps: usize,
    angular_intervals: usize,
    lambda: f64,
    initial: impl Fn(f64) -> OpticalData,
    profile: impl Fn(f64, f64) -> (f64, f64),
) -> Result<Cone, String> {
    if !(end > 0.0 && end.is_finite() && lambda.is_finite()) || steps == 0 || angular_intervals < 4
    {
        return Err("invalid characteristic grid or cosmological constant".into());
    }
    let dx = 2.0 / angular_intervals as f64;
    let h = end / steps as f64;
    let x: Vec<_> = (0..=angular_intervals)
        .map(|i| {
            if i == angular_intervals {
                1.0
            } else {
                -1.0 + i as f64 * dx
            }
        })
        .collect();
    let mut data: Vec<_> = x.iter().copied().map(initial).collect();
    let rhs = |u: f64, y: &[OpticalData]| -> Result<(Vec<[f64; 5]>, Surface), String> {
        if y.iter()
            .any(|v| v.radius <= 0.0 || !v.values().iter().all(|a| a.is_finite()))
        {
            return Err("unresolved or singular angular cut".into());
        }
        let mut b = Vec::new();
        let mut gamma = Vec::new();
        let mut gamma_u = Vec::new();
        let mut fu = Vec::new();
        for &angle in &x {
            let (f, d) = profile(u, angle);
            let polar = (1.0 - angle) * (1.0 + angle);
            gamma.push(polar * f);
            gamma_u.push(polar * d);
            fu.push(d);
            b.push(polar * (-2.0 * polar * f).exp());
        }
        let r: Vec<_> = y.iter().map(|v| v.radius).collect();
        let omega: Vec<_> = y.iter().map(|v| v.normal_connection_x).collect();
        let outgoing: Vec<_> = y.iter().map(|v| 2.0 * v.slope / v.radius).collect();
        let rx = derivative(&r, dx);
        let gx = derivative(&gamma, dx);
        let gux = derivative(&gamma_u, dx);
        let ox = derivative(&omega, dx);
        let tx = derivative(&outgoing, dx);
        // R[q] = −r⁻² ∂x[(∂x qφφ)/r²]. Evaluate the flux before differentiating.
        let flux: Vec<_> = (0..x.len())
            .map(|i| -2.0 * x[i] * (-2.0 * gamma[i]).exp() + 2.0 * b[i] * (rx[i] / r[i] - gx[i]))
            .collect();
        let minus_r2_scalar = derivative(&flux, dx);
        let div = derivative(
            &(0..x.len()).map(|i| b[i] * omega[i]).collect::<Vec<_>>(),
            dx,
        );
        let mut d = Vec::new();
        let mut surface = Surface {
            u,
            area: 0.0,
            integrated_scalar_curvature: 0.0,
            integrated_ingoing_expansion: 0.0,
            connection_norm_integral: 0.0,
        };
        for i in 0..x.len() {
            let p = y[i];
            let r2 = p.radius.powi(2);
            let polar = (1.0 - x[i]) * (1.0 + x[i]);
            let theta = outgoing[i];
            let gu = gamma_u[i];
            let w = omega[i];
            let shear = p.ingoing_shear_mixed_xx;
            let w2 = b[i] * w * w;
            let divergence_shear =
                gux[i] + 2.0 * rx[i] / r[i] * gu + (-2.0 * x[i] - 2.0 * polar * gx[i]) * fu[i];
            let du_w = 0.5 * tx[i] - divergence_shear - theta * w;
            let du_theta_n = (0.5 * minus_r2_scalar[i] + div[i] + w2) / r2 + lambda
                - theta * p.ingoing_expansion;
            let du_shear_n = -0.5 * (theta * shear + p.ingoing_expansion * gu)
                + 0.5 * b[i] / r2 * (ox[i] - 2.0 * rx[i] / r[i] * w + w * w);
            d.push([p.slope, -p.radius * gu * gu, du_w, du_theta_n, du_shear_n]);
            let weight = TAU
                * dx
                * if i == 0 || i == angular_intervals {
                    0.5
                } else {
                    1.0
                };
            surface.area += weight * r2;
            surface.integrated_scalar_curvature -= weight * minus_r2_scalar[i];
            surface.integrated_ingoing_expansion += weight * r2 * p.ingoing_expansion;
            surface.connection_norm_integral += weight * w2;
        }
        if !d.iter().flatten().all(|v| v.is_finite())
            || ![
                surface.area,
                surface.integrated_scalar_curvature,
                surface.integrated_ingoing_expansion,
                surface.connection_norm_integral,
            ]
            .iter()
            .all(|v| v.is_finite())
        {
            return Err("nonfinite characteristic derivative or surface integral".into());
        }
        Ok((d, surface))
    };
    let mut surfaces = Vec::new();
    for k in 0..=steps {
        let u = k as f64 * h;
        let (a, surface) = rhs(u, &data)?;
        surfaces.push(surface);
        if k < steps {
            let (b, _) = rhs(u + h / 2.0, &add(&data, &a, h / 2.0))?;
            let (c, _) = rhs(u + h / 2.0, &add(&data, &b, h / 2.0))?;
            let (d, _) = rhs(u + h, &add(&data, &c, h))?;
            for i in 0..data.len() {
                let p = data[i].values();
                data[i] = OpticalData::from_values(std::array::from_fn(|j| {
                    p[j] + h / 6.0 * (a[i][j] + 2.0 * b[i][j] + 2.0 * c[i][j] + d[i][j])
                }));
            }
        }
    }
    Ok(Cone {
        angles_cos: x,
        final_data: data,
        surfaces,
    })
}
