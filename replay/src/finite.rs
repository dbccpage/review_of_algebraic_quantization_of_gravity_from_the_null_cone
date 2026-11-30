use crate::{q, Replay, Q};
use nalgebra::{DMatrix, DVector, Matrix2};
use num_bigint::BigInt;
use num_traits::{One, Signed, Zero};
use serde_json::json;

fn cutoff(kmax: i64, lmax: i64, budget: i64, transverse: bool) -> usize {
    let mut total = 0;
    for k in 1..=kmax {
        for l in 2..=lmax {
            let angular = l * (l + 1);
            if k <= budget && (!transverse || k * k + angular <= k * budget) {
                total += 2 * (2 * l + 1) as usize;
            }
        }
    }
    total
}

fn markov(r: &mut Replay) {
    let spectrum = DVector::from_vec(vec![q(0, 1), q(1, 1), q(1, 1), q(4, 1), q(4, 1)]);
    let lambda = q(4, 1);
    let mut v = DMatrix::from_element(3, 5, Q::zero());
    v[(0, 0)] = Q::one();
    v[(1, 1)] = q(4, 5);
    v[(1, 3)] = q(3, 5);
    v[(2, 2)] = q(4, 5);
    v[(2, 4)] = q(3, 5);
    let h = DMatrix::from_diagonal(&spectrum);
    let low = DMatrix::from_diagonal(&spectrum.map(|x| q(i64::from(x < lambda), 1)));
    let largest = (&v * h * v.transpose())
        .diagonal()
        .iter()
        .max()
        .expect("three orthonormal vectors")
        .clone();
    let trace = (&v * &low * v.transpose()).trace();
    let bound = q(v.nrows() as i64, 1) * (Q::one() - &largest / &lambda);
    let rank = low.trace();
    let ok = &v * v.transpose() == DMatrix::identity(3, 3)
        && largest < lambda
        && rank >= trace
        && trace >= bound;
    r.record(
        27,
        "Spectral Markov bound with a strict energy threshold",
        ok,
        json!([
            largest.to_string(),
            trace.to_string(),
            rank.to_string(),
            bound.to_string()
        ]),
    );
}

fn gluing(r: &mut Replay) {
    let mut masses = Vec::new();
    let mut ok = true;
    for (v, i_set, weights) in [
        (
            vec![q(1, 5), q(3, 10), q(1, 2)],
            vec![0, 1],
            vec![q(1, 1), q(2, 1), q(3, 1)],
        ),
        (
            vec![q(1, 7), q(2, 7), q(1, 7), q(3, 7)],
            vec![0, 2],
            vec![q(3, 2), q(5, 1)],
        ),
    ] {
        let p: Q = i_set.iter().map(|&i| &v[i]).sum();
        let c: Vec<_> = v
            .iter()
            .enumerate()
            .map(|(i, x)| x * (q(i64::from(i_set.contains(&i)), 1) - &p))
            .collect();
        let mass: Q = weights
            .iter()
            .flat_map(|w| c.iter().map(move |x| (w * x).abs()))
            .sum();
        ok &= c.iter().sum::<Q>().is_zero()
            && mass == q(2, 1) * &p * (Q::one() - &p) * weights.iter().sum::<Q>();
        masses.push(mass.to_string());
    }
    r.record(28, "Absolute mass of the disjoint cut", ok, json!(masses));
    let mut prefixes = Vec::new();
    let mut ok = true;
    for n in [1, 2, 4, 16, 64, 100] {
        let paired: Q = (0..n).flat_map(|_| [q(1, 4), q(-1, 4)]).sum();
        let extended = &paired + (0..n).map(|_| q(-1, 4)).sum::<Q>();
        ok &= paired.is_zero() && extended == q(-n, 4);
        prefixes.push(extended.to_string());
    }
    r.record(
        29,
        "Completing rows then appending unused negative entries",
        ok,
        json!(prefixes),
    );
    let mut sum = Q::zero();
    let mut cylinder = Vec::new();
    for n in 1..=96 {
        let multiplicity = BigInt::one() << n;
        let weight = q(1, 2).pow(n as i32);
        sum += weight * multiplicity;
        if [1, 8, 32, 96].contains(&n) {
            cylinder.push(sum.to_string())
        }
    }
    r.record(
        35,
        "Compact energy windows with divergent unrestricted cylinder trace",
        cylinder == ["1", "8", "32", "96"],
        json!(cylinder),
    );
}

