use serde_json::Value;
use std::process::Command;

#[test]
fn default_command_covers_the_reference_and_followup_rows() {
    let out = Command::new(env!("CARGO_BIN_EXE_null-cone-replay"))
        .output()
        .unwrap();
    assert!(
        out.status.success(),
        "{}",
        String::from_utf8_lossy(&out.stderr)
    );
    let report: Value = serde_json::from_slice(&out.stdout).unwrap();
    let rows = report["checks"].as_array().unwrap();
    assert_eq!(rows.len(), 41);
    for (i, row) in rows.iter().enumerate() {
        assert_eq!(row["id"], i + 1);
        assert_eq!(row["passed"], true, "{}", row["calculation"]);
    }
}

#[test]
fn source_command_rejects_an_unrelated_edition() {
    let out = Command::new(env!("CARGO_BIN_EXE_null-cone-replay"))
        .args(["source", "fixtures/gram_example.json"])
        .output()
        .unwrap();
    assert!(!out.status.success());
    assert!(String::from_utf8_lossy(&out.stderr).contains("differs from the pinned"));
}
