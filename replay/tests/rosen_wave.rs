//! Second variation on a four-dimensional Rosen plane-wave ansatz (vacuum, Λ=0).
use nalgebra::Matrix4;

fn ricci(u: f64, amplitude: f64, correction: f64) -> Matrix4<f64> {
    // Coordinates u,v,x,y; ds²=-2du dv + a(u)² dx² + b(u)² dy².
    let e = amplitude;
    let h = correction * e * e;
    let profiles = [
        (1.0 + e * u * u, 2.0 * e * u, 2.0 * e),
        (
            1.0 - e * u * u + h * u.powi(4) / 3.0,
            -2.0 * e * u + 4.0 * h * u.powi(3) / 3.0,
            -2.0 * e + 4.0 * h * u * u,
        ),
    ];
    let mut g = Matrix4::zeros();
    g[(0, 1)] = -1.0;
    g[(1, 0)] = -1.0;
    let mut du = Matrix4::zeros();
    let mut du2 = Matrix4::zeros();
    for (index, (a, d, dd)) in profiles.into_iter().enumerate() {
        let i = index + 2;
        g[(i, i)] = a * a;
        du[(i, i)] = 2.0 * a * d;
        du2[(i, i)] = 2.0 * (a * dd + d * d);
    }
    let inverse = g.try_inverse().unwrap();
    let inverse_du = -inverse * du * inverse;
    let first_kind = |deriv: &Matrix4<f64>, i, j, l| {
        let partial = |direction, row: usize, col: usize| {
            if direction == 0 {
                deriv[(row, col)]
            } else {
                0.0
            }
        };
        (partial(i, j, l) + partial(j, i, l) - partial(l, i, j)) / 2.0
    };
    let mut gamma = [[[0.0; 4]; 4]; 4];
    let mut gamma_du = gamma;
    for k in 0..4 {
        for i in 0..4 {
            for j in 0..4 {
                for l in 0..4 {
                    let first = first_kind(&du, i, j, l);
                    gamma[k][i][j] += inverse[(k, l)] * first;
                    gamma_du[k][i][j] +=
                        inverse_du[(k, l)] * first + inverse[(k, l)] * first_kind(&du2, i, j, l);
                }
            }
        }
    }
    Matrix4::from_fn(|i, j| {
        let mut value = gamma_du[0][i][j];
        for k in 0..4 {
            if j == 0 {
                value -= gamma_du[k][i][k];
            }
            for l in 0..4 {
                value += gamma[k][i][j] * gamma[l][k][l] - gamma[l][i][k] * gamma[k][j][l];
            }
        }
        value
    })
}

#[test]
fn local_vacuum_wave_has_a_nonzero_quadratic_source() {
    // Independent reduction R_uu = -a''/a - b''/b. For f=u² and the
    // opposite first-order polarizations, the seed gives 2 f f'' = 4u².
    // Including b₂ = u⁴/3 cancels that source; doubling b₂ reverses it.
    for u in [0.25, 0.7, 1.2] {
        for correction in [0.0, 1.0, 2.0] {
            for e in [1.0 / 256.0, 1.0 / 1024.0] {
                let forward = ricci(u, e, correction);
                let backward = ricci(u, -e, correction);
                let target = 4.0 * u * u * (1.0 - correction);
                let quadratic = (forward + backward) / (2.0 * e * e);
                let mut expected = Matrix4::zeros();
                expected[(0, 0)] = target;
                // The even difference retains fourth-order terms in R.
                assert!((quadratic - expected).amax() < 64.0 * e * e);
                assert!(((forward - backward) / (2.0 * e)).amax() < 32.0 * e * e);
            }
        }
    }
}
