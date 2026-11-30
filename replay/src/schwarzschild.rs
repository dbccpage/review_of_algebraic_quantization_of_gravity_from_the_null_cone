//! Local one-loop heat coefficient on Euclidean Schwarzschild, (5.66)–(5.69).
//! Ricci-flat de Donder operators on symmetric tensors and vector ghosts.
//! The universal Laplace-type a4 coefficient and replica corner response
//! are inputs. Fiber traces are evaluated here in exact arithmetic.
use crate::finite;
use num_rational::Ratio;
use std::f64::consts::PI;

type Tensor = [[i64; 4]; 4];
type Curvature = [[Tensor; 4]; 4];
pub type Rational = Ratio<i64>;

#[derive(Debug)]
pub struct HeatCoefficient {
    pub tensor_over_kretschmann: Rational,
    pub ghost_over_kretschmann: Rational,
    pub graviton_minus_two_ghosts: Rational,
    pub corner_log_area: Rational,
    pub area_ensemble: Rational,
    pub saddle_q: Rational,
    pub fixed_mass: Rational,
}

fn riemann() -> Curvature {
    // For f=1−r_h/r the orthonormal sectional curvatures are −f''/2,
    // −f'/(2r) (four mixed planes), and (1−f)/r². Strip r_h/(2r³).
    let mut r = [[[[0; 4]; 4]; 4]; 4];
    for i in 0..4 {
        for j in i + 1..4 {
            let k = if (i, j) == (0, 1) || (i, j) == (2, 3) {
                2
            } else {
                -1
            };
            r[i][j][i][j] = k;
            r[j][i][j][i] = k;
            r[i][j][j][i] = -k;
            r[j][i][i][j] = -k;
        }
    }
    r
}

fn trace_square(m: &[Vec<i64>]) -> i64 {
    (0..m.len())
        .map(|i| (0..m.len()).map(|j| m[i][j] * m[j][i]).sum::<i64>())
        .sum()
}

/// Trace in the ten-dimensional symmetric-tensor representation using
/// independent components h_ij (including the trace); no orthonormalization
/// is needed to take the trace of the composite map.
fn symmetric_map(map: impl Fn(Tensor) -> Tensor) -> Vec<Vec<i64>> {
    let index: Vec<_> = (0..4).flat_map(|i| (i..4).map(move |j| (i, j))).collect();
    let mut out = vec![vec![0; 10]; 10];
    for (col, &(i, j)) in index.iter().enumerate() {
        let mut h = [[0; 4]; 4];
        h[i][j] = 1;
        h[j][i] = 1;
        let image = map(h);
        for (row, &(a, b)) in index.iter().enumerate() {
            out[row][col] = image[a][b];
        }
    }
    out
}

pub fn heat_coefficient() -> HeatCoefficient {
    let r = riemann();
    let k: i64 = r.iter().flatten().flatten().flatten().map(|x| x * x).sum();
    let potential = symmetric_map(|h| {
        std::array::from_fn(|a| {
            std::array::from_fn(|b| {
                let mut e = 0;
                for c in 0..4 {
                    for d in 0..4 {
                        e += 2 * r[a][c][b][d] * h[c][d];
                    }
                }
                e
            })
        })
    });
    let mut omega1 = 0;
    let mut omega2 = 0;
    for mu in 0..4 {
        for nu in 0..4 {
            let om = |a: usize, b: usize| r[a][b][mu][nu];
            for a in 0..4 {
                for b in 0..4 {
                    omega1 += om(a, b) * om(b, a);
                }
            }
            omega2 += trace_square(&symmetric_map(|h| {
                std::array::from_fn(|a| {
                    std::array::from_fn(|b| {
                        (0..4)
                            .map(|c| om(a, c) * h[c][b] + om(b, c) * h[a][c])
                            .sum()
                    })
                })
            }));
        }
    }
    // On a Ricci-flat background 360 a4 = tr(2K I+30 Ω_ab Ω^ab+180 E²).
    let tensor = Rational::new(
        20 * k + 30 * omega2 + 180 * trace_square(&potential),
        360 * k,
    );
    let ghost = Rational::new(8 * k + 30 * omega1, 360 * k);
    let anomaly = tensor - ghost * 2;
    // The round-sphere replica factor 8π ∫R[q]dA/(4π)² = 4.
    // log sqrt(s) supplies 1/2, and ds/sqrt(s) next shifts the power by 1/2.
    let corner = anomaly * 2;
    let area = corner + Rational::new(1, 2);
    let q = area * 2 / (area * 2 + Rational::from_integer(1));
    HeatCoefficient {
        tensor_over_kretschmann: tensor,
        ghost_over_kretschmann: ghost,
        graviton_minus_two_ghosts: anomaly,
        corner_log_area: corner,
        area_ensemble: area,
        saddle_q: q,
        fixed_mass: q / ((Rational::from_integer(1) - q) * 2) - Rational::new(1, 2),
    }
}

/// Contract R_abcd R^abcd in the Euclidean tetrad with the scale restored.
pub fn kretschmann(horizon_radius: f64, r: f64) -> Result<f64, String> {
    if !(horizon_radius.is_finite() && r.is_finite() && horizon_radius > 0.0 && r >= horizon_radius)
    {
        return Err("require an exterior radius r >= r_h > 0".into());
    }
    let scale = 0.5 * (horizon_radius / r) / r / r;
    finite(
        riemann()
            .iter()
            .flatten()
            .flatten()
            .flatten()
            .map(|&x| (x as f64 * scale).powi(2))
            .sum(),
        "Kretschmann scalar",
    )
}

/// Exact radial volume integral out to a finite wall (or infinity), with the
/// regular period 4πr_h. This is a smooth bulk check on the normalization.
pub fn bulk_curvature_integral(horizon_radius: f64, outer: f64) -> Result<f64, String> {
    if !(horizon_radius > 0.0 && horizon_radius.is_finite() && outer >= horizon_radius) {
        return Err("invalid Schwarzschild exterior".into());
    }
    let k_unit = kretschmann(1.0, 1.0)?;
    let ratio = if outer.is_infinite() {
        1.0
    } else if (outer - horizon_radius) < horizon_radius {
        -(-3.0 * ((outer - horizon_radius) / horizon_radius).ln_1p()).exp_m1()
    } else {
        -(-3.0 * (outer.ln() - horizon_radius.ln())).exp_m1()
    };
    Ok(16.0 * PI * PI * k_unit / 3.0 * ratio)
}
