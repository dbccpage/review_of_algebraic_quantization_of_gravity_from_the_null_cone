//! Given the finite clock spectra in several fixed-area sectors, build
//! the projected area ensemble and compare cyclic to disjoint gluing.
#[derive(Debug)]
pub struct Ensemble {
    pub dimension: usize,
    pub ranks: Vec<usize>,
    pub log_partition: f64,
    pub mean_area_units: f64,
    pub entropy: f64,
    pub log_cyclic_ratio: f64,
}

pub fn project(sectors: &[(f64, Vec<f64>)], cut: f64, replicas: usize) -> Result<Ensemble, String> {
    if !cut.is_finite() || replicas < 2 {
        return Err("invalid reading cutoff or replica number".into());
    }
    let mut min = f64::INFINITY;
    let mut ranks = Vec::new();
    let mut dimension = 0usize;
    for (s, spectrum) in sectors {
        if !s.is_finite() || *s < 0.0 || spectrum.iter().any(|x| !x.is_finite() || *x < 0.0) {
            return Err("invalid area or clock spectrum".into());
        }
        let rank = spectrum.iter().filter(|v| **v <= cut).count();
        if rank > 0 {
            min = min.min(*s);
        }
        dimension = dimension.checked_add(rank).ok_or("rank overflow")?;
        ranks.push(rank);
    }
    if dimension == 0 {
        return Err("no finite states pass the clock cut".into());
    }
    let mut z = 0.0;
    let mut zn = 0.0;
    let mut moment = 0.0;
    for ((s, _), &r) in sectors.iter().zip(&ranks).filter(|(_, r)| **r > 0) {
        let d = s - min;
        let w = (-d).exp();
        z += r as f64 * w;
        zn += r as f64 * (-(replicas as f64) * d).exp();
        moment += r as f64 * w * d;
    }
    let mean_delta = moment / z;
    Ok(Ensemble {
        dimension,
        ranks,
        log_partition: z.ln() - min,
        mean_area_units: min + mean_delta,
        entropy: mean_delta + z.ln(),
        log_cyclic_ratio: zn.ln() - replicas as f64 * z.ln(),
    })
}
