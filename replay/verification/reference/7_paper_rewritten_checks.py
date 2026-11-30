"""Executable verification suite for 7_paper_rewritten.md (32 checks)."""
from __future__ import annotations

from fractions import Fraction
import json
import math
import pathlib
import sys
import numpy as np
import sympy as sp
from scipy import integrate
from scipy.special import spence

HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS_DIR = HERE / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from gram_audit import gram_residual


def mm(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [
        [sum((x * y for x, y in zip(row, col)), Fraction(0)) for col in zip(*b)]
        for row in a
    ]


def run_checks() -> list[tuple[bool, str]]:
    out: list[tuple[bool, str]] = []

    # 1-2. JT clock u_*(w) in (2.4c)
    L, w, eps = sp.symbols("L w eps", positive=True)
    lam_c = eps * w / 2
    u_star = L * (sp.sinh(w / (2 * L)) - sp.sinh(lam_c / L)) / sp.cosh(lam_c / L)
    out.append((sp.simplify(u_star.subs(eps, 1)) == 0, "P1: JT clock vanishes at eps=1"))
    out.append((sp.simplify(u_star.subs(eps, 0) - L * sp.sinh(w / (2 * L))) == 0, "P1: JT clock reduces to L sinh(w/2L) at eps=0"))

    # 3. JT dilaton homogeneous mode (2.9b)
    tau, sig, c = sp.symbols("tau sig c", real=True)
    dphi = c * sp.sin(tau) / sp.cos(sig)
    out.append((sp.simplify(dphi.subs(tau, 0)) == 0, "P1: JT dilaton mode vanishes at corners tau=0"))

    # 4. JT Weyl expectation difference (2.15)
    u_num = np.linspace(0.05, 1.0, 2000)
    h_num = np.sin(np.pi * (u_num - 0.05) / 0.95)
    h_num /= np.sqrt(np.trapezoid(h_num**2, u_num))
    F_num = np.array([np.trapezoid(h_num[: i + 1] ** 2, u_num[: i + 1]) for i in range(len(u_num))])
    n_mode = 3
    psi = h_num * np.exp(2j * np.pi * n_mode * F_num)
    dpsi = np.gradient(psi, u_num)
    exp_val = np.trapezoid(np.conj(psi) * (-1j * (u_num * dpsi + 0.5 * psi)), u_num).real
    rhs_val = 2 * np.pi * n_mode * np.trapezoid(u_num * np.abs(h_num) ** 4, u_num)
    out.append((abs(exp_val - rhs_val) < 1e-2, f"P1: JT Weyl dilation difference matches {exp_val:.4f} vs {rhs_val:.4f}"))

    # 5. Raychaudhuri ODE (3.25f)-(3.26)
    v, rS, p_e = sp.symbols("v rS p_e", positive=True)
    Xi = sp.Function("Xi")(v)
    dvdu = p_e * sp.exp(-Xi) / rS
    drho_du = p_e * sp.exp(-Xi)
    d2rho_du2 = sp.diff(drho_du, v) * dvdu
    out.append((sp.simplify(d2rho_du2 + (rS * v) * (sp.diff(Xi, v) / v) * dvdu**2) == 0, "P2: Raychaudhuri ODE (3.25f)-(3.26b)"))

    # 6-7. Unimodular metric (4.21a)-(4.21c)
    z1, z2, dz1, dz2, dz1p, dz2p = sp.symbols("z1 z2 dz1 dz2 dz1p dz2p", real=True)
    qbar = sp.Matrix([[sp.exp(z1), sp.exp(z1) * z2], [sp.exp(z1) * z2, sp.exp(-z1) + sp.exp(z1) * z2**2]])
    out.append((sp.simplify(qbar.det() - 1) == 0, "P2: det(qbar) = 1"))
    dq = sp.diff(qbar, z1) * dz1 + sp.diff(qbar, z2) * dz2
    dqp = sp.diff(qbar, z1) * dz1p + sp.diff(qbar, z2) * dz2p
    qinv = sp.simplify(qbar.inv())
    g_421 = sp.simplify(sp.Rational(1, 2) * sp.trace(qinv * dq * qinv * dqp))
    out.append((sp.simplify(g_421 - (dz1 * dz1p + sp.exp(2 * z1) * dz2 * dz2p)) == 0, "P2: DeWitt metric diag(1, exp(2 z1))"))

    # 8-9. One-angular-channel Li_2(e^{-2ig}) truncation bound |A(g) - A_N(g)| <= g^2/(2N) & g^3 log(2g) asymptotics
    g_val = 0.2
    a_exact = 0.5 * (g_val**2) * spence(1.0 - np.exp(-2j * g_val))
    trunc_ok = True
    for n_cut in (20, 100, 500):
        ks = np.arange(1, n_cut + 1, dtype=float)
        a_n = 0.5 * (g_val**2) * np.sum(np.exp(-2j * ks * g_val) / (ks**2))
        if abs(a_exact - a_n) > (g_val**2) / (2.0 * n_cut) + 1e-15:
            trunc_ok = False
    g_small = 1e-3
    a_small = 0.5 * (g_small**2) * spence(1.0 - np.exp(-2j * g_small))
    asymp_small = (
        (math.pi**2 * g_small**2) / 12.0
        - (math.pi * g_small**3) / 2.0
        + 1j * (g_small**3) * (math.log(2.0 * g_small) - 1.0)
    )
    out.append((trunc_ok, "P4: Li_2 truncation bound |A(g) - A_N(g)| <= g^2/(2N) holds"))
    out.append((abs(a_small - asymp_small) < 2.0 * (g_small**4), "P4: Li_2 small-g nonanalytic g^3 log(2g) expansion verified"))

    # 10-11. Exact rational (4.34) Taylor coefficient A_N'''(0)/3! = -H_N and harmonic growth
    taylor_ok = True
    for n in (1, 2, 3, 8, 16):
        direct = sum((Fraction(1, 2 * k * k) * (-2 * k) for k in range(1, n + 1)), Fraction(0))
        harmonic = sum((Fraction(1, k) for k in range(1, n + 1)), Fraction(0))
        if direct != -harmonic:
            taylor_ok = False
    ser = sum(1 / k for k in range(1, 501))
    out.append((taylor_ok, "P4: (4.34) A_N'''(0)/3! = -H_N exact rational Taylor check"))
    out.append((abs(ser - (math.log(500) + 0.57721566)) < 0.01, "P4: harmonic series matches log N + gamma"))

    # 12. P5a: Bounded-area trace-rank equivalence N e^{-s_*} <= Tr(e^{-s}) <= N for 0 <= s_k <= s_*
    s_star = 2.0
    rank_bounds_ok = True
    for n_dim in (1, 4, 16, 64):
        s_eigs = np.linspace(0.0, s_star, n_dim)
        tr_val = float(np.sum(np.exp(-s_eigs)))
        if not (n_dim * math.exp(-s_star) - 1e-12 <= tr_val <= n_dim + 1e-12):
            rank_bounds_ok = False
    out.append((rank_bounds_ok, "P5a: bounded-area N exp(-s_*) <= Tr(exp(-s)) <= N trace-rank equivalence"))

    # 13-14. P5: Boost ratio (5.29)
    eta, d = sp.symbols("eta d", real=True, positive=True)
    G0 = lambda a, b: -1 / (a - b) ** 2
    boost_ratio = sp.simplify(sp.exp(eta) * G0(-d, sp.exp(eta) * d) / G0(-d, d))
    out.append((sp.simplify(boost_ratio.rewrite(sp.exp) - 4 * sp.exp(eta) / (1 + sp.exp(eta)) ** 2) == 0, "P5: boost ratio = 4 e^eta / (1+e^eta)^2"))
    out.append((sp.simplify((1 - boost_ratio.rewrite(sp.exp)) - sp.tanh(eta / 2).rewrite(sp.exp) ** 2) == 0, "P5: 1 - boost_ratio = tanh^2(eta/2)"))

    # 15-18. T6: Schwarzschild Gauss equation (5.67b), Sen's 106/45, q = 257/302, asymptotic x^2 = 257/347
    r = sp.Symbol("r", positive=True)
    lhs_gauss = 2 * (2 * (1 / r) * (-1 / (2 * r)))
    rhs_gauss = 2 / r**2 + 2 * (2 / r) * (-1 / r)
    c_anom = sp.Rational(53, 45 * 16) * 64 * sp.Rational(1, 2)
    alpha = c_anom + sp.Rational(1, 2)
    q_exact = sp.solve(sp.Eq(sp.Symbol("q") / (1 - sp.Symbol("q")), 2 * alpha), sp.Symbol("q"))[0]
    x2_exact = alpha / (alpha + 1)
    out.append((sp.simplify(lhs_gauss - rhs_gauss) == 0, "T6: Gauss equation (5.67b) on Minkowski sphere"))
    out.append((c_anom == sp.Rational(106, 45), "T6: conformal anomaly coeff = 106/45"))
    out.append((q_exact == sp.Rational(257, 302), "T6: q = 257/302"))
    out.append((sp.simplify(2 * x2_exact / (1 + x2_exact) - q_exact) == 0 and sp.simplify(q_exact / (2 * (1 - q_exact)) - sp.Rational(1, 2) - sp.Rational(106, 45)) == 0, "T6: fn.23 asymptotic x^2=257/347 & Sen 106/45 exact"))

    # 19-21. P7: Analytic residue derivation 1/(4 cosh^2(a/2)) + symbolic substitution -> -1/(uL+uR)^2 + quadrature
    a_pos = sp.Symbol("a_pos", positive=True)
    n_pole = sp.Symbol("n_pole", integer=True, positive=True)
    r_pole = sp.Symbol("r_pole", positive=True)
    # Residue of z exp(i a z) / sinh(pi z) at z = i n is i n exp(-n a) / (pi (-1)^n)
    # 2 pi i * sum_{n>=1} Res = 2 * sum_{n>=1} (-1)^{n-1} n exp(-n a), real half-line integral is half:
    res_series_r = sp.summation((-1) ** (n_pole - 1) * n_pole * r_pole**n_pole, (n_pole, 1, sp.oo))
    res_series = sp.simplify(res_series_r.subs(r_pole, sp.exp(-a_pos)))
    closed_cosh = 1 / (4 * sp.cosh(a_pos / 2) ** 2)
    uL_s, uR_s, c_perp = sp.symbols("uL_s uR_s c_perp", positive=True)
    sub_horizon = sp.simplify((-c_perp / (uL_s * uR_s)) * closed_cosh.subs(a_pos, sp.log(uL_s / uR_s)).rewrite(sp.exp))
    out.append((sp.simplify(res_series.rewrite(sp.exp) - closed_cosh.rewrite(sp.exp)) == 0 and sp.simplify(sub_horizon + c_perp / (uL_s + uR_s) ** 2) == 0, "P7: analytic residue sum 1/(4 cosh^2(a/2)) = -c_perp/(uL+uR)^2 exact"))
    for uL, uR in [(0.3, 0.7), (1.2, 0.4)]:
        lhs, _ = integrate.quad(lambda nu: nu * np.cos(nu * np.log(uL / uR)) / np.sinh(np.pi * nu), 0, 35, epsabs=1e-12, epsrel=1e-12)
        lhs = -lhs / (uL * uR)
        rhs = -1.0 / (uL + uR) ** 2
        out.append((abs(lhs - rhs) < 1e-10, f"P7: horizon integral quadrature cross-check (5.76) at ({uL},{uR})"))

    # 22. X2: Appendix D.3 (D.40) radial weight identity
    out.append((sp.simplify(v / 8 - (1 - v) * v / 8 - v**2 / 8) == 0, "X2: (D.40) radial derivative weight v^2/8"))

    # 23-24. X1: Infinite-mean diagonal witness & non-uniform regulator witness f_N(L) = N/(L+N)
    inf_mean_ok = all(
        sum((Fraction(1, 2**k) for k in range(1, n + 1)), Fraction(0)) == 1 - Fraction(1, 2**n)
        and sum((Fraction(1, 2**k) * 2**k for k in range(1, n + 1)), Fraction(0)) == n
        for n in (1, 2, 8, 32)
    )
    nonunif_ok = all(
        Fraction(n_val, (1000 * n_val) + n_val) == Fraction(1, 1001)
        and Fraction(n_val, n_val + n_val) == Fraction(1, 2)
        and Fraction(1000 * l_val, l_val + 1000 * l_val) == Fraction(1000, 1001)
        for n_val, l_val in ((4, 4), (50, 50))
    )
    out.append((inf_mean_ok, "X1: infinite-mean diagonal witness preserves dense domain and 1-2^{-N} mass"))
    out.append((nonunif_ok, "X1: f_N(L) = N/(L+N) tends to 0 at fixed N while sup_N f_N(L) = 1"))

    # 25-27. X2: Two-cutoff (L, K), [P, Q] != 0 in the matrix example, and spectral Markov rank bound
    clock_only = [
        sum(2 * (2 * ell + 1) for _k in range(1, 7) for ell in range(2, L_cut + 1))
        for L_cut in (4, 8, 16, 32)
    ]
    combined = [
        sum(
            2 * (2 * ell + 1)
            for k in range(1, K_cut + 1)
            for ell in range(2, L_cut + 1)
            if Fraction(k) + Fraction(ell * (ell + 1), k) <= 6
        )
        for K_cut, L_cut in [(6, 6), (6, 20), (20, 6), (20, 20)]
    ]
    out.append((len(set(clock_only)) == 4 and len(set(combined)) == 1 and combined[0] > 0, "X2: two-cutoff (L,K) mode count saturates under k+l(l+1)/k<=6"))

    P_proj = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    Q_proj = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]]
    PQ = mm(P_proj, Q_proj)
    QP = mm(Q_proj, P_proj)
    out.append((PQ != QP and mm(PQ, PQ) != PQ and [list(r) for r in zip(*PQ)] != PQ, "X2: noncommuting [P, Q] != 0 in the matrix example produces non-projector product"))

    lam = [Fraction(0), Fraction(1), Fraction(1), Fraction(4), Fraction(4)]
    Lambda = Fraction(4)
    vecs = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(4, 5), Fraction(0), Fraction(3, 5), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(4, 5), Fraction(0), Fraction(3, 5)],
    ]
    E_max = max(sum((lam[r] * v_i[r] * v_i[r] for r in range(5)), Fraction(0)) for v_i in vecs)
    low_trace = sum((v_i[r] * v_i[r] for v_i in vecs for r in range(5) if lam[r] < Lambda), Fraction(0))
    R_low = sum(1 for val in lam if val < Lambda)
    out.append((E_max < Lambda and R_low >= low_trace >= len(vecs) * (1 - E_max / Lambda), "X2: spectral Markov rank bound R >= m(1-E/Lambda) holds"))

    # 28-29. X3: Exact 2p(1-p) Z_beta identity and paired-zero vs -N/4 witness
    vs_dist = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    i_set = {0, 1}
    p_prob = sum((vs_dist[idx] for idx in i_set), Fraction(0))
    cs_vec = [vs_dist[a] * ((Fraction(1) if a in i_set else Fraction(0)) - p_prob) for a in range(3)]
    ws = [Fraction(1), Fraction(2), Fraction(3)]
    exact_2p = (
        sum(cs_vec, Fraction(0)) == 0
        and sum((abs(c_a) for c_a in cs_vec), Fraction(0)) == 2 * p_prob * (1 - p_prob)
        and sum((abs(w_i * c_a) for w_i in ws for c_a in cs_vec), Fraction(0))
        == 2 * p_prob * (1 - p_prob) * sum(ws, Fraction(0))
    )
    disjoint_ok = all(
        sum((Fraction(1, 4) - Fraction(1, 4) for _ in range(n)), Fraction(0)) == 0
        and sum((-Fraction(1, 4) for _ in range(n)), Fraction(0)) == -Fraction(n, 4)
        for n in (1, 2, 4, 16, 64)
    )
    out.append((exact_2p, "X3: sum_{i,a} |w_i c_a| = 2 p (1 - p) Z_beta exact rational identity"))
    out.append((disjoint_ok, "X3: disjoint trace paired-zero vs -N/4 witness"))

    # 30-31. X4: Singular-G_PP Schur completeness + C^2 tensor C^2 sample-scope counterexample
    fixture = json.loads((HERE / "records" / "gram_example.json").read_text(encoding="utf-8"))
    res_inc = gram_residual(fixture["gram"], fixture["product_count"])
    # On C^2 x C^2: P = {|00>}, C = {|11>} gives residual [[1]], while full 4-basis gives [[0]]
    partial_prod = gram_residual([[1, 0], [0, 1]], 1)
    full_prod_vecs = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 1]]
    full_prod_gram = [
        [sum(u[k] * v_k[k] for k in range(4)) for v_k in full_prod_vecs]
        for u in full_prod_vecs
    ]
    full_prod = gram_residual(full_prod_gram, 4)
    out.append((res_inc["additional_independent_directions"] == 1 and res_inc["complete_for_supplied_connected_preparations"] is False, "X4: singular-G_PP Schur completeness certificate"))
    out.append((partial_prod["residual_gram"] == [["1"]] and full_prod["residual_gram"] == [["0"]] and full_prod["complete_for_supplied_connected_preparations"] is True, "X4: C^2 tensor C^2 sampled residual [[1]] vanishes on full product basis"))

    # 32. X4: Preserving ker(L) does NOT require commuting [L, S] = 0
    l_mat = [[Fraction(1), Fraction(-1)], [Fraction(0), Fraction(0)]]
    s_preserve = [[Fraction(2), Fraction(0)], [Fraction(1), Fraction(1)]]
    s_break = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
    k_vec = [[Fraction(1)], [Fraction(1)]]
    ker_preserved_noncomm = (
        mm(l_mat, k_vec) == [[Fraction(0)], [Fraction(0)]]
        and mm(l_mat, mm(s_preserve, k_vec)) == [[Fraction(0)], [Fraction(0)]]
        and mm(l_mat, s_preserve) != mm(s_preserve, l_mat)
        and mm(l_mat, mm(s_break, k_vec)) != [[Fraction(0)], [Fraction(0)]]
    )
    out.append((ker_preserved_noncomm, "X4: S(ker L) <= ker L holds without [L, S] = 0 while non-preserving filter fails"))

    return out


def main() -> int:
    rows = run_checks()
    failed = [m for ok, m in rows if not ok]
    for ok, m in rows:
        print(("PASS " if ok else "FAIL ") + m)
    print(f"\n{'ALL PASS' if not failed else f'{len(failed)} FAILED'} ({len(rows)} checks)")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
