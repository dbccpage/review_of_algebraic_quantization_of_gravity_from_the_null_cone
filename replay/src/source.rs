use serde_json::json;
use sha2::{Digest, Sha256};

// The optional source audit binds the transcribed edition used by the Python
// audit. These entries check attribution separately from mathematical results.
pub(crate) fn inspect(text: &str) -> Result<serde_json::Value, String> {
    let digest = format!("{:x}", Sha256::digest(text.as_bytes()));
    if digest != "510e2e906d4eac3796661fa5e56a4a17c2fd58255c25507330b2accf71fa5737" {
        return Err(format!(
            "source differs from the pinned v1 transcription: {digest}"
        ));
    }
    let flat = text.split_whitespace().collect::<Vec<_>>().join(" ");
    let passages = [
        (
            "Chosen-state GNS construction",
            "We obtain the GNS Hilbert space",
            "(4.17)",
        ),
        (
            "Limiting clock support",
            "projections onto finite readings extend by zero",
            "(C.13)",
        ),
        (
            "Finite-mode Wigner calculation",
            "For the finite set L of reduced canonical pairs",
            "(C.15a)",
        ),
        (
            "Noncommuting estimate",
            "heuristic for the noncommuting operators in (4.26)",
            "(5.19)",
        ),
        (
            "Closed cut",
            "After completing any finite set of pairs",
            "(5.44)",
        ),
        (
            "Double boundary insertion",
            "gluing one filling to each of the two boundaries",
            "(5.71)",
        ),
        (
            "Coincidence subtraction",
            "subtract the local vacuum singularity before taking coincidence",
            "(6.14)",
        ),
        (
            "Classical radiative localization",
            "Since the corner data is fixed",
            "(D.55)",
        ),
        (
            "Unrestricted Euclidean cylinder",
            "when the Euclidean cylinder has finite trace",
            "(E.9)",
        ),
    ];
    let mut rows = Vec::new();
    for (topic, phrase, equation) in passages {
        if !flat.contains(phrase) || !flat.contains(equation) {
            return Err(format!("missing source anchor for {topic}"));
        }
        rows.push(json!({"topic":topic,"phrase":phrase,"equation":equation}));
    }
    Ok(
        json!({"scope":"Presence of cited phrases and equation labels in the pinned transcription.",
        "sha256":digest,"passages":rows}),
    )
}
