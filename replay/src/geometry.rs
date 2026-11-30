use crate::{q, Replay, Q};
use nalgebra::Matrix2;
use num_traits::{One, Zero};
use serde_json::json;

fn jt_clock(length: f64, width: f64, epsilon: f64) -> f64 {
    let t = width / (2.0 * length);
    length * (t.sinh() - (epsilon * t).sinh()) / (epsilon * t).cosh()
}

// With a=exp(z1), b=z2, the directional derivative is
// (a dz1 ∂a + dz2 ∂b) q. The two columns below are its basis directions.
fn metric(a: &Q, b: &Q) -> (Matrix2<Q>, [Matrix2<Q>; 2]) {
    let ab = a * b;
    let lower = &ab * b;
    let reciprocal = a.recip();
    let g = Matrix2::new(a.clone(), ab.clone(), ab.clone(), &reciprocal + &lower);
    let d1 = Matrix2::new(a.clone(), ab.clone(), ab.clone(), lower - reciprocal);
    let d2 = Matrix2::new(Q::zero(), a.clone(), a.clone(), q(2, 1) * ab);
    (g, [d1, d2])
}

fn metric_identities() -> (bool, bool) {
    // After clearing a^4, both residuals have degree <=8 separately in a,b.
    // Nine distinct points on each axis determine those polynomials.
    let mut determinant = true;
    let mut pairing = true;
    for i in 1..=9 {
        let a = q(i, 2);
        for j in -4..=4 {
            let (g, tangents) = metric(&a, &q(j, 3));
            let det = &g[(0, 0)] * &g[(1, 1)] - &g[(0, 1)] * &g[(1, 0)];
            determinant &= det.is_one();
            let adj = Matrix2::new(
                g[(1, 1)].clone(),
                -&g[(0, 1)],
                -&g[(1, 0)],
                g[(0, 0)].clone(),
            );
            for (i, u) in tangents.iter().enumerate() {
                for (j, v) in tangents.iter().enumerate() {
                    let want = match (i, j) {
                        (0, 0) => Q::one(),
                        (1, 1) => &a * &a,
                        _ => Q::zero(),
                    };
                    pairing &= (&adj * u * &adj * v).trace() == q(2, 1) * want;
                }
            }
        }
    }
    (determinant, pairing)
}

// After substituting h=p exp(-Xi) the ODE residual is rational. Its
// numerator after clearing r_S² v has separate degrees at most 2 in
// h,r_S,v,Xi_v. Three distinct positive values per variable suffice.
fn raychaudhuri(h: &Q, rs: &Q, v: &Q, xi_v: &Q) -> Q {
    let dv = h / rs;
    -h * xi_v * &dv + rs * v * (xi_v / v) * &dv * &dv
}

fn raychaudhuri_identity() -> bool {
    let nodes = [q(1, 3), q(2, 3), q(1, 1)];
    nodes.iter().all(|h| {
        nodes.iter().all(|rs| {
            nodes
                .iter()
                .all(|v| nodes.iter().all(|s| raychaudhuri(h, rs, v, s).is_zero()))
        })
    })
}

fn boost_identities() -> (bool, bool) {
    // t=exp(eta), s=d. Clearing (1+t)^2 and the common s^2 leaves
    // degree at most two in each variable. Avoid the poles.
    let nodes = [q(1, 3), q(1, 1), q(5, 2)];
    let mut ratio_ok = true;
    let mut deficit_ok = true;
    for t in &nodes {
        for d in &nodes {
            let kernel = |x: &Q, y: &Q| -Q::one() / (x - y).pow(2);
            let ratio = t * kernel(&-d, &(t * d)) / kernel(&-d, d);
            ratio_ok &= ratio == q(4, 1) * t / (Q::one() + t).pow(2);
            deficit_ok &= Q::one() - ratio == ((t - Q::one()) / (t + Q::one())).pow(2);
        }
    }
    (ratio_ok, deficit_ok)
}