pub(crate) fn run(r: &mut Replay) {
    let mut traces = Vec::new();
    let mut bounds = true;
    for cap in [0.5_f64, 2.0, 5.0] {
        for n in [1, 4, 16, 64] {
            let trace: f64 = (0..n)
                .map(|i| (-cap * (i as f64) / ((n - 1).max(1) as f64)).exp())
                .sum();
            let floor = n as f64 * (-cap).exp();
            for t in [trace, n as f64, (0..n).map(|_| (-cap).exp()).sum()] {
                bounds &= floor <= t + 1e-12 && t <= n as f64 + 1e-12;
            }
            traces.push(trace);
        }
    }
    r.record(
        12,
        "Bounded-area trace on finite compressions",
        bounds,
        json!(traces),
    );
    let mut diagonal = Vec::new();
    let mut ok = true;
    for n in [1, 2, 8, 32] {
        let probability: Q = (1..=n).map(|k| q(1, 2).pow(k)).sum();
        let mean: Q = (1..=n).map(|k| q(1, 2).pow(k) * q(2, 1).pow(k)).sum();
        ok &= probability == Q::one() - q(1, 2).pow(n) && mean == q(n.into(), 1);
        diagonal.push([probability.to_string(), mean.to_string()]);
    }
    r.record(
        23,
        "Clock example with divergent mean and unit limiting mass",
        ok,
        json!(diagonal),
    );
    let fraction = |n, l| q(n, n + l);
    let mut controls = Vec::new();
    let mut ok = true;
    for (n, l) in [(4, 4), (50, 50)] {
        let vals = [fraction(n, 1000 * n), fraction(n, n), fraction(1000 * l, l)];
        ok &= vals == [q(1, 1001), q(1, 2), q(1000, 1001)]
            && fraction(n, l) > fraction(n, l + 1)
            && fraction(n + 1, l) > fraction(n, l);
        controls.push(vals.map(|x| x.to_string()));
    }
    r.record(24, "Nonuniform regulator decay", ok, json!(controls));
    let radial = [4, 8, 16, 32].map(|l| cutoff(6, l, 6, false));
    let combined = [(6, 6), (6, 20), (20, 6), (20, 20)].map(|(k, l)| cutoff(k, l, 6, true));
    let wider = cutoff(15, 15, 10, true);
    r.record(
        25,
        "Independent angular and radial cutoffs",
        radial.windows(2).all(|p| p[1] > p[0])
            && combined.iter().all(|n| *n == combined[0])
            && combined[0] > 0
            && wider > combined[0],
        json!([radial, combined, wider]),
    );
    let p = Matrix2::new(q(1, 1), Q::zero(), Q::zero(), Q::zero());
    let t = Matrix2::repeat(q(1, 2));
    let pq = &p * &t;
    r.record(
        26,
        "Product of generic noncommuting projections",
        &p * &p == p && &t * &t == t && pq != &t * &p && pq.transpose() != pq && &pq * &pq != pq,
        json!([
            pq[(0, 0)].to_string(),
            pq[(0, 1)].to_string(),
            pq[(1, 0)].to_string(),
            pq[(1, 1)].to_string()
        ]),
    );
    markov(r);
    gluing(r);

    let l = Matrix2::new(1_i64, -1, 0, 0);
    let s = Matrix2::new(2, 0, 1, 1);
    let broken = Matrix2::new(1, 0, 0, 0);
    let k = nalgebra::Vector2::new(1, 1);
    let good = l * s * k;
    let bad = l * broken * k;
    r.record(
        32,
        "Kernel preservation without commutation",
        (l * k).is_zero() && good.is_zero() && l * s != s * l && !bad.is_zero(),
        json!([good[0], bad[0]]),
    );
    let energies = [q(1, 2), q(3, 2), q(5, 2)];
    let ground = energies.iter().min().unwrap();
    let mask = nalgebra::Vector3::from_fn(|i, _| i64::from(&energies[i] == ground));
    let a = nalgebra::Matrix3::new(1, 2, 0, 3, 1, 0, 0, 1, 2);
    let b = nalgebra::Matrix3::new(2, 0, 1, 1, 3, 0, 4, 0, 1);
    let sandwich = a * nalgebra::Matrix3::from_diagonal(&mask) * b.transpose();
    let target = a.column(0) * b.column(0).transpose();
    r.record(
        36,
        "Ground spectral projector and rank-one sandwich",
        sandwich == target,
        json!(sandwich.as_slice()),
    );

    // Isserlis pairings (12)(34), (13)(24), (14)(23) of X,X,Y,Y.
    let cov = [[q(4, 1), q(-2, 1)], [q(-2, 1), q(3, 1)]];
    let labels = [0, 0, 1, 1];
    let fourth: Q = [(1, 2, 3), (2, 1, 3), (3, 1, 2)]
        .iter()
        .map(|&(b, c, d)| &cov[labels[0]][labels[b]] * &cov[labels[c]][labels[d]])
        .sum();
    let connected = fourth - &cov[0][0] * &cov[1][1];
    r.record(
        37,
        "Connected Gaussian fourth moment",
        connected == q(2, 1) * cov[0][1].pow(2),
        json!(connected.to_string()),
    );
    let g = [q(2, 3), q(-1, 4), q(3, 10) / q(2, 1)];
    let coefficient = &g[2] + (0..3).map(|i| &g[i] * &g[2 - i]).sum::<Q>();
    let on_shell = (1..10).all(|k| (q(1, k + 1) * (q(k, 1).pow(2) - q(-k, 1).pow(2))).is_zero());
    r.record(
        38,
        "Second variation of g+g² and on-shell test modes",
        coefficient == (Q::one() + q(2, 1) * &g[0]) * &g[2] + g[1].pow(2) && on_shell,
        json!(coefficient.to_string()),
    );
    let ls = [2, 3, 5, 10, 20, 50];
    let counts = ls.map(|l| (2..=l).map(|m| 2 * m + 1).sum::<i64>());
    let multiplicity = ls
        .iter()
        .zip(counts)
        .all(|(l, n)| n == (l + 1) * (l + 1) - 4);
    r.record(
        39,
        "Angular multiplicity with a positive per-mode floor",
        multiplicity,
        json!(counts),
    );
    let visible = [1_i64, 2, -1, 0];
    let norm: i64 = visible.iter().map(|x| x * x).sum();
    let defects =
        [0, 1, 2].map(|hidden| visible.iter().chain([&hidden]).map(|x| x * x).sum::<i64>() - norm);
    r.record(
        40,
        "Parseval residual of an omitted direction",
        defects == [0, 1, 4],
        json!(defects),
    );
    // T on a proper support M with readings 1,3, extended by zero as a
    // projection-valued measure on the complement (no spurious zero mode).
    let masses = [q(1, 9), q(4, 9), q(4, 9)];
    let readings = [Some(1), Some(3), None];
    let observed = [0, 1, 2, 3, 50].map(|cut| {
        readings
            .iter()
            .zip(&masses)
            .filter(|(reading, _)| reading.is_some_and(|energy| energy <= cut))
            .map(|(_, mass)| mass)
            .sum::<Q>()
    });
    r.record(
        41,
        "Finite-reading projections on a proper clock support",
        masses.iter().sum::<Q>().is_one()
            && observed == [q(0, 1), q(1, 9), q(1, 9), q(5, 9), q(5, 9)],
        json!(observed.map(|x| x.to_string())),
    );
}
