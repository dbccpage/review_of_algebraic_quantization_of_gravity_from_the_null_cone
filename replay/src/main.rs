mod analytic;
mod finite;
mod geometry;
mod gram;
mod source;

use num_rational::BigRational;
use serde::Serialize;
use serde_json::{json, Value};
use std::{env, fs, process::ExitCode};

type Q = BigRational;

fn q(n: i64, d: i64) -> Q {
    Q::new(n.into(), d.into())
}

#[derive(Serialize)]
struct Check {
    id: u32,
    calculation: &'static str,
    passed: bool,
    value: Value,
}

#[derive(Default)]
struct Replay(Vec<Check>);

impl Replay {
    fn record(&mut self, id: u32, calculation: &'static str, passed: bool, value: Value) {
        self.0.push(Check {
            id,
            calculation,
            passed,
            value,
        });
    }
}

fn run() -> Result<bool, String> {
    let args: Vec<_> = env::args().skip(1).collect();
    if let [command, path] = &args[..] {
        if command == "source" {
            let text = fs::read_to_string(path).map_err(|e| format!("{path}: {e}"))?;
            println!(
                "{}",
                serde_json::to_string_pretty(&source::inspect(&text)?).map_err(|e| e.to_string())?
            );
            return Ok(true);
        }
        if command == "gram" {
            let contents = fs::read_to_string(path).map_err(|e| format!("{path}: {e}"))?;
            println!("{}", gram::audit_json(&contents)?.pretty());
            return Ok(true);
        }
    }
    if !args.is_empty() {
        return Err("usage: null-cone-replay [gram INPUT.json | source PAPER.md]".into());
    }
    let mut report = Replay::default();
    geometry::run(&mut report);
    analytic::run(&mut report);
    finite::run(&mut report);
    gram::run(&mut report)?;
    report.0.sort_by_key(|r| r.id);
    let passed = report.0.iter().all(|r| r.passed);
    println!(
        "{}",
        serde_json::to_string_pretty(&json!({
            "schema":"null-cone-replay/v1", "passed":passed, "checks":report.0
        }))
        .map_err(|e| e.to_string())?
    );
    Ok(passed)
}

fn main() -> ExitCode {
    match run() {
        Ok(true) => ExitCode::SUCCESS,
        Ok(false) => ExitCode::FAILURE,
        Err(message) => {
            eprintln!("{message}");
            ExitCode::FAILURE
        }
    }
}