pub(crate) fn run(r: &mut Replay) {
    let (l, w) = (1.7_f64, 2.3_f64);
    let upper = jt_clock(l, w, 1.0);
    let lower = jt_clock(l, w, 0.0);
    r.record(
        1,
        "JT clock at the coincident caps",
        upper == 0.0,
        json!(upper),
    );
    r.record(
        2,
        "JT clock at the uncut endpoint",
        (lower - l * (w / (2.0 * l)).sinh()).abs() < 1e-14,
        json!(lower),
    );
    let dilaton = 2.3 * 0_f64.sin() / 0.3_f64.cos();
    r.record(
        3,
        "Homogeneous dilaton at the corner",
        dilaton == 0.0,
        json!(dilaton),
    );

    // h = p_e exp(-Xi), v'=h/r_S. Chain rule gives h'=-h Xi_v v'.
    let h = q(13, 7);
    let rs = q(7, 3);
    let v = q(4, 9);
    let xi_v = q(5, 8);
    let residual = raychaudhuri(&h, &rs, &v, &xi_v);
    r.record(
        5,
        "Raychaudhuri chain-rule residual",
        raychaudhuri_identity() && residual.is_zero(),
        json!(residual.to_string()),
    );
    let (det, dewitt) = metric_identities();
    r.record(
        6,
        "Unimodular determinant polynomial identity",
        det,
        json!(det),
    );
    r.record(
        7,
        "DeWitt bilinear metric polynomial identity",
        dewitt,
        json!(dewitt),
    );

    let (boost_exact, deficit_exact) = boost_identities();
    let boost = 1.2_f64.exp();
    let d = 1.7_f64;
    let correlator = |a: f64, b: f64| -1.0 / (a - b).powi(2);
    let ratio = boost * correlator(-d, boost * d) / correlator(-d, d);
    r.record(
        13,
        "Relative boost of the shear correlator",
        boost_exact && (ratio - 4.0 * boost / (1.0 + boost).powi(2)).abs() < 1e-14,
        json!(ratio),
    );
    let reduction = 1.0 - ratio;
    r.record(
        14,
        "Boost reduction",
        deficit_exact && (reduction - 0.6_f64.tanh().powi(2)).abs() < 1e-14,
        json!(reduction),
    );

    let inv_r = q(1, 3);
    let gauss = q(4, 1) * &inv_r * (-&inv_r / q(2, 1))
        - (q(2, 1) * &inv_r * &inv_r + q(2, 1) * q(2, 1) * &inv_r * (-&inv_r));
    r.record(
        15,
        "Gauss equation on the flat sphere",
        gauss.is_zero(),
        json!(gauss.to_string()),
    );
    let heat = null_cone_replay::schwarzschild::heat_coefficient();
    let corner = q(*heat.corner_log_area.numer(), *heat.corner_log_area.denom());
    let alpha = &corner + q(1, 2);
    let slope = q(2, 1) * &alpha;
    let parameter = &slope / (Q::one() + &slope);
    let x2 = &alpha / (&alpha + Q::one());
    let mass = &parameter / (q(2, 1) * (Q::one() - &parameter)) - q(1, 2);
    r.record(
        16,
        "Euler contribution to the logarithmic coefficient",
        corner == q(106, 45),
        json!(corner.to_string()),
    );
    r.record(
        17,
        "Area-measure shift and q",
        alpha == q(257, 90) && parameter == q(257, 302),
        json!([alpha.to_string(), parameter.to_string()]),
    );
    r.record(
        18,
        "Fixed-mass conversion and limiting ratio",
        mass == corner && q(2, 1) * &x2 / (Q::one() + &x2) == parameter,
        json!([x2.to_string(), mass.to_string()]),
    );
    let weight = &v / q(8, 1) - (Q::one() - &v) * &v / q(8, 1);
    r.record(
        22,
        "Radial focusing weight",
        weight == &v * &v / q(8, 1),
        json!(weight.to_string()),
    );
    let scale = q(11, 4);
    let scaled = (&h / &scale) * (&rs * &scale);
    r.record(
        33,
        "Affine rescaling of the classical clock",
        scaled == &h * &rs,
        json!(scaled.to_string()),
    );
    let root_moment = &alpha / (&alpha + q(1, 2));
    r.record(
        34,
        "Power-law first and square-root moments",
        x2 == q(257, 347) && root_moment == parameter,
        json!([x2.to_string(), root_moment.to_string()]),
    );
}
