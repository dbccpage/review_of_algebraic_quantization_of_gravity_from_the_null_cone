use crate::{Replay, Q};
use nalgebra::DMatrix;
use num_bigint::BigInt;
use num_traits::{Signed, Zero};
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::str::FromStr;

#[derive(Deserialize)]
struct Input {
    gram: Vec<Vec<Value>>,
    product_count: usize,
}

#[derive(Debug, Serialize)]
pub(crate) struct Audit {
    independent_product_indices: Vec<usize>,
    residual_gram: Vec<Vec<String>>,
    rank_product: usize,
    rank_total: usize,
    additional_independent_directions: usize,
    complete_for_supplied_connected_preparations: bool,
    scope: &'static str,
}

impl Audit {
    pub(crate) fn pretty(&self) -> String {
        serde_json::to_string_pretty(self).expect("exact strings are JSON values")
    }
}

fn parse(x: &Value) -> Result<Q, String> {
    let text = match x {
        Value::Number(n) => n.to_string(),
        Value::String(s) => s.trim().to_owned(),
        _ => return Err(format!("expected an integer or rational string, got {x}")),
    };
    if let Ok(value) = Q::from_str(&text) {
        return Ok(value);
    }
    if x.is_string() {
        if let Some(value) = decimal_ratio(&text) {
            return Ok(value);
        }
    }
    Err(format!("invalid exact integer or rational string: {text}"))
}

// Interpret quoted decimals in base ten, avoiding a conversion through f64.
fn decimal_ratio(text: &str) -> Option<Q> {
    let (base, exponent) = match text.split_once(['e', 'E']) {
        Some((base, exp)) => (base, exp.parse::<i32>().ok()?),
        None => (text, 0),
    };
    let negative = base.starts_with('-');
    let unsigned = base.strip_prefix(['-', '+']).unwrap_or(base);
    let (whole, frac) = unsigned.split_once('.').unwrap_or((unsigned, ""));
    let digits = format!("{whole}{frac}");
    if digits.is_empty() || !digits.bytes().all(|b| b.is_ascii_digit()) {
        return None;
    }
    let shift = exponent.checked_sub(i32::try_from(frac.len()).ok()?)?;
    if shift.unsigned_abs() > 10000 {
        return None;
    }
    let scale = BigInt::from(10).pow(shift.unsigned_abs());
    let n = BigInt::parse_bytes(digits.as_bytes(), 10)?;
    let n = if negative { -n } else { n };
    Some(if shift < 0 {
        Q::new(n, scale)
    } else {
        Q::from_integer(n * scale)
    })
}

// Apply symmetric elimination directly to the Gram form. After processing
// the product basis, the remaining block is its orthogonal residual. A zero
// diagonal in a PSD form implies that its entire active row is zero.
fn eliminate(m: &mut DMatrix<Q>, start: usize, end: usize) -> Result<Vec<usize>, String> {
    let mut pivots = Vec::new();
    for i in start..end {
        let pivot = m[(i, i)].clone();
        if pivot.is_negative() {
            return Err("indefinite Gram matrix".into());
        }
        if pivot.is_zero() {
            if (i + 1..m.ncols()).any(|j| !m[(i, j)].is_zero()) {
                return Err("nonzero pairing at null diagonal".into());
            }
            continue;
        }
        pivots.push(i);
        for j in i + 1..m.nrows() {
            let scale = &m[(j, i)] / &pivot;
            for k in j..m.ncols() {
                let updated = &m[(j, k)] - &scale * &m[(i, k)];
                m[(k, j)] = updated.clone();
                m[(j, k)] = updated;
            }
        }
    }
    Ok(pivots)
}

