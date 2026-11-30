//! Finite-dimensional form of the ordered quantum null clock, (4.22)–(4.27).
use crate::grid;
use nalgebra::{DMatrix, DVector, SymmetricEigen};
use num_complex::Complex64 as C;
use std::f64::consts::PI;
pub type Matrix = DMatrix<C>;

fn real(x: f64) -> C {
    C::new(x, 0.0)
}

fn hermitian(a: &Matrix, n: usize) -> Result<(), String> {
    if n == 0 || a.shape() != (n, n) || !a.iter().all(|z| z.is_finite()) {
        return Err("invalid operator shape or entries".into());
    }
    let norm = a.norm();
    if !norm.is_finite()
        || (a - a.adjoint()).norm() > 64.0 * f64::EPSILON * norm.max(1.0) * n as f64
    {
        return Err("operator is not numerically Hermitian".into());
    }
    Ok(())
}

fn diagonalize(a: &Matrix) -> Result<SymmetricEigen<C, nalgebra::Dyn>, String> {
    hermitian(a, a.nrows())?;
    SymmetricEigen::try_new((a + a.adjoint()) * real(0.5), 1e-14, 10000)
        .ok_or_else(|| "Hermitian diagonalization failed".into())
}

fn calculus(a: &Matrix, f: impl Fn(f64) -> f64) -> Result<Matrix, String> {
    let eig = diagonalize(a)?;
    let vals = eig.eigenvalues.map(|x| real(f(x)));
    if !vals.iter().all(|z| z.is_finite()) {
        return Err("matrix function outside numerical range".into());
    }
    Ok(&eig.eigenvectors * Matrix::from_diagonal(&vals) * eig.eigenvectors.adjoint())
}

fn inverse_root(a: &Matrix) -> Result<Matrix, String> {
    let scale = a.norm();
    calculus(a, |x| {
        if x > 64.0 * f64::EPSILON * scale * a.nrows() as f64 {
            1.0 / x.sqrt()
        } else {
            f64::NAN
        }
    })
}

/// Matrix-valued conformal coordinates at v. Equation (4.22) uses Z1
/// and both radial derivatives; an additive constant in Z2 drops out.
pub struct QuantumShape {
    pub z1: Matrix,
    pub dz1: Matrix,
    pub dz2: Matrix,
}

pub struct AngularCell {
    pub solid_angle: f64,
    pub log_density: Matrix,
}

pub struct ClockOperator {
    pub clock: Matrix,
    pub radii: Vec<Matrix>,
    pub area_operator: Matrix,
}

impl ClockOperator {
    pub fn spectrum(&self) -> Result<Vec<f64>, String> {
        let mut vals = diagonalize(&self.clock)?.eigenvalues.as_slice().to_vec();
        vals.sort_by(f64::total_cmp);
        Ok(vals)
    }

    /// Finite sharp spectral projection and the probability for a unit vector.
    pub fn reading(&self, cut: f64, psi: &DVector<C>) -> Result<(usize, f64), String> {
        if !cut.is_finite()
            || psi.len() != self.clock.nrows()
            || !psi.iter().all(|z| z.is_finite())
            || (psi.norm_squared() - 1.0).abs() > 1e-10
        {
            return Err("invalid clock cutoff or state".into());
        }
        let e = diagonalize(&self.clock)?;
        let coords = e.eigenvectors.adjoint() * psi;
        let mut rank = 0;
        let mut mass = 0.0;
        for (j, x) in e.eigenvalues.iter().enumerate() {
            if *x <= cut {
                rank += 1;
                mass += coords[j].norm_sqr();
            }
        }
        Ok((rank, mass))
    }
}

/// Projected oscillator position and momentum in units ℏ=1.
pub fn oscillator(dimension: usize) -> Result<(Matrix, Matrix), String> {
    if dimension < 2 {
        return Err("need a vacuum and at least one excited state".into());
    }
    let lower = Matrix::from_fn(dimension, dimension, |i, j| {
        if j == i + 1 {
            real((j as f64).sqrt())
        } else {
            real(0.0)
        }
    });
    let creation = lower.adjoint();
    Ok((
        (&lower + &creation) * real(0.5_f64.sqrt()),
        (lower - creation) * C::new(0.0, -0.5_f64.sqrt()),
    ))
}

/// Fixed-area quadrature of a positive matrix sum. Pass independently varied
/// angular operators and profiles. Refine the radial mesh and Hilbert cutoff
/// separately. No commutation of Z1, Z2', Ξ or the area densities is assumed.
pub fn clock_operator(
    area: f64,
    epsilon: f64,
    panels: usize,
    cells: &[AngularCell],
    profile: impl Fn(usize, f64) -> QuantumShape,
) -> Result<ClockOperator, String> {
    let h = grid(epsilon, panels)?;
    let n = cells.first().ok_or("empty sphere")?.log_density.nrows();
    if !(area > 0.0 && area.is_finite()) {
        return Err("invalid corner area".into());
    }
    let mut solid = 0.0;
    let mut shift = f64::NEG_INFINITY;
    for c in cells {
        if !(c.solid_angle > 0.0 && c.solid_angle.is_finite()) {
            return Err("invalid angular weight".into());
        }
        solid += c.solid_angle;
        hermitian(&c.log_density, n)?;
        shift = shift.max(diagonalize(&c.log_density)?.eigenvalues.max());
    }
    if (solid - 4.0 * PI).abs() > 1e-10 {
        return Err("angular cells must integrate to 4π".into());
    }
    let zero = Matrix::zeros(n, n);
    let mut density_sum = zero.clone();
    let mut densities = Vec::new();
    for c in cells {
        let exp = calculus(&c.log_density, |x| (x - shift).exp())?;
        density_sum += &exp * real(c.solid_angle);
        densities.push(exp);
    }
    let norm = inverse_root(&density_sum)?;
    let mut denominator = zero.clone();
    let mut numerator = zero.clone();
    let mut area_operator = zero.clone();
    let mut radii = Vec::new();
    for (i, (cell, density)) in cells.iter().zip(densities).enumerate() {
        let weight = &norm * density * &norm;
        // Each exponential is strictly positive before floating-point rounding.
        let radius = calculus(&weight, |x| (area * x).sqrt())?;
        let mut xi = zero.clone();
        let mut integrated = zero.clone();
        for k in 0..panels {
            let v = epsilon + h * (k as f64 + 0.5);
            let z = profile(i, v);
            for a in [&z.z1, &z.dz1, &z.dz2] {
                hermitian(a, n)?;
            }
            let exp = calculus(&z.z1, |x| (2.0 * x).exp())?;
            let delta =
                (z.dz1.adjoint() * &z.dz1 + z.dz2.adjoint() * exp * &z.dz2) * real(h * v / 4.0);
            integrated += calculus(&(&xi + &delta * real(0.5)), f64::exp)? * real(h);
            xi += delta;
        }
        let w = real(cell.solid_angle);
        area_operator += (&radius * &radius) * w;
        denominator += &radius * w;
        numerator += (&radius * integrated * &radius) * w;
        radii.push(radius);
    }
    let normalization = inverse_root(&denominator)?;
    let clock = &normalization * numerator * &normalization;
    hermitian(&clock, n)?;
    Ok(ClockOperator {
        clock,
        radii,
        area_operator,
    })
}