pub(crate) fn audit_json(contents: &str) -> Result<Audit, String> {
    let input: Input = serde_json::from_str(contents).map_err(|e| e.to_string())?;
    let n = input.gram.len();
    let p = input.product_count;
    if p > n || input.gram.iter().any(|row| row.len() != n) {
        return Err("expected square Gram matrix and 0 <= product_count <= dimension".into());
    }
    let data: Result<Vec<_>, _> = input.gram.iter().flatten().map(parse).collect();
    let mut m = DMatrix::from_row_slice(n, n, &data?);
    if m != m.transpose() {
        return Err("asymmetric Gram matrix".into());
    }
    let independent = eliminate(&mut m, 0, p)?;
    let residual_gram = (p..n)
        .map(|i| (p..n).map(|j| m[(i, j)].to_string()).collect())
        .collect();
    let additional = eliminate(&mut m, p, n)?.len();
    Ok(Audit {
        rank_product: independent.len(),
        rank_total: independent.len() + additional,
        scope: "Only the supplied finite Gram data; no conclusion about omitted preparations",
        independent_product_indices: independent,
        residual_gram,
        additional_independent_directions: additional,
        complete_for_supplied_connected_preparations: additional == 0,
    })
}

pub(crate) fn run(r: &mut Replay) -> Result<(), String> {
    let original = include_str!("../fixtures/gram_example.json");
    let a = audit_json(original)?;
    let valid = a.rank_product == 2
        && a.rank_total == 3
        && a.independent_product_indices == [0, 1]
        && a.residual_gram == [["0", "0", "0"], ["0", "1", "2"], ["0", "2", "4"]];
    r.record(
        30,
        "Schur residual on the singular product fixture",
        valid,
        json!(a),
    );
    let partial = audit_json(r#"{"gram":[[1,0],[0,1]],"product_count":1}"#)?;
    let basis = [0, 1, 2, 3, 3];
    let gram: Vec<Vec<_>> = basis
        .iter()
        .map(|a| basis.iter().map(|b| i32::from(a == b)).collect())
        .collect();
    let full = audit_json(&json!({"gram":gram,"product_count":4}).to_string())?;
    r.record(
        31,
        "Enlarging the product sample",
        partial.residual_gram == [["1"]] && full.residual_gram == [["0"]],
        json!([partial.residual_gram, full.residual_gram]),
    );
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn refuses_bad_matrices_and_types() {
        for g in [
            json!([[1, 2], [2, 1]]),
            json!([[0, 1], [1, 2]]),
            json!([[1, 1], [0, 1]]),
            json!([[true]]),
            json!([[1.0]]),
            json!([["1/0"]]),
            json!([[1, 2]]),
        ] {
            assert!(
                audit_json(&json!({"gram":g,"product_count":1}).to_string()).is_err(),
                "{g}"
            );
        }
    }
    #[test]
    fn exact_input_preserves_large_integers_and_decimal_strings() {
        let contents =
            r#"{"gram":[[123456789012345678901234567890,0],[0,"1.25e-2"]],"product_count":0}"#;
        let data = audit_json(contents).unwrap();
        assert_eq!(
            data.residual_gram,
            [["123456789012345678901234567890", "0"], ["0", "1/80"]]
        );
    }
    #[test]
    fn zero_empty_and_all_product_sectors() {
        for (g, p, rank) in [
            (json!([]), 0, 0),
            (json!([[0]]), 0, 0),
            (json!([["2/3"]]), 0, 1),
            (json!([["2/3"]]), 1, 0),
        ] {
            let report = audit_json(&json!({"gram":g,"product_count":p}).to_string()).unwrap();
            assert_eq!(report.additional_independent_directions, rank);
        }
    }
    #[test]
    fn relabeling_product_vectors_preserves_residual() {
        let v: Value = serde_json::from_str(include_str!("../fixtures/gram_example.json")).unwrap();
        let g = &v["gram"];
        let order = [2, 0, 1, 3, 4, 5];
        let permuted: Vec<Vec<_>> = order
            .iter()
            .map(|&i| order.iter().map(|&j| &g[i][j]).collect())
            .collect();
        let a = audit_json(&v.to_string()).unwrap();
        let b = audit_json(&json!({"gram":permuted,"product_count":3}).to_string()).unwrap();
        assert_eq!(a.residual_gram, b.residual_gram);
    }
}
