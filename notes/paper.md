---
title: "An algebraic quantization of gravity from the null cone"
authors: "Venkatesa Chandrasekaran"
affiliation: "Leinweber Institute for Theoretical Physics, Stanford University, Stanford, CA 94305, USA"
email: "venc@stanford.edu"
date: "2026-11-23"
arxiv: "arXiv:2611.34924v1 [hep-th] 25 Nov 2026"
source_pdf: "3_paper.pdf"
source_sha256: "d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af"
pages: 83
---

<!--
Reading edition extracted from 3_paper.pdf (83 pages, SHA-256 d17caccbee57cfbee6fc2eeed2e5a53467c9401be979fd2952aa2bf92d5443af) via PyMuPDF.
Line-break hyphenations are joined and ligatures normalized; all prose, footnotes, acknowledgements,
figure captions, equation numbers (2.1)-(E.18), and references [1]-[84] are preserved from the PDF.
Mathematical expressions in displayed equations are verified directly against the PDF page images in 5_dissection.md and 8_checks.py.
-->

<!-- PDF Page 1 -->

An algebraic quantization of gravity from the null cone
Venkatesa Chandrasekaran∗
Leinweber Institute for Theoretical Physics, Stanford University, Stanford, CA 94305, USA
November 23, 2026
Abstract
We propose a background independent quantization of vacuum general relativity on four dimensional
Lorentzian spacetimes.
Starting from first order gravity, we solve the gravitational constraints on
intersecting null cones of a bulk subregion and obtain the reduced phase space at finite GN. We promote
its canonical Poisson brackets to commutation relations and use deformations of the reduced action to
define an algebra of observables. Equipped with this, we use Gaussian wavefunctions of canonical pairs
to construct a nonperturbative Hilbert space representation, for which this algebra generates a type I
factor. By composing amplitudes between states prepared on null cones, we then obtain a Lorentzian
path integral in which each sum over intermediate states converges absolutely. As a check, we compute
the amplitude for graviton pair creation and annihilation on a null cone nonperturbatively in GN and
find a finite closed form expression, even though expanding first in GN yields a logarithmic divergence.
We next use diffeomorphism invariance of the path integral to show that a macroscopic causal diamond
with a given maximum size has a finite dimensional Hilbert space. From the Lorentzian trace we obtain
the Bekenstein Hawking entropy for marginally trapped surfaces and calculate its logarithmic correction
for large Schwarzschild black holes, recovering at one loop the coefficient Sen obtained through Euclidean
methods. We end by deriving the semiclassical Einstein equations to one loop as the low energy limit of
this theory.
Contents
Introduction
2
2
A prologue in JT gravity
5
2.1
A gravitational clock on a finite null cone
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
2.2
Quantization and gluing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
3
Reduced phase space of intersecting null cones
11
3.1
First order gravity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
3.2
Null initial data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
3.3
The symplectic form with edge modes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18
3.4
The reduced Hamiltonian
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
3.5
The metric and dressed observables . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
3.6
Matching fields across subregions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
22
4
Quantization on the null cone and path integral representation
24
4.1
Algebra of observables . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
4.2
Hilbert space representation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
4.3
Quantization of boundary observables
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
4.4
Finiteness of transition amplitudes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
31
∗venc@stanford.edu
arXiv:2611.34924v1  [hep-th]  25 Nov 2026

<!-- PDF Page 2 -->

5
Hilbert space of a causal diamond and black hole entropy
34
5.1
Existence of states in a causal diamond
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
35
5.2
The discrete spectrum of the area operator
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
5.3
Entropy of marginally trapped surfaces . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
5.4
Spatial topology and null states . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49
6
The semiclassical limit
51
6.1
The classical solution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
52
6.2
Graviton fluctuations and backreaction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
A Null constraints and symplectic reduction
54
A.1 The tetrad and spin connection on a null boundary . . . . . . . . . . . . . . . . . . . . . . . .
54
A.2 Corners and edge modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
55
A.3 The null constraints
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
58
B Boundary terms in the Hamiltonian
59
B.1 The Hamiltonian . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
60
B.2 Translating the boundary
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
61
B.3 The reduced Hamiltonian
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
63
C Representations of the algebra of observables
64
C.1 Physical inner product . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
64
C.2 Weyl ordering and contact terms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
65
C.3 Boundary operators
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
67
D Fluctuations about the classical solution
68
D.1 One loop determinant
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
68
D.2 Corner boosts and two sided graviton correlators . . . . . . . . . . . . . . . . . . . . . . . . .
70
D.3 Focusing and the number of graviton states . . . . . . . . . . . . . . . . . . . . . . . . . . . .
73
E Axiomatic formulation of Lorentzian quantum gravity
76
E.1
Conditions on amplitudes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76
E.2
Equivalence with Euclidean formulation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
77
E.3
Realization in first order gravity
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
79
1
Introduction
In perturbative quantum gravity we typically choose a fixed background spacetime and quantize small
fluctuations of its metric. But nonperturbatively, background independence requires us to treat all spacetimes
dynamically, so we must specify observables independently of any particular background. One way to do
this is to dress a bulk field to a reference frame defined by gravitational data on the boundary of a finite
subregion. Relative to this frame we can specify where to evaluate the field in different spacetimes even as
the metric fluctuates strongly. We would like to use these observables to define finite transition amplitudes
between gravitational states on initial and final spacelike slices, and to understand when a classical spacetime
satisfying the Einstein equations emerges from these amplitudes.
For scattering about Minkowski spacetime we usually specify momenta and polarizations of incoming and
outgoing gravitons at the asymptotic boundary, but loop corrections to their scattering amplitudes in pure
general relativity lead to UV divergences that make the theory perturbatively nonrenormalizable [1]. String
theory addresses this difficulty by replacing pointlike interactions with the splitting and joining of strings. At
long wavelengths string amplitudes reproduce general relativity [2], but the expansion in string coupling does
not fix them nonperturbatively even for flat space scattering, let alone for transitions between states on the
fluctuating boundary of a finite subregion.

<!-- PDF Page 3 -->

Loop quantum gravity on the other hand begins with a densitized triad on a spacelike slice that determines
its metric, while the conjugate Ashtekar Barbero connection encodes its extrinsic curvature [3,4]. In these
variables one can impose invariance under diffeomorphisms within the slice by group averaging [5]. For
general boundary states, it remains an open problem how to then solve the Hamiltonian constraint so that
the physical inner product is independent of how one slices spacetime and its semiclassical continuum limit
recovers the Einstein equations [6].
In AdS/CFT we can construct gravitational observables through their representations in a boundary
conformal field theory, whose inner product and Hamiltonian already define amplitudes in the bulk dual
nonperturbatively [7]. Observables in a boundary subregion can even tell us about gravitational subregions
in the bulk. For example, the Ryu Takayanagi formula relates the entanglement entropy of such a subregion
to the area of a bulk minimal surface [8], while quantum error correction explains how different boundary
subregions can represent the same bulk observable [9,10].
Motivated by the above, we seek in this paper a nonperturbative algebra of observables for a finite bulk
subregion directly from gravitational data on its own boundary, with the gravitational action determining the
time evolution of its observables [11]. In a causal diamond we can dress these observables to a dynamical
reference frame at the spacelike corner where the future null cone from its past tip intersects the past null
cone from its future tip. This frame specifies where we evaluate an observable as the metric fluctuates, so we
include its position and orientation as gravitational edge modes in the reduced phase space. This dressing is
invariant under a diffeomorphism acting on the bulk metric and boundary edge modes together, while surface
symmetries transform edge modes relative to the metric and act on the observables through gravitational
surface charges [12,13]. Describing two subregions independently introduces a reference frame on each side of
the boundary between them, so gluing requires invariance under the surface symmetry acting on both sides
together. On the boundary Hilbert spaces this condition defines the entangling product, wherein one restricts
their tensor product to states annihilated by the sum of charges on the two boundaries, each defined using its
outward normal [12].1
On solutions of the gravitational constraints, the Hamiltonian reduces to a surface charge [15,16], so a
boundary algebra containing it also contains time translations of its observables. This property, together with
the Einstein equations and the equations of motion for matter, allows perturbative reconstruction of bulk
observables from boundary data in asymptotically flat and AdS spacetimes [17]. In perturbative quantum
gravity, the bulk subregion algebras of black hole exteriors and static regions of de Sitter spacetime likewise
contain a boundary (or observer) Hamiltonian [18,19]. And for subregions of a black hole horizon, the algebra
of dressed fields and surface charges can be derived directly by canonically quantizing metric perturbations
and gravitational edge modes [20].
A description of the interior in terms of boundary observables is particularly natural when the boundary
is null. To specify a classical solution inside a null cone, we can choose two functions along its generators
together with data at its cuts and solve the null constraints [21, 22]. Expressing the symplectic form in
terms of this data yields the Poisson brackets of freely specifiable fields [23–25]. We can thus quantize the
gravitational data of one subregion without first expanding the metric about a chosen classical solution. On
a boundary shared by two such subregions, the same data specifies which quantum states we must match
when we join them. Composing their amplitudes in this way allows us to define a gravitational path integral
on a spacetime covered by subregions.
In pure Jackiw Teitelboim (JT) gravity with two asymptotic boundaries one can readily complete this
program to obtain the Hilbert space and Hamiltonian [26] on the disk. In three dimensional pure gravity, one
can actually do the same for causal diamonds [27]. To see how boundary states can determine the amplitude
for a larger region, we can turn to gravity with negative cosmological constant, where quantization of the
reduced phase space leads to Virasoro TQFT [28]. With geodesic lengths or dihedral angles fixed on the
outer boundary of a triangulation [29], we glue the amplitudes for individual tetrahedra by summing over
labels on interior edges to obtain the gravitational partition function at fixed topology.
Extending this description to four dimensions requires us to account for propagating degrees of freedom of
the gravitational field in each subregion when we sum over states on its boundary. Our starting point is first
order gravity, in which the tetrad determines the metric and defines a local Lorentz frame, while the spin
1This is in the spirit of existing proposals in the literature on quantizing gravitational subregions through representations of
the corner symmetry algebra [14].

<!-- PDF Page 4 -->

connection ωµν specifies parallel transport in that frame. Upon recasting the Einstein Hilbert action in terms
of these variables, the curvature of ωµν couples to a spacetime two-form Bµν with antisymmetric indices. If
this two-form is varied freely, the theory is topological and has no local propagating degrees of freedom. To
obtain general relativity, we impose the simplicity constraint that Bµν be the Hodge dual of eµ ⋏eν, where
eµ are the tetrad one-forms and ⋏denotes their spacetime wedge product.2 Varying the connection then sets
torsion to zero, while varying Bµν yields the Einstein equations. Since the constraint contains no derivatives,
it adds no boundary term to variation of the bulk action. The same boundary variables can therefore be used
for gluing, now with the two local propagating degrees of freedom of general relativity included.
Once the null constraints are solved, the action depends only on boundary fields and edge modes. To
quantize them we follow the algebraic formulation of quantum field theory, in which observables and their
relations can be specified before choosing a state [31,32]. This is important even for QFT in curved spacetime,
where there need not be a preferred vacuum [33]. Here the spacetime itself can fluctuate, so it becomes
critical. We use the first order action to determine relational observables, including boundary and corner
terms in order for composition in time to agree with gluing. Coupling a source j to an observable in the
action then lets us insert that observable in an amplitude by differentiating with respect to j.
To construct the gravitational path integral over all of spacetime, we identify the outgoing boundary of
one subregion with the incoming boundary of another and sum over physical states on their shared boundary.
A cobordism M : Σ0 →Σ1 is a spacetime subregion bounded by an incoming hypersurface Σ0, an outgoing
hypersurface Σ1, and possibly additional boundary components on which states are specified (Figure 19). In
order to specify incoming and outgoing states for a causal diamond D, we cut off its past and future tips
with small spacelike hypersurfaces Σ0 and Σ1, which we refer to throughout as the caps of D.3 Following the
null generators from either cap, we reach the corner S where the two null cones intersect (Figure 7). With
the affine parameter of an incoming null generator set to zero at Σ0 and its scale fixed by the gravitational
boundary data there, its value at S defines the reading of a gravitational clock. To specify bulk fields on
either null cone we must say where in spacetime they are evaluated and in which local Lorentz frame their
components are measured, hence the boundary edge modes enter the sum over states along with bulk fields
when we join two causal diamonds.
We organize the remainder of the paper as follows. We start with JT gravity in Section 2, where the clock
reading increases with the proper width of a causal diamond while the curvature stays fixed. With the dilaton
fixed at both corners, we show that even a causal diamond of bounded width admits infinitely many orthogonal
states with identical clock probabilities, while its observables generate a type I∞factor. In Section 3 we obtain
the reduced phase space and Hamiltonian of a causal diamond in four dimensions, where gravitational radiation
changes the clock reading even at fixed corner area. We determine the Poisson brackets of radiative and corner
data and how to match this data on the overlap of two subregions. In Section 4 we quantize these brackets
and construct a Hilbert space representation in which the boundary observables generate a type I factor. At
finite GN each sum over intermediate states in the resulting Lorentzian path integral converges absolutely. We
evaluate one such sum in closed form for graviton pair creation and annihilation on a null cone, and explicitly
obtain a finite result, even though expanding in GN before summing yields a logarithmic UV divergence.
In Section 5 we show that a macroscopic causal diamond with a given maximum size has a finite dimensional
Hilbert space and hence that its area operator has a discrete spectrum. From the trace over interior states
we obtain the Bekenstein Hawking entropy for marginally trapped surfaces and calculate its logarithmic
correction for large Schwarzschild black holes. At fixed mass we recover the one loop coefficient Sen obtained
from the Euclidean path integral [34]. With the boundary conditions held fixed, we show in Section 5.4
that a state prepared on a connected slice can also be represented by an entangled superposition on two
disconnected spatial components, realizing the algebraic criterion for ER = EPR derived by [35]. Finally, in
Section 6 we recover the semiclassical Einstein equations through one loop for coherent initial states.
2The theory with an unrestricted two-form is called BF theory. The Plebański action for constrained BF theory reproduces
general relativity for this choice of Bµν with an invertible tetrad [30].
3One might worry that cutting off the tips might discard Planck scale physics near either vertex. Each cap bounds only one
causal diamond, however, and another can cover the subregion we excise (Fig. 10). A process localized near the vertex then
contributes to the amplitude for this second causal diamond and hence to the amplitude for the full region when we sum over
physical states on the cap as in (4.29).

<!-- PDF Page 5 -->

In Appendix E we show that first order gravity satisfies Lorentzian axioms under which amplitudes on
closed spacetimes determine a Hilbert space on a cut and a trace on boundary observables. These axioms are
equivalent to the Euclidean axioms of [36] when the Euclidean cylinder has finite trace.
2
A prologue in JT gravity
In a background independent theory of gravity, the clocks and reference frames with which we compare events
belong to the same quantum system as spacetime itself. Given a classical metric, two observers can follow
worldlines γi between intersections p, q and compare the proper times τi =
∫︁γi(−gab dxa dxb)1/2 recorded by
their clocks. When no single metric accounts for a quantum state, however, neither the worldlines nor their
readings can be fixed in advance. The observers can still start and stop their clocks where their worldlines
intersect. We likewise define a gravitational clock for a causal diamond by following an incoming null generator
from the spacelike cap Σ0 that cuts off the past tip to the corner S where it meets the outgoing null cone.
Fixing the tangent vector in a local Lorentz frame on Σ0 sets the scale of the affine parameter, so if we take
it to vanish there its value at the corner defines the clock reading.
To understand what a bound on this reading tells us about the state of the region, we start with JT
gravity coupled to a massless scalar field. Here the proper width of a causal diamond, and hence its clock
reading, can fluctuate even though the metric has the same curvature in every solution. At each width we
can solve for the dilaton sourced by the matter field along both null generators.
In the usual 3 + 1 quantization of general relativity one specifies a wavefunction of the spatial metric on
an entire Cauchy slice of fixed topology [37]. Even for a clock that runs only from Σ0 to S, the argument of
this wavefunction includes the metric outside the causal diamond. Two preparations that differ only outside
S can therefore have vanishing overlap on the full slice. To determine how many independent states the
causal diamond admits, we need an inner product for preparations in the region itself. Since characteristic
data on the incoming null cone, together with compatible data on Σ0, determines the solution in the domain
of dependence of the two surfaces [21], we can quantize this data to prepare a joint state of the clock and the
matter field before adjoining an exterior. To obtain the amplitude for a larger region, we glue neighboring null
cone preparations by matching their fields at the shared corner S. We then compose the amplitudes to the
past and future of the joined slice Σ by summing their product over a basis of states on that slice (Figure 1).
Usual 3 + 1 quantization
Algebraic quantization with null cones
|Ψ⟩
Ψ[hij]
Ψ[h′
ij]
F
G
S
∪S
U1
U2
Σ
∑︁
β
⟨a|
|b⟩
∑︁
β⟨a|U2|eβ⟩⟨eβ|U1|b⟩= ⟨a|U2U1|b⟩
Figure 1: On the left one evaluates the wavefunction on two spatial metrics of the same Cauchy slice, shown with one
spatial dimension suppressed. On the right we match the tetrad and spin connection at S to join the two parts of Σ.
Summing over its basis states |eβ⟩composes the time evolution operators U1 and U2, with the sources G and F on opposite
sides of the slice.
In short, we show that in JT gravity a causal diamond of bounded size admits infinitely many orthogonal
states with identical clock probabilities, even when we fix the dilaton at both corners and prepare the matter
field in the same state, and despite us finding that the associated algebra is type I∞. In four dimensions on
the other hand, shear changes the affine parameter at which a null generator reaches a given area element at
the corner, so a bound on the clock reading also restricts gravitational radiation. In Section 5 we show that it
is precisely this fact which, unlike in JT gravity, yields a finite dimensional Hilbert space, including states
prepared on different spatial topologies.

<!-- PDF Page 6 -->

2.1
A gravitational clock on a finite null cone
In JT gravity we can vary the flux of matter across a null generator while holding the metric and hence the
clock reading fixed. To compare boost charges at that reading, we solve for the dilaton sourced by the flux,
since the value of the dilaton at the corner generates the boost.
To that aim, null generators of the incoming null cone Hp of a causal diamond D run from Σ0 to the
corners S = {SL, SR} where they meet the outgoing null cone Hq. On either null generator the affine
parameter specifies where to insert a field. The embedding X[h] into spacetime depends on the gravitational
boundary data h, including the local Lorentz frame eΣ0, so under a diffeomorphism f,
X[f ∗h] = f −1 ◦X[h], X[f ∗h]∗(f ∗g) = X[h]∗g.
(2.1)
The metric X∗g can therefore distinguish field configurations by what an observer would find, while assigning
the same reading to those related by a diffeomorphism [12,38].
To determine the metric that enters this clock reading, we write gab = ηµνeµaeνb, where µ, ν = 0, 1, and
vary eµa independently of the spin connection ωaµν, whose only independent component ω01 enters the
torsion two-form T µ = deµ + ωµν ⋏eν. Absorbing the overall gravitational coupling into Φ and Yµ, we write
the first order action [39] with a minimally coupled scalar field φ as
I[e, ω, Y, Φ, φ] =
∫︂
D
[︃
YµT µ + Φ
(︁
dω01 + L−2
AdSϵg
)︁
−1
2dφ ⋏⋆dφ
]︃
+ I∂D,
(2.2)
where LAdS is the AdS radius, ϵg = e0 ⋏e1 the spacetime volume two-form, and ⋆the Hodge dual defined by
gab. Varying the Lagrange multipliers Yµ imposes T µ = 0 and fixes the spin connection in terms of eµa, and
varying the dilaton Φ yields R = −2/L2
AdS.
With the curvature fixed, we use global coordinates τ, σ centered at the midpoint of the spacelike geodesic
Σ of length w joining the corners. Its ends lie at (0, ±σS). In these coordinates the metric and the incoming
null generators take the form
ds2 = L2
AdS sec2σ (−dτ 2 + dσ2), τ = |σ| −σS.
(2.3)
Along the right sided null generator the affine parameter u vanishes at the past tip p and satisfies (∂uλ)|p = 1,
where λ denotes proper distance from the center on a slice of constant τ. Σ0 lies on such a slice with its ends
at λc = ϵw/2 for fixed 0 < ϵ < 1. At the right sided corner λ = w/2 (Figure 2), so the clock reads
λ = LAdS
∫︂σ
0
sec s ds,
(2.4a)
u = LAdS tan σ = LAdS sinh(λ/LAdS),
(2.4b)
u∗(w) = (∂uλ)|Σ0[u(w/2) −u(λc)] = LAdS
sinh[w/(2LAdS)] −sinh(λc/LAdS)
cosh(λc/LAdS)
.
(2.4c)
Because (∂uλ)|Σ0 in (2.4c) compensates any rescaling of u, the reflection about the midpoint of Σ that
exchanges the two null generators preserves the clock reading. We can therefore infer the width w from a
clock on either side, since its reading increases strictly from zero.
To compare the flux of matter at fixed clock reading, we take u = 0 and ∂uλ = 1 on Σ0, so u = u∗at SR.
After eliminating the spin connection in (2.2), variation with respect to gab yields the null constraint along
the right sided null generator [40]. For initial data Φ(0), ∂uΦ(0), integrating this constraint determines the
change relative to a solution with constant φ,
∂2
uΦ = −(∂uφ)2, ∆Φ(u∗) = −
∫︂u∗
0
(u∗−u)(∂uφ)2 du.
(2.5)
The two solutions can therefore have the same affine parameter u∗at SR and different values of Φ(SR)
(Figure 3). Even in vacuum we can change the corner values of the dilaton by rescaling Φ on the same
spacetime.

<!-- PDF Page 7 -->

SL
SR
u∗
Σ
Σ0
p
w/2
λc
Figure 2: In this side view of the AdS2 hyperboloid (gray), the null generators from p meet Σ0 a proper distance λc = ϵw/2
from its midpoint. We normalize their tangents there and follow the solid blue segments to the corners of Σ, each a proper
distance w/2 from its midpoint, to obtain the clock reading u∗(w) in (2.4c).
σ = −π/2
σ = π/2
Σ0
Σ1
Σ
SL
SR
u0
u = 0
Figure 3: Penrose diagram of the finite causal diamond between the timelike boundaries σ = ±π/2 of global AdS2. The
spacelike geodesic Σ of proper length w joins the two corners. For the matter shock in (2.5) we set u = 0 on Σ0 and
u = u∗at SR. The shock crosses the right sided incoming null generator at u0 and lowers Φ(SR) at fixed u∗.
In order to then quantize the field φ whose flux changes the corner dilaton in (2.5), we label cuts on
each null generator by v = 2λ/w, from v = ϵ at the ends of Σ0 to v = 1 at the corner. The wave equation
∂+∂−φ = 0 determines the field in the causal diamond from its two profiles φi(v) and the field φ0(x) and
momentum density πφ(x) in a fixed coordinate x on Σ0. To find their brackets and the momentum conjugate
to the clock, we integrate the bulk symplectic potential of (2.2),
θM = Yµ δeµ + Φ δω01 −(⋆dφ) δφ.
(2.6)
Integrating from SL to SR, we traverse the left sided null generator toward Σ0 and the right sided null
generator away from it. The pullback of ⋆dφ changes sign between them, so the two scalar contributions
add, while matching the scalar field and the local Lorentz frame cancels the terms at the two ends of
Σ0. Furthermore, a variation of u∗displaces the null generators and Σ0 together in (τ, σ), with conjugate
momentum pu∗. Therefore, including the rapidity Γi of the local Lorentz frame at each corner yields, up to
an exact variation,
Θ = pu∗δu∗+
∑︂
i=L,R
∫︂1
ϵ
(∂vφi) δφi dv +
∫︂
Σ0
πφ δφ0 dx +
∑︂
i=L,R
Ki δΓi.
(2.7)
We note that in the symplectic form Ω= δΘ, the corner dilaton Ki = Φ(Si) generates boosts at Si.
Now, with the scalar field and both corner charges fixed, the dilaton on Σ0 can still vary. For two such
solutions on the same spacetime the matter stress tensor cancels when we subtract the equations obtained by
varying gab. Eliminating ∇2∆Φ with the trace then yields
∇a∇b∆Φ = gab∆Φ
L2
AdS
.
(2.8)

<!-- PDF Page 8 -->

Of its three independent solutions cos τ/ cos σ, sin τ/ cos σ and tan σ, only sin τ/ cos σ vanishes at both
corners [40]. Hence, with the tetrad e0 = LAdS sec σ dτ and e1 = LAdS sec σ dσ, varying ω01 determines ∆Yµ
from ∆Φ. The resulting constraint and its substitution in (2.6) at fixed v, x yield
dΦ + Y0e1 + Y1e0 = 0,
(2.9a)
∆Φ = c sin τ
cos σ ,
(2.9b)
∆θM|Hp∪Σ0 = −c d
(︂cos τ
cos σ δσ
)︂⃓⃓⃓
Hp∪Σ0
,
(2.9c)
∆pu∗δu∗= −2c sec σS δσS = −
c
LAdS
δw,
(2.9d)
where the boundary displacements δσ = ±δσS add, with δw = 2LAdS sec σS δσS and, since c is arbitrary, pu∗
ranges over the real line at each u∗> 0.
2.2
Quantization and gluing
The dilaton mode in (2.9) allows us to vary the momentum conjugate to u∗even with the matter field and
both corner charges fixed. Once we quantize this pair, two wavefunctions with the same modulus yield the
same distribution of clock readings, yet we can make their overlap vanish by choosing how their relative
phase varies with u∗.
To see this, note that at fixed corner charges the terms for φ in (2.7) are independent of u∗and pu∗, so
we can quantize the clock and the matter field separately. For smooth f supported away from the ends of
null generator i, integration by parts in Ωshows that the smeared current ji(f) shifts φi by f/2. With u∗
represented on L2(R+, du∗) and a boost of rapidity η at Si generated by Φ(Si), we obtain
ji(f) =
∫︂1
ϵ
f ∂vφi dv,
(2.10a)
[ˆ︁ji(f),ˆ︁jj(g)] = iℏ
2 δij
∫︂1
ϵ
f(v) ∂vg(v) dv ˆ︁1,
(2.10b)
(ˆ︁u∗ψ)(u∗) = u∗ψ(u∗),
(2.10c)
(︁
eiη ˆ︂
Ki/ℏψ
)︁
(u∗) = eiηΦ(Si)/ℏψ(u∗).
(2.10d)
For the scalar field we choose a pure Gaussian state |Ωφ⟩of canonical pairs (qj, pj) for the two profiles φi
on the null generators and the fields φ0, πφ on Σ0. The scalar field has a single constant mode on Hp ∪Σ0,
and its conjugate momentum follows from (2.7),
p1 =
∫︂
Σ0
πφ dx +
∑︂
i=L,R
[φi(1) −φi(ϵ)].
(2.11)
Averaging φ0 with a smooth weight that integrates to unity defines q1, for which the Gaussian wavefunction
lies in L2(R, dq1). For centers q0
j , p0
j and widths ∆qj > 0, the operators aj annihilate |Ωφ⟩and satisfy
[aj, a†
k] = δjkˆ︁1, hence their adjoints generate the occupation number basis,
aj = ˆ︁qj −q0
j
2∆qj
+ i∆qj
ℏ
(ˆ︁pj −p0
j), j = 1, 2, . . . ,
(2.12a)
|n⟩=
∏︂
j: nj>0
(a†
j)nj
√︁
nj! |Ωφ⟩,
(2.12b)
Hφ ≃
∞
⨁︂
m=0
Symm ℓ2(N).
(2.12c)
The vectors with finite total occupation m = ∑︁
j nj are orthonormal and span a dense subspace of Hφ.

<!-- PDF Page 9 -->

Having quantized the clock and the matter field on Hp ∪Σ0, we can prepare a state on the geodesic
Σ joining the corners. At fixed corner charges the coefficient of each occupation number state of φ is a
wavefunction of u∗. Bounding the clock reading by ℓ(D) restricts each of these wavefunctions to the same
interval,
HΣ = L2(R+, du∗) ⊗Hφ,
(2.13a)
(PDψ)(u∗) = 1[0,ℓ(D)](u∗) ψ(u∗),
(2.13b)
HD = PDHΣ ≃L2([0, ℓ(D)], du∗) ⊗Hφ.
(2.13c)
We take the inner product by pairing the matter excitations in the bra and ket and integrating over their
common clock reading (Figure 4).
(a) j
= a†
j|Ωφ⟩, j′
j = δj′j, u′
∗
PD
u∗= 1[0,ℓ(D)](u∗) δ(u′
∗−u∗)
(b) ⟨u′
∗, Ωφ|aj′ak′ PD a†
ja†
k|u∗, Ωφ⟩= u′
∗
PD
u∗
(︄
j′
k′
j
k
δj′jδk′k
+ j′
k′
j
k
δj′kδk′j
)︄
Figure 4: (a) An open line adds one excitation to the Gaussian state |Ωφ⟩. Joining it to a line in the adjoint state identifies
their mode indices. At fixed corner charges the clock line identifies the two readings, and PD restricts their common
value (2.13b). (b) For a product of a clock state and the Gaussian matter state, the clock kernel in (a) multiplies both
matter field contractions. The nj! Wick contractions in mode j account for the normalization (nj!)−1/2 in (2.12b).
In Section 5.1 we construct HD in four dimensions from a Gaussian state centered on a spherical null cone
by projecting onto the allowed clock readings before and after acting with boundary observables (5.20). In
JT gravity the projector acts on the clock alone, so we can hold the field in a normalized state |ξ⟩∈Hφ and
vary the phase of a normalized smooth clock wavefunction h(u∗) supported in 0 < u∗< ℓ(D). The states Ψn,
n ∈Z, all have the same cumulative probability F for the clock reading. We evaluate their overlap by gluing
on Σ (Figure 5a) and using the variable s = F(u∗),
Ψn(u∗) = h(u∗)e2πinF (u∗)|ξ⟩,
(2.14a)
F(u∗) =
∫︂u∗
0
|h(v)|2 dv,
(2.14b)
⟨Ψm|Ψn⟩=
∫︂1
0
e2πi(n−m)s ds = δmn.
(2.14c)
To distinguish these states we can measure the generator of dilations of u∗, which differentiates the
phase e2πinF (u∗). Its symmetrically ordered form is Q(u∗pu∗) = −iℏ(u∗∂u∗+ 1/2), where Q denotes Weyl
quantization (Appendix C.2). Since F ′(u∗) = |h(u∗)|2, we find
⟨Ψn|Q(u∗pu∗)|Ψn⟩−⟨Ψ0|Q(u∗pu∗)|Ψ0⟩= 2πnℏ
∫︂∞
0
u∗|h(u∗)|4 du∗.
(2.15)
For any one choice of |ξ⟩, the states Ψn thus span an infinite dimensional subspace of HD.
Having projected the states of a single interval onto the allowed clock readings, we can now join two such
intervals to prepare a state on a larger spatial slice. On the time symmetric slice of the eternal black hole in
pure JT gravity [26], we cut the geodesic at the bifurcation surface S. When we match the dilaton there, the
opposite orientations make the two corner terms in (2.7) sum to Φ(S) δ(ΓR −ΓL) (Figure 5b), so a common
boost has zero charge, though of course the sum of the two proper lengths can still fluctuate in the joint state.
In four dimensions, matching the area elements at S likewise cancels the charge associated to a common
boost (3.66), while a collar of fixed proper width can enclose different volumes (Figure 18).
In a similar vein, to extend a preparation |b⟩in time at fixed spatial topology, we glue it to a cobordism
M : Σ0 →Σ1 by summing over a basis on Σ0. Partitioning the possible readings of the outgoing clock into
intervals Iα, we obtain
|ψ⟩= UM|b⟩=
∑︂
α
PαUM|b⟩, Pα = 1Iα(ˆ︁u∗).
(2.16)

<!-- PDF Page 10 -->

(a)
|b⟩
⟨a|
∑︂
n
∫︂ℓ(D)
0
du∗
Σ
⟨a|PD|b⟩
(b)
ΓL
ΓR
ΦL(S) = ΦR(S)
S
Φ(S) δ(ΓR −ΓL)
Figure 5: (a) On Σ we multiply the wavefunction of |b⟩by the conjugate wavefunction of |a⟩at the same clock reading and
matter field occupation numbers. We sum over these mode occupations and integrate u∗over the range in (2.13b). For Ψn
and Ψm the overlap of matter states is one and the clock integral equals δmn. (b) Joining neighboring geodesic intervals
identifies their dilatons at S. Since the two copies of S have opposite orientations, the corner term in (2.7) depends only on
the relative boost.
The state on Σ1 can therefore be a coherent superposition of different elapsed times. To distinguish outgoing
states with the same probabilities for Iα, we combine bounded functions of ˆ︁u∗and dilations with smearings of
φi on the null generators and of φ0, πφ on Σ0. At fixed Φ(SL), Φ(SR) these observables generate all rank one
operators under weak closure (Appendix C.3). Restricting both external states to HD then yields B(HD), of
type I∞since the Ψn form an infinite orthonormal family. Intuitively, this is because we prepare a joint state
|u⟩of the clock and the matter field on Hp ∪Σ0 before specifying an exterior, such that gluing its adjoint to
Σ1 yields the probability |⟨u|UM|b⟩|2 for normalized states.
To compute the contribution of each Ψn to the trace, we prepare the future half of D. Analytically
continuing the boost rapidity η to iπ in (2.10d) multiplies Ψn by exp[−πΦ(Si)/ℏ] at each Si. After time
evolution UM to Σ1, we glue this preparation CD to its time reflection, summing over all states of the clock
and φ. Its unnormalized density operator W = C†
DCD (Figure 6) then satisfies
⟨Ψm|W|Ψn⟩= e−2π(KL+KR)/ℏ⟨Ψm|U †
MUM|Ψn⟩= e−2π(KL+KR)/ℏδmn,
(2.17a)
TrHD W ≥
N
∑︂
n=1
⟨Ψn|W|Ψn⟩= Ne−2π(KL+KR)/ℏ
(2.17b)
for arbitrary N. Thus Tr W = ∞and W/ Tr W cannot define a density matrix.
Σ1
CD
C†
D
|i⟩
⟨j|
e−πKL/ℏ
e−πKR/ℏ
∑︁
i
j = i
i
SL
SR
TrHD W
Figure 6: Gluing the preparation to its time reflection sums over a complete basis on Σ1, so the time evolution cancels by
unitarity. On each copy the orange half turns multiply the state by e−πKL/ℏat SL and e−πKR/ℏat SR. Identifying the
two remaining intervals sets j = i on the radial cut of the annulus, so the trace sums over i. Each orthogonal Ψn enters
with the same weight in (2.17a).
Fundamentally, every occupation number state of φ in JT gravity can have the same clock wavefunction,
since u∗depends only on the geodesic length (2.4c), (2.13b). But this is not true in four dimensions, where,
with the initial area element and expansion fixed, shear increases the clock reading at a cut of a given
area element (Figure 17), so projecting onto ¯u∗≤ℓ(D) also restricts the radiative states at fixed corner
area (4.10c), (5.2).
Additionally, gluing across a time reflection weights a state by the two corner dilatons in JT gravity (2.17a)
and by the corner area A in four dimensions (5.23). But it is only in four dimensions that the null constraints
also bound A for a given ℓ(D) and thereby constrain the relative boost generator A /(8πGN). In Section 5.2

<!-- PDF Page 11 -->

we use the change in the graviton two point function across S under a relative boost to show that a causal
diamond of bounded size admits only finitely many independent states.
3
Reduced phase space of intersecting null cones
In JT gravity the matter shock lowered the dilaton at the corner without changing the clock reading, since at
fixed proper width the null generator followed the same geodesic. We could thus prepare any state of the
matter field with the same clock wavefunction. In four dimensions the radiation we wish to quantize changes
the transverse metric on the null cone itself.
As gravitational radiation shears neighboring null generators, their transverse separations grow at different
rates in different directions. This change of shape affects the clock because the square of the shear reduces
the expansion through the Raychaudhuri equation, even in vacuum [24]. With the same initial area element
and expansion at ∂Σ0, the null generators therefore enclose less area at a given affine parameter than they
would without shear. Reaching the same area element at S then takes a larger clock reading, so a bound on
the average reading restricts the radiation on the null cone.
The same focusing can bring neighboring null generators to a caustic before they reach S. In solving the
null constraints at finite GN, we must then determine how much of the spacetime can be recovered from
one null cone and compatible data on its spacelike cap [21]. Where the spacetime itself remains smooth, we
can place a spacelike cap before the null generators focus (Figure 8) and choose a second causal diamond
whose null boundaries are regular near the caustic [41]. Matching tetrads and spin connections on the overlap
then allows us to continue the same solution using the characteristic data on the second causal diamond
(Figure 10). Since every point of a smooth globally hyperbolic vacuum spacetime admits such a neighborhood,
we can choose a cover for each solution and recover the full reduced phase space P(M ) by gluing overlapping
causal diamonds. In (3.31) we identify different covers of the same solution while holding fixed the data on
the boundary of M .
To describe a single causal diamond D, we fix a smooth cobordism between the spacelike caps Σ0 and Σ1,
with truncated null cones Hp and Hq meeting transversely at S (Figure 7). We write eΣ for the embedding
X and local Lorentz frame of each boundary component Σ. A displacement of Σ or a boost of its local
Lorentz frame relative to the bulk fields can carry a surface charge, so the variables on which these charges
act become edge modes [25,42]. We therefore vary the first order action with its boundary terms included.
The boundary variation determines the symplectic form, and translating a cap determines the Hamiltonian
generating time evolution of both the radiative modes and the edge modes.
3.1
First order gravity
When we joined two geodesic intervals in JT gravity, matching the dilaton at their shared corner canceled
the charge of a common boost. In four dimensions we can tilt a spacelike slice about S by a rapidity that
varies across the surface, so we must match the boost charge at each point when we join the two sides. The
component of the spin connection in the plane normal to S transports the local Lorentz frame by a boost.
We therefore vary ωµν independently in the first order action, with Bµν subject to the simplicity constraint,
to identify the area element that weights the change of rapidity in the corner term.4
Using a torsion free spacetime derivative ∇a, we write the curvature two form in a local Lorentz frame as
F µν
ab = 2∇[aωb]
µν + 2ω[a
µ
ρ ωb]
ρν.
(3.1)
The action is then [30]
I[B, ω, Φ] =
1
16πGN
∫︂
M
(︃
Bµν ⋏F µν −1
2ΦµνρσBµν ⋏Bρσ
)︃
+ I∂M,
(3.2)
4The indices µ, ν refer to an oriented vector bundle with metric ηµν of signature (−+ ++), while Latin indices a, b serve as
abstract spacetime indices.

<!-- PDF Page 12 -->

ℓa
p
ℓa
q
S
Σ1
Σ0
Hq
Hp
D
t
Figure 7: A causal diamond D. Small spacelike caps Σ0 and Σ1 replace the vertices and make the region a cobordism
D : Σ0 →Σ1. The null cones Hp and Hq extend from their respective caps and intersect at the corner S. The fields
Bµν, ωµν and the boundary frames determine the tetrad through the simplicity and null constraints. The arrows ℓa
p and ℓa
q
are the future directed null generators of these boundaries at S, normalized by the choice of affine parameter on Hp and
Hq, respectively. Time t increases upwards. Dashed arcs lie behind the visible part of D.
Σ0
∂Σ0
crossings of null generators
S
Σ0
curvature singularity
S
(a)
(b)
Figure 8: A smooth spacelike slice meets the incoming null generators at different affine parameters measured from S. The
resulting cut ∂Σ0 bounds the past cap Σ0, shown in green. The dashed curves follow the null generators to the past of this
cut, where they cross in pairs at distinct regular points in (a) and terminate at a spacelike curvature singularity in (b).
where the Lagrange multiplier satisfies Φµνρσ = Φ[µν][ρσ] = Φρσµν and ϵµνρσΦµνρσ = 4Λ. We use ϵ0123 = 1,
so ϵµνρσϵµνρσ = −24. The trace part of Φµνρσ is therefore −(Λ/6)ϵµνρσ and is fixed by Λ.
Varying the tracefree part of Φ imposes
Sµνρσ = Bµν ⋏Bρσ + 1
24ϵµνρσϵαβγδBαβ ⋏Bγδ = 0.
(3.3)
With an invertible tetrad eµa and fixed orientation, we choose the following solution of S = 0
Bµν = 1
2ϵµν
ρσeρ ⋏eσ,
(3.4)
with gab = ηµνeµaeνb. Thus Bµν fixes eµa up to local Lorentz transformations and hence fixes gab. Varying
ωµν and Bµν then yields
∇[aBµν
bc] = 0,
(3.5a)
Fµν = ΦµνρσBρσ.
(3.5b)
With (3.4), equations (3.5) imply ∇[aeµb] = 0 and Rab = Λgab. These equations constrain the Ricci tensor,
while the Weyl tensor carries the two local radiative degrees of freedom as usual.

<!-- PDF Page 13 -->

To see how (3.2) arises, we start from the usual Einstein Hilbert action
1
16πGN
∫︂
M
(R −2Λ) ϵg,
(3.6)
where ϵg = √−g d4x is the spacetime volume form. For the torsion free spin connection ω(e) of the tetrad, it
can be shown that
R ϵg = 1
2ϵµνρσeµ ⋏eν ⋏F ρσ[ω(e)],
(3.7a)
ϵg = 1
24ϵµνρσeµ ⋏eν ⋏eρ ⋏eσ.
(3.7b)
On the solution (3.4), Bµν ⋏Bρσ is proportional to ϵµνρσ, so only the fixed trace of Φ enters the volume
term. Using the two tetrad identities above, we can thus write the bulk action with ω varied independently as
I −I∂M =
1
32πGN
∫︂
M
ϵµνρσeµ ⋏eν ⋏
(︃
F ρσ −Λ
6 eρ ⋏eσ
)︃
.
(3.8)
Before reduction the boundary data hΣ consists of eΣ and the pullbacks of Bµν and ωµν to Σ. Varying
the spin connection at fixed B and Φ and integrating by parts yields
δω
(︁
I −I∂M
)︁
=
1
16πGN
[︃
−1
2
∫︂
M
(ϵg)dabc δωdµν ∇[aBµν
bc] ϵg +
∫︂
∂M
Bµν ⋏δωµν
]︃
.
(3.9)
The bulk term vanishes by (3.5a). To cancel the boundary term we use the covariant derivatives of the future
null generators ℓµ
s of Hp, Hq and the future unit normals nµ
i to Σ0, Σ1. Holding fixed the tetrad and null
normals, we vary only the spin connection to obtain
δω(∇aℓµ
s ) = δωa
µ
ν ℓν
s,
(3.10a)
δω(∇anµ
i ) = δωa
µ
ν nν
i .
(3.10b)
Where the two null cones meet at S, their normals also enter the boundary action through ℓp · ℓq. This
inner product depends on the normalization of the null generators, which we fix by choosing a parameter on
each null cone. On a cut of Hs we choose the other null normal ns so that ns · ℓs = −1. At S this yields
nµ
p =
ℓµ
q
−ℓp · ℓq
.
(3.11)
Truncating the vertices introduces a joint at each ∂Σi. There the unit normal to the spacelike cap lies in the
plane of ℓµ
s and nµ
s , so its inner product with the null generator specifies its direction,
nµ
i =
ℓµ
s
2(−ni · ℓs) −(ni · ℓs)nµ
s ,
(s, i) = (p, 0), (q, 1).
(3.12)
Writing ℓa
s = eµaℓµ
s , we use the inverse tetrad Eµa projected onto a cut to express the inaffinity and
expansion along a null boundary. On a spacelike cap the corresponding term depends on the trace of its
extrinsic curvature, with na
i = eµanµ
i and hab
i
the inverse induced metric. In these conventions,
κs = −nsµℓa
s∇aℓµ
s ,
(3.13a)
Θ(ℓs) = Eµ
a∇aℓµ
s ,
(3.13b)
Ki = hab
i ebµ∇anµ
i .
(3.13c)
From the area element µ = E2 ⋏E3 determined by Bµν at the joints, we obtain both the corner area and
the volume form on each null boundary,
A =
∫︂
S
µ, ηs = dus ⋏µ.
(3.14)

<!-- PDF Page 14 -->

With ϵΣ the volume form on a cap, the boundary action combines these curvature terms with the logarithms
of the normal inner products at the three joints,
I∂M =
∑︂
s=p,q
IHs +
1
8πGN
[︃∫︂
Σ0
ϵΣK0 −
∫︂
Σ1
ϵΣK1
+
∫︂
∂Σ0
µ log(−n0 · ℓp) +
∫︂
∂Σ1
µ log(−n1 · ℓq) −
∫︂
S
µ log(−ℓp · ℓq/2)
]︃
,
(3.15a)
IHs =
ϵs
8πGN
[︃∫︂
Hs
ηs(κs + Θ(ℓs)) −
∫︂
Cs,+
µ +
∫︂
Cs,−
µ
]︃
,
(3.15b)
where the null contributions have signs ϵp = 1 and ϵq = −1. The cuts Cs,−and Cs,+ are at the lower and
upper ends of Hs in us, respectively. The κs + Θ(ℓs) terms cancel variations of the normal and transverse
components of ω in Bµν ⋏δωµν [43]. After imposing torsionlessness, £ℓsµ = Θ(ℓs)µ integrates to the difference
of the areas of the two cuts, so only the inaffinity enters the null boundary action [44],
∫︂
Hs
ηsΘ(ℓs) =
∫︂
Cs,+
µ −
∫︂
Cs,−
µ, IHs =
ϵs
8πGN
∫︂
Hs
ηsκs.
(3.16)
This cancellation is made after variation: δω and the terms at Cs,± remain in the symplectic potential. In
Appendix A, we derive the signs from the orientations in (3.15a). The integrals over Σ0, Σ1, ∂Σ0, ∂Σ1 vanish
as the caps shrink to smooth vertices.
3.2
Null initial data
On the incoming null cone Hp we are free to specify the two polarizations of gravitational radiation through
the conformal metric of its cuts. Since the null normal is tangent to Hp, the variation of this metric along
each null generator fixes the shear. Given the area element and expansion at ∂Σ0, we can then integrate the
focusing equation to determine the area element as a function of affine parameter [24].
On either null boundary H we omit the label s and write ℓµ for the future directed, affinely parametrized
null normal and nµ for the transverse null normal, with ℓ· n = −1. The affine parameter u has tangent
ℓµ = eµa(∂u)a, and the coordinates yA label the null generators. Since ⋆2
η = −1 on two forms, the simplicity
constraints determine the tetrad Eµ
A pulled back to a cut and hence its induced metric qAB = ηµνEµ
AEν
B.
To separate the bulk degrees of freedom5 from the area, we choose the conformal metric ¯qAB to have unit
determinant relative to the fixed area two form ϵ0 and write
(⋆ηBuA)µν = −2ℓ[µEν]
A ,
(3.17a)
Eµ
A = nν(⋆ηBuA)νµ,
(3.17b)
qAB = ϱ2¯qAB,
(3.17c)
dA = ϱ2ϵ0.
(3.17d)
On each null cone let γy and γy′ denote the segments of any two distinct null generators between ∂Σi
and S. To specify ∂Σi and keep the null cone regular up to S, we impose conditions on the tetrad e and the
embeddings X in eΣ. The allowed pairs form the set
Bϵ =
{︁
(e, eΣ) | dA|∂Σi = ϵ2 dA|S, ϱ|γy > 0, γy ∩γy′ = ∅
}︁
.
(3.18)
At fixed 0 < ϵ < 1, both the corner area and the affine parameter at S can vary. For smooth invertible tetrads
the vacuum field equations (3.5) then yield the reduced phase space
P(D) =
{︁
(e, ω(e), eΣ) | Rab = Λgab, (e, eΣ) ∈Bϵ
}︁/︁
∼,
(3.19)
5We use “bulk” both for data along a null boundary, in contrast to corner data, and for the spacetime interior. It should be
clear from context which we mean.

<!-- PDF Page 15 -->

where ∼identifies configurations related by a diffeomorphism or a local Lorentz transformation acting on the
bulk fields and gravitational boundary data together.6 The data on Hp and Σ0, together with compatible
data at their joint ∂Σ0, determines the solution in their domain of dependence and hence the metric induced
there on the outgoing null cone Hq [21,45].
To determine how the cut expands and shears, we need the change in separation of neighboring null
generators, measured by
KAB = EBµ∇Aℓµ, EA =
∂
∂yA , [ℓ, EA] = 0.
(3.20)
Since ℓis normal to the cut, the torsionless condition yields
∇[aeµ
b] = 0 =⇒ℓa∇aEA
b = EA
a∇aℓb, K[AB] = 0.
(3.21)
The trace of Kab is the expansion and its tracefree part is the shear,7
Θ(ℓ) = qabKab, σab = Kab −1
2Θ(ℓ)qab.
(3.22)
We use the Raychaudhuri equation to determine how the cross sectional area changes along a null generator.
Our curvature conventions are
2∇[c∇d]va = Ra
bcdvb, Rbd = Ra
bad.
(3.23)
For an affinely parametrized null generator in a solution of the vacuum field equations (3.5),
ℓa∇aℓµ = 0, Rabℓaℓb = 0,
(3.24)
so Kab determines focusing along each null generator.
To determine the area from the shear, we use the inverse conformal metric to raise indices on its variations,
so (∂u¯q)AB = ¯qAC ¯qBD∂u¯qCD. Expressing the expansion and shear in these variables puts the Raychaudhuri
equation in the form
£ℓqAB = 2KAB = 2σAB + Θ(ℓ)qAB,
(3.25a)
£ℓΘ(ℓ) = −KabKab −Rabℓaℓb,
(3.25b)
Θ(ℓ) = 2£ℓϱ
ϱ
,
(3.25c)
σAB = ϱ2
2 £ℓ¯qAB,
(3.25d)
Cℓ≡£ℓΘ(ℓ) + 1
2Θ2
(ℓ) + σabσab = 0,
(3.25e)
d2ϱ
du2 + ϱ
8(∂u¯q)AB ∂u¯qAB = 0.
(3.25f)
The Raychaudhuri equation Cℓ= 0 determines ϱ from ¯q, ϱ(0) and ∂uϱ(0) [24,25]. At a smooth vertex we
measure solid angle in a local Lorentz frame with unit time direction ta. Setting u = 0 there and normalizing
each null tangent by |taℓa| = 1 then yields, for the solid angle element ϵ0 of this local Lorentz frame, ϱ(0) = 0
and ∂uϱ(0) = 1. For another ϵ0, ∂uϱ(0) corresponds to a positive function of yA.
6By the Gauss and Codazzi equations, the metric and extrinsic curvature induced on each spacelike cap by a vacuum solution
in P(D) satisfy the Hamiltonian and momentum constraints. We thus impose these constraints before choosing the Gaussian
wavefunction of the reduced radiative and corner variables in Section 4.2.
7Recall that lowercase Latin indices are abstract spacetime indices and capital indices denote components on a cut, projected
with qab = δab + ℓanb + naℓb.

<!-- PDF Page 16 -->

To compare values of the affine parameter at a given area element on an expanding null generator, we
use v = ϱ/ϱS(y), where ϱS(y) is the value of ϱ at S. The cap condition in (3.18) puts ∂Σi at v = ϵ and S at
v = 1. We can therefore integrate (3.25f) from ∂Σi. For initial slope pϵ,y = ∂uϱ|v=ϵ > 0 we obtain
∂v log(∂uϱ) = −v
8(∂v¯q)AB∂v¯qAB,
(3.26a)
∂uϱ = pϵ,y exp[−Ξy(v)],
(3.26b)
Ξy(v) = 1
8
∫︂v
ϵ
s (∂s¯q)AB ∂s¯qAB ds,
(3.26c)
pϵ,y[u(v, y) −u(ϵ, y)] = ϱS(y)
∫︂v
ϵ
eΞy(s)ds.
(3.26d)
For a smooth vertex ϵ = 0 and p0,y = 1, so at the corner the clock reads u∗(y) = u(1, y). Since Ξy(v) ≥0,
shear increases the affine parameter needed to reach a given ϱS(y) from the vertex. Shear encountered near
the initial cut enters Ξy(v) at every subsequent cut, so the delay continues to grow even after the shear
has vanished (Figure 9). On a capped null cone, rescaling u by a positive factor multiplies the change in
affine parameter from ∂Σi to S by that factor and divides pϵ,y by it. Their product therefore defines a clock
independent of this normalization,
u∗(y) = pϵ,y[u(1, y) −u(ϵ, y)] = ϱS(y)
∫︂1
ϵ
eΞy(v) dv.
(3.27)
Neighboring null generators
∂Σ0
S
Time delay from shear
u
σAB = 0
σAB ̸= 0
u∗−u
Transport from the corner
S
n
ℓ
Hq
Hp
Figure 9: The orange quadrilaterals mark the same four null generators on successive cuts. In the center the shear free
congruence reaches the corner area element at the dotted line. The sheared congruence reaches it at the later clock
reading u∗. On the right the intersecting null cone Hq supplies the transverse expansion and shear at S. The orange arrow
transports this data along Hp to the marked cut, where ℓis tangent to the null generator and n is its transverse null normal.
With
∫︁
S ϵ0 = 4π, the area and averaged clock are
A =
∫︂
S
ϱS(y)2ϵ0, ¯u∗=
∫︁
S ϱSu∗ϵ0
∫︁
S ϱSϵ0
.
(3.28)
Each solution thus determines its own reading ¯u∗.8
Although (3.26b) ensures ∂uϱ > 0 wherever v is a regular coordinate on the expanding null cone, the
Raychaudhuri equation (3.25f) allows shear to bring this derivative to zero while ϱ > 0. At such a turning point
v = ϱ/ϱS ceases to be a coordinate, although u still parametrizes a smooth null boundary until neighboring
null generators focus at a caustic or distinct null generators intersect while ϱ > 0 [24]. If either happens
between ∂Σi and S, the null generators cease to define the embedded null boundary required in (3.18). We
can still cover the point where these null generators focus or cross with a new causal diamond, since every
point of a smooth globally hyperbolic vacuum spacetime admits a causally convex normal neighborhood.
Within that neighborhood we choose one vertex to the timelike past of the point and the other to its timelike
8In Section 5.2 we impose ¯u∗≤ℓ(D) to count the states of a causal diamond of bounded size. Both ¯u∗and A vary on this
subset of (3.19), with (1 −ϵ)
√︁
A /(4π) ≤¯u∗by (3.27) and Cauchy Schwarz on S.

<!-- PDF Page 17 -->

future, sufficiently close that their null cones intersect at a smooth cut while ∂uϱ is still positive on each
null generator.9 The characteristic data induced on each causal diamond then reconstructs the metric in
its domain of dependence [21,22,45], including in neighborhoods where a congruence from farther away has
already focused (Figure 10).
Before the original null generators focus, we can pass from one causal diamond to the next across a
spacelike cap Σ where their embedded images Di, Dj ⊂M overlap. Writing Xi, Xj for the embeddings of Σ
as the future cap of Mi ⊂Di and the past cap of Mj ⊂Dj, respectively, we fix its edge by (X∗
i v)|∂Σ = ϵ so
that the affine parameter there can vary with shear as in (3.26d). To continue the solution from Mi into
Mj, we match X∗
i Bi = X∗
j Bj and X∗
i ωi = X∗
j ωj in one local Lorentz frame. Both portions then induce
the same metric and extrinsic curvature with respect to the future directed unit normal to Σ, so their cap
integrals in (3.15a) cancel by opposite orientation. Since solutions with matching data on Σ have the same
local development there, we obtain [46]
P(Mj ◦Σ Mi) ≃
(︁
P(Mi) × P(Mj)
)︁⃓⃓
hΣ,i=hΣ,j
/︁
∼,
(3.29)
where we identify simultaneous changes of the embedding and local Lorentz frame on both sides of the internal
cap, since these preserve the spacetime obtained by gluing.
On a spatial slice we instead join two subregions at their shared corner S. Identifying angular coordinates
by Y , we match the induced metric and its normal derivatives as in (3.62). The same area element enters
the two boost charges with opposite signs. Upon quotienting by simultaneous changes of the local Lorentz
frames, Ω+ + Ω−descends to the symplectic form on the union, with relative boost angle ΓR −ΓL conjugate
to K (y) = ϱS(y)2/(8πGN) as in (3.66) [12,25].
Agreement on Σ determines the metric in its domain of dependence [21, 47]. Wherever the overlap
Oij = Di ∩Dj extends beyond that domain, we must specify further characteristic data. To keep both causal
diamonds in full, we thus match tetrads and spin connections throughout Oij (Figure 10) and obtain
P(Di ∪Dj) ≃
(︁
P(Di) × P(Dj)
)︁⃓⃓
(ei,ωi)=(ej,ωj)
/︁
∼.
(3.30)
Each pair includes the identification of points and frames on Oij. As in (3.29), we quotient by changes of the
internal embeddings and frames that preserve the glued solution and its boundary data. Moving the surface
dividing a spatial slice within Oij adds to one side precisely the integral of the symplectic current that we
subtract from the other, since the fields and their variations agree throughout the overlap. Combining the
corner terms as in (3.66), we thus obtain the same reduced symplectic form on the union wherever we divide
the slice.
For a globally hyperbolic spacetime M = ⋃︁
i Di, we can now choose a cover separately for each solution.10
Writing Lij for the local Lorentz transformation taking ej to ei on Oij, we impose (3.30) on all overlaps to
obtain
P(M ) ≃
⎛
⎝⨆︂
{Di}
{(zi, Lij) | zi ∈P(Di), ei = Lijej, LijLjk = Lik}
⎞
⎠/︁
∼.
(3.31)
Since ωi is the torsion free spin connection of ei, the same Lij relates ωi and ωj as in (3.60). We compare
two covers on smaller causal diamonds, each contained in one member of each cover. The quotient in (3.31)
identifies descriptions whose fields agree there up to diffeomorphism and local Lorentz transformation, with
the same data on the external boundary. The matched metrics define a single smooth vacuum spacetime on
their union, and every smooth globally hyperbolic vacuum spacetime restricts to such data.
9For example, at a smooth point x in a high energy collision of gravitational waves, take the vertices at γ(±L) on a unit
timelike geodesic through x = γ(0). Halving L eventually places the entire causal diamond in a convex normal neighborhood of
x [41]. With | ˙γ · ℓ| = 1 at each vertex and tidal curvature of order ℓ−2
P , where ℓP = √GNℏis the Planck length, the geodesic
deviation equation predicts a transverse separation u δθ[1 + O(u2/ℓ2
P )] for null generators initially an angle δθ apart. Since
u ≃L at S, we can take L ≪ℓP and place the caps at v = ϵ while preserving the curvature at x.
10A cover by the domains of dependence of intersecting double null sheets was proposed in [48]. Such sheets can be constructed
from truncated past null cones [49].

<!-- PDF Page 18 -->

Di
Dj
Oij
S
Σ
(a)
D′
i
D′
j
O′
ij
S
Σ
(b)
Figure 10: In each spacetime the blue and green causal diamonds overlap in the hatched region. We truncate the blue null
cone at Σ. Its null generators continue along the dashed curves to a caustic (dot), which occurs at a smaller change in
affine parameter in (b) because the shear is greater for the same area and expansion at S. We match the tetrads and spin
connections throughout the overlap. The green null generators then extend our description of the spacetime beyond the
caustic.
3.3
The symplectic form with edge modes
Displacing a cut along its null generators changes the area it encloses even on a fixed spacetime. At a given
affine parameter, boosting the local Lorentz frame at the cut can likewise change the event at which we
measure bulk observables. To identify the charges for these transformations, we vary the embedding and
local Lorentz frame independently of the bulk fields. A displacement ξa of the cut on a fixed solution then
defines a variation δξ with charge variation
δHξ = Ω(δ, δξ).
(3.32)
A diffeomorphism acting on the fields and the embedding together preserves pullbacks and amounts to a
gauge transformation.
For a radiative observable O and a charge Hξ acting on the edge modes e, the symplectic form Ω= δΘ on
the reduced phase space determines the Poisson bracket
{O, Hξ} = δξO.
(3.33)
In the symplectic potential Θ we therefore need to track variations of ϱ, ω, ℓand n induced by the null
constraints. It is easy to show that the symplectic potential takes the form
θM =
1
16πGN
Bµν ⋏δωµν, θ = θM + dα.
(3.34)
With ⋆g denoting the Hodge dual for the spacetime metric,
α =
1
16πGN
⋆g
(︁
eµ ⋏δeµ)︁
.
(3.35)
On the constraint surface, dα removes the charge associated to a local Lorentz transformation acting on eµa
and ωµν together [50]. On the other hand displacing a boundary frame changes an observable’s location or
components, so its charge remains.
For the bulk contribution, we define βa and the one forms Kµ for µ = 2, 3 by
βa = −nµ∇aℓµ,
(3.36a)
Kµ = KA
µ dyA,
(3.36b)
KA
µ = qBCEC
µKAB.
(3.36c)
Using θM above, we obtain
∫︂
H
θM =
1
8πGN
∫︂
H
[︁
µ ⋏δβ + du ⋏(E2 ⋏δK3 −E3 ⋏δK2)
]︁
.
(3.37)

<!-- PDF Page 19 -->

At fixed tetrad the integrand reduces to
η
(︁
δκ + δΘ(ℓ)
)︁
,
(3.38)
where κ = ℓaβa. Varying the action on the null boundary cancels this term. For ∇[aeµb] = 0, we first hold
the null normals and angular coordinates fixed, δℓa = δna = 0 and δyA = 0. Collecting the terms at the cuts
in Θ∂, we obtain the null symplectic potential [23,25]
ΘH =
1
16πGN
∫︂
H
η
[︁
σABδqAB −(2κ + Θ(ℓ))δ log ϱ2]︁
+ Θ∂.
(3.39)
As is well known, shear is conjugate to the conformal metric since σABδqAB = (1/2)(∂u¯q)AB δ¯qAB. In
Appendix A we evaluate (3.37) in an adapted tetrad, keeping the corner term
∫︁
∂H α and allowing the null
normals to vary along H as in (A.8)–(A.9).
To account for displacements of the boundary as well, we must vary its embedding X in M . Under a
displacement χa = δXa ◦X−1, the pullback of a spacetime tensor T transforms as [13],
δ(X∗T) = X∗(δT + £χT).
(3.40)
Hence a simultaneous diffeomorphism of T and X preserves X∗T, whereas varying X alone produces a surface
charge. For variations of the two null normals, the corner symplectic potential is
ΘS =
1
8πGN
∫︂
S
µ
(︃
δΓ + ℓaδna −naδℓa
2(−ℓ· n)
)︃
.
(3.41)
Here Γ parametrizes boosts of the boundary frame, with conjugate momentum µ/(8πGN) [51]. The variations
δℓa and δna include their dependence on h; angular displacements of X couple to the tangential surface
momentum [12,13].
For a smooth null cone, substituting (3.26) into ΘH and expressing variations at fixed v further cancels
out the terms proportional to δu∗at v = 1:
Θ =
∫︂
S
ϵ0K (y)(α −2δJ + δΓ + Υ),
(3.42a)
Ω=
∫︂
S
ϵ0
[︁
K (y) δα + K (y) δΥ + δK (y) ∧(α −2δJ + δΓ + Υ)
]︁
.
(3.42b)
α = 1
4
∫︂1
0
v2 (∂v¯q)AB δ¯qAB dv,
(3.42c)
J = 1
16
∫︂1
0
v(1 −v2) (∂v¯q)AB ∂v¯qAB dv.
(3.42d)
The boost generator is the integral over S of the charge aspect K (y) = ϱS(y)2/(8πGN),
K =
∫︂
S
ϵ0K (y) =
A
8πGN
.
(3.43)
Even with the angular embedding held fixed in (3.42b), K (y) couples to the conformal metric through
δK (y) ∧α and to the choice of null normals through the term in (3.41),
Υ = ℓaδna −naδℓa
2(−ℓ· n)
.
(3.44)
If we also vary the angular embedding, the Lie derivative in (3.40) enters the shear term in the symplectic
potential and couples the angular edge modes to the conformal metric as in (A.14).
Finally, we use T = 0 for the independent constraints on ωµν required to preserve S = 0 under time
evolution, and CA = 0 for the constraints solved in the reduction, including S = 0, T = 0, the Gauss
constraint and the null constraints. We identify configurations related by a gauge transformation of both
the fields and the boundary frame. In canonical coordinates ϕ = (q, p) on the resulting phase space, the
embedding into the constraint surface determines the boundary fields and their symplectic form,
h = ι(ϕ), CA(ι(ϕ)) = 0, Ω= ι∗δΘ.
(3.45)
In Section 4.3, Ωfixes normalization of commutators of the smeared canonical variables.

<!-- PDF Page 20 -->

3.4
The reduced Hamiltonian
Once we impose the gravitational constraints, the Hamiltonian that advances a slice in time reduces to
a surface charge [15, 42]. To evaluate this charge on a null cone we must solve the constraints along the
null generators between the two cuts. For a time translation normalized at S, changing the shear between
the cuts can change how far the inner cut advances along the transverse null normal. The surface charge
thus depends on the radiative canonical variables, and the reduced Hamiltonian can generate their time
evolution through its Poisson brackets. To identify this Hamiltonian in the action we choose a foliation and
write ωµν = ωµν
t dt + ωµν
Σ and Bµν = dt ⋏Bµν
t
+ Bµν
Σ . Integrating the term containing (∇iωµν
t ) dxi by parts
separates the bulk symplectic potential,
ΘΣ =
1
16πGN
∫︂
Σ
BΣµν ⋏δωµν
Σ ,
(3.46)
from the Hamiltonian
HΣ = −
1
16πGN
∫︂
Σ
Btµν ⋏(F µν
Σ −Φµν
ρσBρσ
Σ )
−
1
16πGN
∫︂
Σ
ωµν
t
1
2∇[i(BΣ)|µν|jk] dxi ⋏dxj ⋏dxk +
1
16πGN
∫︂
∂Σ
BΣµνωµν
t .
(3.47)
Here F µν
Σ
is the curvature of ωµν
Σ . Varying Bµν
t
and ωµν
t
imposes the constraints
F µν
Σ
= Φµν
ρσBρσ
Σ ,
(3.48a)
∇[i(BΣ)|µν|jk] = 0,
(3.48b)
so HΣ reduces to a pure boundary term [15]. Here we have included the boundary action I∂M of (3.15a) and
varied the edge modes e in I [42].11 Varying the limits of integration evaluates the integrand at the two cuts
u−and u+ with opposite signs. In Appendix B we evaluate these contributions by writing the action as
I =
∫︂tf
ti
[︁
Θt(˙h) −H
]︁
dt.
(3.49)
For a boundary displacement ξa, the Noether charge and its variation are simply
Qξ =
1
16πGN
Bµν(iξωµν) + α(£ξe),
(3.50a)
δHξ =
∫︂
∂Σ
(δQξ −Qδξ −iξθ) .
(3.50b)
When ξ is field dependent, its variation enters through Qδξ [52]. With vanishing torsion [16,50],
(Qξ)ab = −
1
16πGN
(ϵg)abcd∇cξd.
(3.50c)
For a unit boost at S, ξ|S = 0 and ∇aξb|S = ϵba, where ϵab = naℓb −ℓanb. Since ϵabϵba = 2 implies
ϵabδϵba = 0, we obtain
Qξ =
µ
8πGN
, Qδξ = 0.
(3.51)
The associated surface charge is thence the boost generator K , as in (3.41). When we translate a cap, the
map h = ιt(ϕ) changes even at fixed canonical coordinates ϕ = (q, p).
To separate this displacement from the time evolution of ϕ, we pull the symplectic potential back to the
reduced phase space,
Θt(˙h) = (ι∗
t Θt)( ˙ϕ) + Θt(∂tιt), ι∗
t Θt = pk δqk + δχt.
(3.52)
11We note that when varying I, δκ is completely unconstrained around κ = 0.

<!-- PDF Page 21 -->

Extracting the total derivative dχt/dt from δχt( ˙ϕ) puts the action in canonical form,
I =
∫︂tf
ti
(pk ˙qk −Hc) dt + [χt]tf
ti ,
(3.53a)
Hc(ϕ, t) = H(ιt(ϕ), t) −Θt(∂tιt) + ∂tχt.
(3.53b)
We take both partial derivatives at fixed ϕ. For a spacelike cap Σt = Xt(Σ), we read H and Θt from the action
including the cap and joint terms in (B.14a). When Xt moves, the Hamiltonian term −Θt(∂tιt) includes the
surface charge −
∫︁
∂Σt Q∂tXt◦X−1
t
of (B.21).
To see how radiation enters even at fixed cuts, we evaluate the charge on an expanding null cone between
closed cuts at v−and v+. In the coordinates of (B.1), with ϱ = vϱS and ϵ0 = d2y, the divergence (B.7)
reduces (3.47) to
HΣ =
1
16πGN
[︃∫︂
C
ϵ0
{︃
v2ϱ2
S
(︃
µc + ∂vF
2N
)︃
−V AΠA
}︃]︃v+
v−
.
(3.54)
Here we integrate the transverse connection µc against the area element v2ϱ2
Sϵ0 on each cut, while the angular
shift V A couples to the momentum ΠA. In the area coordinate v, the lapse N specifies the displacement
along the transverse null normal per unit coordinate time. The null constraint (B.3) relates N at either cut
to its value at S,
∂v log N = ∂vΞy, N(v, y) = N(1, y) exp[Ξy(v) −Ξy(1)].
(3.55)
Thus even at fixed corner normalization N(1, y), the lapse depends on the shear between the cut and S through
the same integral (3.26c) that enters the clock (Figure 11). The angular divergence of shear enters (B.4),
which determines ΠA and V A from their values at S. With initial data from the intersecting null cone, the
transverse constraints (B.5)–(B.6) also determine µc and the metric coefficient F for the chosen foliation.
Lapse along the null cone
σAB = 0
σAB ̸= 0
S
Time evolution between slices
(q, p)t
(q, p)t+dt
Σt
Σt+dt
{·, Hc} dt
na
t
na
t+dt
{·, K } dγ
S
Figure 11: On the left the blue arrows show the lapse at the two cuts for the same displacement parameter. Shear in
the shaded strip reduces the lapse at the inner cut even though the shear vanishes there. On the right the gray arrows
follow two points as the slice moves. The central arrow shows the time evolution of the canonical pairs generated by Hc
in (3.53b). At fixed S the future unit normal undergoes a uniform boost generated by K .
3.5
The metric and dressed observables
To measure the same polarization of gravitational radiation amongst two solutions, we must specify both the
event and the polarization relative to the gravitational boundary data h in each. Integration along the null
generators in Section 3.2 fixes eµ|Σ, while (3.5) determines how the tetrad varies away from the null boundary.
We parallel transport the local Lorentz frame e along a geodesic from the boundary and measure the field in
that frame at a specified affine parameter. If gluing places this frame in the interior, we can identify the same
observable in both subregions by matching their tetrads and spin connections along the geodesic.
In the 2 + 2 formulation, reconstructing the metric off Hp also requires its derivative in the transverse
null direction. The intersecting null cone Hq supplies the transverse expansion and shear at S (Figure 9). To
transport this data along Hp we use the normal connection and the transverse second fundamental form,
ϖa = qa
bβb = −nµqa
b∇bℓµ,
(3.56a)
K(n)
ab = qa
cqb
dedµ∇cnµ = σ(n)
ab + 1
2Θ(n)qab.
(3.56b)

<!-- PDF Page 22 -->

The Damour Navier Stokes equation [53] and cross focusing equation [54] are the two curvature constraints
Cℓa = 0 and Cℓn = 0.
With ∇[aeµb] = 0, these equations and the tracefree transverse projection of
F µν = ΦµνρσBρσ become
Cℓa = qa
bRbcℓc = 0,
(3.57a)
Cℓn = 1
2qabRab −Λ = (Gab + Λgab)ℓanb = 0,
(3.57b)
(£ℓ+ Θ(ℓ))ϖa = 1
2qa
b∇bΘ(ℓ) −qa
bqcd∇cσdb,
(3.57c)
(£ℓ+ Θ(ℓ))Θ(n) = −1
2R[q] + qab∇aϖb + ϖaϖa + Λ,
(3.57d)
(£ℓσ(n)
ab )TF = 1
2Θ(ℓ)σ(n)
ab −1
2Θ(n)σab + (qa
cqb
d∇(cϖd) + ϖaϖb)TF.
(3.57e)
Here ℓa∇aℓb = 0, R[q] is the scalar curvature of qab, and TF removes the trace with qab. The expansion and
shear in Cℓa = 0 are already determined by £ℓqab. Multiplying (3.57c) by the area element turns its left
hand side into a total derivative along the null generator. With ϖa known, the cross focusing equation fixes
Θ(n), which in turn enters the equation for σ(n)
ab . In each case the initial data comes from the intersecting null
boundary or from smoothness at a vertex. Here Rabℓanb = −Λ, and only Cℓn contains Λ explicitly.
In Appendix B, we integrate (3.5) with ∇[aeµb] = 0 to determine derivatives of eµa and ωaµν transverse
to H and express the lapse, angular shift and gab in terms of h. Smooth compatible data determines a
unique local solution up to diffeomorphism [21,22,45] in which changing the local Lorentz frame transforms
the tetrad and spin connection together while preserving the metric.
We use the edge modes e to dress bulk observables, specifying both the event and the frame in which we
measure components of tensors [55]. More specifically, geodesics launched from the corner embedding X in
directions fixed by e define local coordinates, with frames parallel transported by ω [38]. Then, under δh,
χa = (δX ◦X−1)a is the displacement of a point on a geodesic with tangent ta, holding the affine parameter
and its initial location and direction relative to e fixed. This displacement obeys
tb∇b(tc∇cχa) + Ra
bcdtbχctd = −δΓa
bctbtc,
(3.58)
where we obtain δΓabc by varying the torsion free spin connection and the tetrad as in (A.5), while the
edge modes fix how the initial point and tangent to the geodesic vary. For gab, the variations combine as
δ(X∗g) = X∗(δg + £χg).
For example, we choose f AB with compact support near the event reached at a chosen affine parameter
along a null geodesic from S. Its components in the local Lorentz frame parallel transported along that
geodesic select the polarization of the smeared graviton operator, which we evaluate on the solution with
boundary data h. Under a diffeomorphism, δT = £ξT for a spacetime tensor T and χ = −ξ, so (3.40) yields
σf[h] =
∫︂
du dA f ABσAB, δσf[h] = 0.
(3.59)
3.6
Matching fields across subregions
A measurement of the smeared shear σf[h] in the overlap Oij = Di ∩Dj must refer to the same support and
polarization whichever causal diamond we use to describe it. We therefore match the local Lorentz frames
parallel transported by ωi and ωj along the geodesic from S. For a vector v of the transported frame and
tangent ta to the geodesic, matching as in (3.30) requires the Lorentz transformation Lij between the two
frames to satisfy
vi = Lijvj,
(3.60a)
(ta∇av)i = Lij(ta∇av)j = 0,
(3.60b)
Bi = LijBjL−1
ij ,
(3.60c)
(∇aLij)µ
ν = 0,
(3.60d)

<!-- PDF Page 23 -->

where LijLjk = Lik on triple overlaps. In ∇aLij, the spin connection ωi acts on the upper index µ and ωj
on the lower index ν. With (3.4), ei = Lijej implies gi = gj on each overlap, and the induced metrics define
a metric on the glued cobordism.
For example, circular null geodesics that start together on the Schwarzschild photon sphere in different
orbital planes meet at its antipode at the same Schwarzschild time [56]. We truncate their null cone before they
meet and choose a second causal diamond containing the caustic. Matching the tetrad and spin connection
on the overlap continues the same Schwarzschild geometry across it (Figure 12).
Schwarzschild spacetime
On the photon sphere
r = 0
I +
I −
r = 0
I +
I −
Σ
S
Figure 12: The Penrose diagram on the left shows capped causal diamonds in maximally extended Schwarzschild spacetime.
The dashed gray lines are the horizons. On the right we draw the blue and green causal diamonds on the photon sphere,
with time increasing upwards in both views. Three null generators of the blue null cone reach Σ at distinct angles. Their
dashed continuations meet inside the green causal diamond, which overlaps the blue one before Σ.
To match the connection across S, we use Y to pull the null frame (ℓa
L, na
L) from the −side back to the +
side, where we compare it with (ℓa
R, na
R). For a boost of rapidity γ = ΓR −ΓL, the normals satisfy
ℓR = exp(γ)Y ∗ℓL, nR = exp(−γ)Y ∗nL.
(3.61)
It follows that
q+ = Y ∗q−,
(3.62a)
K(ℓ)
+ = eγY ∗K(ℓ)
−,
(3.62b)
K(n)
+
= e−γY ∗K(n)
−,
(3.62c)
ϖ+ = Y ∗ϖ−+ dγ.
(3.62d)
After pullback by Y , the derivative of the boost angle drops out of the projected normal curvatures and enters
the normal connection. Thus a relative boost affects ϖa at fixed qab. Equations (3.62) match the metric and
both normal derivatives, so the connection agrees on the cut and the constraints in (3.57) propagate the same
data along the null generators on either side.
Importantly, these two subregions induce opposite orientations on the cut, so their boost terms enter the
symplectic potential with opposite signs. After identifying the angular coordinates, let ϱS,±(y)2 denote the
area per unit solid angle on either side. For the boost charges we write
K±(y) = ϱS,±(y)2
8πGN
,
(3.63a)
K (y) = K+(y) + K−(y)
2
,
(3.63b)
∆K (y) = K+(y) −K−(y).
(3.63c)
Matching the induced metrics then yields
K+(y)δΓR −K−(y)δΓL = K (y) δγ, ∆K (y) = 0.
(3.64)

<!-- PDF Page 24 -->

Consequently, a simultaneous shift of ΓR and ΓL then has zero charge and is a gauge transformation. What
then remains is the relative boost γ conjugate to K (y) [25]. Lastly, when S serves only to subdivide a region,
its frame is no longer part of the boundary data after gluing.
For the angular embeddings, we use gS to map a fixed cut into the first subregion and Y to identify it
with the second. Varying their composition yields
s−= Y ◦gS, (s−1
−)∗δs−= (g−1
S )∗
[︁
(Y −1)∗δY
]︁
+ (g−1
S )∗δgS.
(3.65)
On pulling both angular momentum aspects back to the cut, we find that J−A couples to variations of Y .
Including this contribution in Θ+∪−separates it from the charge J+A + J−A for displacements of gS,
Θ+ + Θ−= Θ+∪−+
∫︂
S
d2y (J+A + J−A)[(g−1
S )∗δgS]A + δBS.
(3.66)
Here BS comes from the integrals over the corners in I∂M. Once the outward charges cancel, changes of
gS are gauge transformations, and the symplectic form is Ω+∪−= δΘ+∪−[12,20]. In Ω+∪−, Y and γ are
coupled to the bulk degrees of freedom, while gluing cancels out the contributions of the two null boundaries
to I∂M.
On the two copies S+ and S−of the intermediate cut, our matching conditions identify the integrands
in δHξ. Their contributions cancel by opposite orientation, so the charge on the union has support only
at its outer boundary.
In Appendix B we check explicitly this cancellation for a translated cut.
For
adjacent subregions sweeping out Mi and Mj, the internal boundary terms in the action likewise cancel, so
IM = IMi + IMj.
4
Quantization on the null cone and path integral representation
When we match the gravitational boundary data of two adjoining subregions, their internal boundary terms
cancel and their reduced actions add. If the geometry on their shared spacelike cut Σ is in superposition, we
impose the same matching by pairing the incoming wavefunction with the complex conjugate of the outgoing
one at each boundary configuration. Their overlap then yields the amplitude for the uncut region.
To evaluate this amplitude with a graviton insertion, we must specify where its source acts in every
geometry entering the overlap. Coupling the source to the radiation at the same value of the affine parameter
along a null geodesic from S defines a single deformation of the reduced action without choosing a background
metric (Section 3.5). If two such sources act on opposite sides of Σ, gluing fixes the ordering of their insertions
because the later source acts on the state prepared by the earlier one. For a canonical coordinate and its
conjugate momentum on the same slice, promoting their reduced Poisson bracket to a commutator fixes
the difference between the two orderings of insertions. Since these relations hold for any pair of boundary
wavefunctions, we can define the algebra of observables before choosing a Hilbert space representation in
which to evaluate their matrix elements [31,32,57].
We can prepare excitations on the incoming null cone at a single corner area and calculate their overlaps
before specifying amplitudes for transitions to other areas. Since the charge of a uniform relative boost at
S is proportional to the total corner area, we start with the observables that preserve this charge. The
resulting states all acquire the same phase under the boost, while the distribution of area over S and the
two polarizations of radiation can still fluctuate. We choose a Gaussian wavefunction for each independent
canonical pair to specify the center and width of these fluctuations. Excitations of the product wavefunction
then span the Fock space at that area. Since shear reduces the expansion of the null generators, the affine
parameter needed to reach a given corner area element depends on the radiation even at fixed initial expansion.
Quantizing the angular average of these readings, with their normalization fixed at ∂Σ0 as in (3.28), yields a
gravitational clock ˆ︁¯u∗. Restricting its readings therefore also restricts graviton states (Section 5.1).
Since a graviton insertion can change the total corner area, we fix the inner product (4.16) by choosing
a pure extension of the incoming Gaussian state to the full algebra. The incoming and outgoing states
have square summable coefficients in any orthonormal basis on Σ, since time evolution to the cut preserves
their norms. Cauchy Schwarz then bounds the sum of the absolute values in (4.29) by the product of these
norms (4.30), so the sum over intermediate states converges absolutely at finite GN.

<!-- PDF Page 25 -->

4.1
Algebra of observables
To insert the smeared graviton operator ˆ︁σf in a transition amplitude, we vary the strength of a source coupled
to the classical observable σf[h] of (3.59). The dressing specifies where the source acts relative to S as the
geometry varies, and its smearing f AB selects a polarization in the local Lorentz frame parallel transported
from the corner.
For an observable O[h(t)], coupling a source j(t) deforms the reduced action I by F[j]. To isolate its
effect on an incoming state we evolve from Σ0 to Σ1 with the source turned on and return to Σ0 under the
undeformed action. This glues the two copies of Σ1 with opposite orientations (Figure 13). Identifying the
boundary states as in Appendix C, we obtain the source operator SI(F) in a Hamiltonian representation,
UI(tf, ti) = T exp
[︃
−(i/ℏ)
∫︂tf
ti
ˆ︁H(t) dt
]︃
, SI(F) = U †
I UI+F , F[j] =
∫︂
j(t)O[h(t)] dt.
(4.1)
Here T denotes time ordering. For this source, derivatives with respect to j yield operator insertions whose
matrix elements determine time ordered correlation functions, including contact terms [58]. We calculate
these derivatives in Appendix C.2.
More generally, F can contain nonlinear functions of h. We require I + F to define an action on the same
reduced phase space as I, including its boundary terms, and with S = T = 0 as constraints. In canonical
coordinates ϕ(t) we write the deformation as F[ϕ] =
∫︁
ft[ϕ(t)] dt, with real valued ft that vanishes outside a
specified range of time. Its dependence on fields across a spatial boundary may be nonlocal.
With no deformation we have SI(0) = ˆ︁1, while adding a constant c to the action multiplies the unitary by
a phase, SI(F + c) = exp(ic/ℏ)SI(F). Changing variables by ϕ(t) ↦→ϕ(t) + s(t), with s vanishing near the
boundary, preserves transition amplitudes. Under this change of variables the deformation F s +∆sI describes
the same time evolution as F. In the presence of an additional deformation N, the time evolution operators
must also compose whenever F acts later than G. Imposing both requirements on the generators [57], we
obtain
F s[ϕ] = F[ϕ + s],
(4.2a)
∆sI = Is −I,
(4.2b)
I + F s + ∆sI = (I + F)s,
(4.2c)
SI(F s + ∆sI) = SI(F),
(4.2d)
SI(F + N)SI(N)−1SI(G + N) = SI(F + G + N).
(4.2e)
Differentiating (4.2d) with respect to s and j yields the Schwinger Dyson equations for time ordered correlation
functions, including terms from varying the insertions [58].
One deformation
F
UI+F
U †
I
Two ordered deformations
Σ
G
F
Figure 13: On the left both open ends lie on the incoming slice. We obtain SI(F) by gluing the cobordism with the source
to an undeformed copy with opposite orientation. On the right G prepares the state arriving at Σ. The later source F acts
on this state, fixing the ordering of the insertions in (4.2e).
Shifts that reach the boundary can also act on its edge modes and charges. In particular, Appendix C.1
keeps track of the resulting corner phases under gluing. Next, for F to the future of G, the causal factorization
in (4.2e) reduces to SI(F)SI(G) = SI(F + G) at N = 0. For a finite sum x = ∑︁
j cjgj of products of these
generators and their adjoints, unitarity bounds ∥x∥u = supπ ∥π(x)∥≤∑︁
j |cj|, where π ranges over unitary
representations satisfying (4.2d) and (4.2e) with the specified boundary phases. Quotienting by the kernel of
this seminorm and completing defines the C∗algebra A.

<!-- PDF Page 26 -->

For an additional deformation F of I + V , time evolution in the interaction picture is described by the
relative S matrix [59],
RV (F) = SI(V )−1SI(V + F).
(4.3)
For admissible deformations this change of reference action preserves both relations (4.2d) and (4.2e), with
inverse obtained by using −V relative to I + V [57]. To use the resulting isomorphism for gravitational
amplitudes we must also identify the boundary states, including their phases.
When we translate the cap, the boundary term in the reduced action of Section 3.4 multiplies the matrix
element ⟨qf|UM|qi⟩by ei(χtf −χti)/ℏ. Under the same identification of boundary data a wavefunction acquires
the phase eiχt/ℏ, so the phases of the incoming ket and outgoing bra cancel out this factor. Taking I0 as the
reference action identifies VM as its deformation,
I0 =
∫︂
pk ˙qk dt, VM = −
∫︂
Hc dt, UM = SI0(VM).
(4.4)
Using the reduced Hamiltonian (3.53b), we thus obtain the Lorentzian path integral
⟨qf|UM|qi⟩=
∫︂q(tf )=qf
q(ti)=qi
Dq Dp exp
[︃i
ℏ
∫︂tf
ti
(︁
pk ˙qk −Hc(q, p, t)
)︁
dt
]︃
.
(4.5)
The Liouville measure Dq Dp includes the canonical pairs at the corner (Appendix D.1), with the midpoint
prescription for Hc implementing Weyl ordering (Appendix C.2).
If the incoming wavefunction is specified on Σ0 and we couple a source F to the null cone, we can leave
Σ1 open. At each outgoing configuration qf, the kernel prepares the wavefunction
ΨΣ1(qf) =
∫︂
Dqi ⟨qf|UI+F |qi⟩ΨΣ0(qi).
(4.6)
Two marked points on Σ1 can have different proper separations in different configurations qf (Figure 14).
Pairing this wavefunction with an outgoing bra then yields the transition amplitude.
Preparing the state
F
S
Σ1
ΨΣ0(qi)
Fields on the open cut
Figure 14: The incoming wavefunction on Σ0 weights the initial configuration qi, and the filled point marks the source F
on the null cone. The same two marked points on Σ1 have different proper separations in configurations qf on the right.
Each qf is an argument of the outgoing wavefunction in (4.6).
4.2
Hilbert space representation
At fixed values of A , a state on the incoming null cone can fluctuate in both graviton polarizations and in
the distribution of area over S. To calculate overlaps between such preparations at finite GN, we choose a
Gaussian wavefunction for their independent canonical pairs. Its expectation values determine the inner
product on the Fock space of graviton and edge mode excitations at fixed area. To include insertions that
change the area we will then extend the state to the full algebra of observables. Since we choose a pure
extension, this algebra generates a type I factor in the resulting representation. Its Hilbert space is the closed

<!-- PDF Page 27 -->

span of the images of the incoming Fock space under unitary insertions, which can prepare superpositions of
different corner areas.
We begin with the unital subalgebra generated by deformations of the incoming data that preserve
corner area and by relative boosts at the corner. Recall that for fixed A a boost of constant rapidity η acts
by eiηA /(8πGNℏ). At this area we expand both radiative polarizations on the incoming null cone and the
independent corner variables on S in a countable basis of canonical pairs (qj, pj), j = 1, 2, . . ..12 To realize
the canonical commutation relations [ˆ︁qj, ˆ︁pj] = iℏˆ︁1 on wavefunctions χj(qj), we represent ˆ︁qj by multiplication
and exp(−iaˆ︁pj/ℏ) by the shift χj(qj) ↦→χj(qj −a). Unitarity requires translations to preserve overlaps, so
intervals of equal length carry equal measure. The measure is therefore proportional to dqj, and we set its
overall constant to one. To construct a basis of incoming states at fixed area, we use excitations of a Gaussian
state for each canonical pair.13 For centers (q0
j , p0
j) and widths ∆qj > 0, normalizing each factor yields
|ΩA ⟩=
∞
⨂︂
j=1
|Ωj⟩, ⟨qj|Ωj⟩=
1
[2π(∆qj)2]1/4 exp
[︄
−(qj −q0
j )2
4(∆qj)2
+ i
ℏp0
j(qj −q0
j )
]︄
.
(4.7)
For a finite set L of mode indices, take ϕj(qj), χj(qj) ∈L2(R, dqj) for j ∈L and |ϕj⟩= |χj⟩= |Ωj⟩otherwise.
Their overlap is
⟨ϕ|χ⟩=
∫︂
R|L|
∏︂
j∈L
[︁
ϕj(qj)∗χj(qj) dqj
]︁
=
∏︂
j∈L
⟨ϕj|χj⟩, |χ⟩=
(︁
⊗
j∈L|χj⟩
)︁
⊗
(︁
⊗
j /∈L|Ωj⟩
)︁
.
(4.8)
We define the Hilbert space KA at fixed corner area by completing the span of these product states in the
norm induced by (4.8). To find an orthonormal basis, we use ˆ︁pj = −iℏ∂qj in (4.7) to obtain annihilation and
creation operators with aj|Ωj⟩= 0 and [aj, a†
k] = δjk,
aj = ˆ︁qj −q0
j
2∆qj
+ i∆qj
ℏ
(ˆ︁pj −p0
j), a†
j = ˆ︁qj −q0
j
2∆qj
−i∆qj
ℏ
(ˆ︁pj −p0
j).
(4.9)
Acting n times with a†
j thus prepares a normalized occupation number state of that mode. These wavefunctions
form the Hermite basis of L2(R, dqj), so we can expand each factor in (4.8) in the states |n⟩j. Multiplying
the expansions for j ∈L, we obtain the coefficient ∏︁
j∈L j⟨nj|χj⟩of the occupation number state |n⟩, with
nj = 0 outside L. The single mode excitations a†
j|ΩA ⟩form an orthonormal basis of the one particle space
ℓ2(N), so grouping the occupation number states by m = ∑︁
j nj identifies KA with the bosonic Fock space
illustrated for two radiative modes in Figure 15
|n⟩=
∏︂
j∈L
(a†
j)nj
√︁
nj! |ΩA ⟩,
(4.10a)
0 ≤
⃦⃦⃦
∑︂
n
cn|n⟩
⃦⃦⃦
2
=
∑︂
n
|cn|2 < ∞,
(4.10b)
KA ≃
∞
⨁︂
m=0
Symm ℓ2(N).
(4.10c)
Even at fixed A , variations of the area element dA couple to the conformal metric in (A.14). Since
dA/(8πGN) is conjugate to a local relative boost angle γ = ΓR −ΓL between null frames (Section 3.6), one
excitation |1, 0, . . .⟩= a†
1|ΩA ⟩can change fluctuations in a graviton polarization and in differences of γ across
S (Figure 16).
To measure |⟨1, 0, . . . |ψ⟩|2 in a normalized state |ψ⟩∈KA , we need the projector |1, 0, . . .⟩⟨1, 0, . . . | to
belong to the algebra of incoming observables. For u, v in a dense subspace of KA , coupling boundary
12The L2 spaces on S and on the interval in v are separable, so products of angular and radial basis functions provide a
countable basis for smearings on the incoming null cone.
13We choose the Gaussian wavefunction in (4.7) because the expectation values (q0
j , p0
j) and widths ∆qj fix all moments of the
reduced canonical variables at finite GN. We count excitations of the incoming radiative and corner data relative to this state.

<!-- PDF Page 28 -->

Two radiative modes
j
k
A
|ΩA ⟩
Null cone Fock space
a†
ja†
k|ΩA ⟩=
j
k
⟨ΩA |ak′aj′a†
ja†
k|ΩA ⟩=
+
j′
k′
j
k
δj′jδk′k
j′
k′
j
k
δj′kδk′j
Figure 15: The two creation operators excite modes j and k on the incoming null cone. In the overlap with a state prepared
in modes j′, k′, each line carries a Kronecker delta between the two mode indices it joins. When both excitations occupy
the same mode the two Wick contractions each contribute one to the squared norm, hence the factor of 1/
√
2! in (4.10a).
sources to functions of the canonical coordinates and momenta yields |u⟩⟨v| as a strong limit of observables
(Appendix C.3). The von Neumann algebra MA generated by the incoming observables at this area is
therefore
MA = B(KA ).
(4.11)
Taking expectation values in |ΩA ⟩thus defines a pure state on the incoming subalgebra.
Every occupation number state in (4.10a) has corner area A . To see how a graviton insertion can change
this area, consider ˆ︁σfR with its smearing specified in the right sided null frame at S, as in Section 5.2. Holding
ℓL fixed, a uniform boost of this frame sends σAB(u) to eησAB(eηu) in the source deformation F entering
the relative S matrix SI(F) = U †
I UI+F , where u is the affine parameter from S.
Let a be a product of relative S matrices and their adjoints. Conjugating a by eiη ˆ︁
A /(8πGNℏ) produces the
boosted insertion αη(a). For boundary states |i⟩, |j⟩of corner areas Ai, Aj, respectively, the phase of the
matrix element fixes the change in area when the insertion on |i⟩has definite boost frequency k,
⟨j|αη(a)|i⟩= eiη(Aj−Ai)/(8πGNℏ)⟨j|a|i⟩,
(4.12a)
ˆ︂
A a|i⟩= (Ai + 8πGNℏk) a|i⟩.
(4.12b)
To select an interval J of final areas, choose smooth, compactly supported Fourier transforms bounded
between zero and one such that
˜︁gm(k) =
∫︂
R
gm(η) exp(ikη) dη −−−−→
m→∞1J(Ai + 8πGNℏk).
(4.13)
By the spectral theorem the following limit holds in norm even for a continuous distribution of area,
∫︂
R
gm(η)αη(a)|i⟩dη = ˜︁gm
(︄ˆ︂
A −Ai
8πGNℏ
)︄
a|i⟩−−−−→
m→∞1J( ˆ︂
A ) a|i⟩.
(4.14)
For an incoming occupation number state |n⟩, equation (4.14) selects the component of a|n⟩with final
area in J. Summing over disjoint intervals that cover the spectrum recovers the Fock space inner product
since a†a = ˆ︁1,
∑︂
J
⟨m|a†1J( ˆ︂
A )a|n⟩= δmn.
(4.15)
The states a|n⟩thus form an orthonormal basis of aKA , with creation operators aa†
ja† acting on a|ΩA ⟩. A
state with definite occupation numbers in this basis can have components across several areas.
To superpose preparations made with different unitary insertions a, b, we also need their mutual overlap,
which enters the norm of the superposition. The Gaussian state fixes this overlap whenever a†b belongs
to the incoming subalgebra generated by relative boosts at S and deformations of the incoming data that

<!-- PDF Page 29 -->

|ΩA ⟩
S
Hp
Σ0
a†
1
γ
|1, 0, . . .⟩
∪Σ
⟨1, 0, . . . |
|ψ⟩
Figure 16: On the left we prepare a Gaussian state at fixed corner area. The middle null cone shows what an excitation by
a†
1 might look like. Its graviton component shears the blue area element, while its edge mode component is a fluctuation of
the relative boost angle γ between the null frames at S. On the right we glue the reflected excitation to a normalized |ψ⟩
along Σ. Their squared overlap is the probability p = |⟨1, 0, . . . |ψ⟩|2.
preserve corner area. For general insertions, b can take the preparation to a different area and a† can bring it
back. Evaluating overlaps for products outside the incoming subalgebra requires a state on A. By (4.11) the
Gaussian wavefunction defines a pure state on the incoming subalgebra, so we can choose a pure state ω on
A with ω(c) = ⟨ΩA |c|ΩA ⟩for every c in that subalgebra [60]. We use one such ω throughout. Two boundary
preparations a, b ∈A then have GNS inner product [32]
⟨a|b⟩ω = ω(a†b).
(4.16)
We obtain the GNS Hilbert space Hω by identifying preparations whose difference has zero norm in (4.16)
and completing in this inner product. Each a ∈A acts by left multiplication, πω(a)|b⟩= |ab⟩. For incoming
a, the map a|ΩA ⟩↦→|a⟩preserves inner products by (4.16) and embeds KA in Hω. Taking a = 1 identifies
|ΩA ⟩with the vector |1⟩prepared with no insertion. Since |a⟩= πω(a)|ΩA ⟩and products of the source
unitaries and their adjoints span a dense subalgebra, Hω is the closed span of the spaces πω(a)KA as a ranges
over these products. In particular, Hω is infinite dimensional before we restrict the clock readings. Moreover,
ω is pure, so the algebra acts irreducibly and
πω(A)′′ = B(Hω).
(4.17)
The von Neumann algebra generated in this representation is therefore a type I factor. For states prepared by
cobordisms, gluing one to the reflection of the other computes their overlap in (4.16), with reflection acting
as the adjoint.
To time evolve |b⟩between two caps, we insert the real valued deformation VM = −
∫︁tf
ti Hc dt of I0. When
I0 + VM defines an action on the same reduced phase space as I0, with associated boundary terms and
constraints S = T = 0, UM = SI0(VM) is a unitary in A. Using (4.16) to evaluate the norm of UMb, we find
⃦⃦|UMb⟩
⃦⃦2
ω = ω(b†U †
MUMb) = ω(b†b).
(4.18)
Multiplication by UM therefore preserves null states and extends by continuity to Hω, with inverse multiplication
by U †
M. This establishes exact unitary time evolution under a finite displacement of the cap in each
GNS representation (Figure 17). In particular, the states UM|n⟩form an orthonormal basis of UMKA on
the final cap.
In any GNS representation we can therefore use (4.16) to evaluate the overlap of |UMb⟩with an outgoing
state |a⟩and, by the Born rule, the probability of an outcome 0 ≤ˆ︁E ≤ˆ︁1,
⟨a|UM|b⟩= ω(a†UMb),
(4.19a)
p( ˆ︁E | M , b) = ω(b†U †
M ˆ︁EUMb),
(4.19b)
where ω(b†b) = 1. Interference between states and the sum over intermediate states therefore use one and the
same inner product. Moreover, inserting a complete basis of states at each intermediate cap yields (4.5), as
in Section 4.4.
For boundary states sharply peaked about smooth classical data, ⟨ˆ︁gab⟩→g0 ab as ℏ→0, with Gab[g0] +
Λg0 ab = 0 (Section 6). Gluing joins these solutions across successive caps (Figure 19), so in this limit a clock
measures proper time along its worldline in the resulting spacetime.

<!-- PDF Page 30 -->

|b⟩
UM
+
+ · · ·
UM|b⟩
u = 0
u0
uσ
Figure 17: After gluing M to |b⟩, the outgoing state UM|b⟩can be a superposition of different gravitational clock readings.
With the initial area element and expansion held fixed, the shear free null generator (blue) reaches S at u0 and the sheared
null generator (red) reaches the same corner area element at uσ > u0 by (3.27).
4.3
Quantization of boundary observables
When holding fixed the corner area A , we find that a sheared null cone takes a larger clock reading to reach S
than a shear free one with the same initial area element and expansion. Hence, given the quantum state will
generically be a superposition over gravitons, an upper limit on the reading restricts the set of graviton states
that we can prepare. For the classical relation (3.27) to bound the spectrum of ˆ︂
A , the shear contribution
ˆ︁Ξy(v) must remain nonnegative as an operator.
To quantize Ξy(v) in (3.26c), we express (∂s¯q)AB and ∂s¯qAB in canonical variables ϕI before choosing
an ordering for their product. For real valued smearings λ, λ′ with symplectic pairing λIJIJλ′
J, the inverse
reduced symplectic form JIJ fixes the Weyl relations,
D(λ) = eiλI ˆ︁ϕI, D(λ)D(λ′) = e−iℏλIJIJλ′
J/2D(λ + λ′).
(4.20)
Derivatives of D(λ) at λ = 0 along smooth smearings yield symmetrized products of the corresponding field
operators on their common domain in KA [61]. For a function f of the boundary fields, we express f ◦ιt in
canonical variables and use Weyl ordering wherever the smeared products are defined. Since CA ◦ιt = 0, the
tetrad, metric and volume form in each insertion refer to the same solution h = ιt(ϕ).
To express the shear term in ˆ︁Ξy(v) as a sum of squares, we write the conformal metric in terms of two
independent components z1, z2 and evaluate the metric on two variations,
¯qAB =
(︄
ez1
ez1z2
ez1z2
e−z1 + ez1(z2)2
)︄
,
(4.21a)
gαβδzαδ′zβ = 1
2 ¯qAC ¯qBDδ¯qAB δ′¯qCD,
(4.21b)
(gαβ) = diag(1, exp(2z1)).
(4.21c)
Defining ˆ︁z1 = Q(z1), ˆ︁z2 = Q(z2) we find that
ˆ︁Ξy(v) = 1
4
∫︂v
ϵ
s
[︂
(∂sˆ︁z1)†∂sˆ︁z1 + (∂sˆ︁z2)†e2ˆ︁z1∂sˆ︁z2]︂
ds,
(4.22)
which is nonnegative since e2ˆ︁z1 is positive.

<!-- PDF Page 31 -->

To average the clock in (3.27) over generators, we must also account for how the area of S is distributed
among them. At fixed A , a real valued function fS on S specifies dA = ϱ2
Sϵ0 through
ϱS(y)2 =
A exp(fS(y))
∫︁
S exp(fS(y′))ϵ0(y′).
(4.23)
With ˆ︂
A = A ˆ︁1 and ˆ︁fS(y) = Q(fS(y)), we use the normalization
ˆ︁wy =
[︃∫︂
S
e
ˆ︁
fS(y′)ϵ0(y′)
]︃−1/2
e
ˆ︁
fS(y)
[︃∫︂
S
e
ˆ︁
fS(y′)ϵ0(y′)
]︃−1/2
,
(4.24a)
ˆ︁ϱS(y) =
√
A ˆ︁w1/2
y
,
∫︂
S
ˆ︁wyϵ0 = ˆ︁1.
(4.24b)
Thus the density integrates to the fixed corner area,
∫︂
S
ˆ︁ϱS(y)2ϵ0 = A ˆ︁1.
(4.25)
Using the same angular average as in the classical expression, the clock operator takes the form
ˆ︁a =
∫︂
S
ˆ︁ϱS(y)ϵ0, ˆ︁¯u∗= ˆ︁a−1/2
[︃∫︂
S
ϵ0(y)
∫︂1
ϵ
dv ˆ︁ϱS(y)e
ˆ︁Ξy(v)ˆ︁ϱS(y)
]︃
ˆ︁a−1/2.
(4.26)
Each factor in (4.26) acts within KA , so the clock preserves the corner area on incoming wavefunctions.
Inverse powers of ˆ︁a act on its positive spectral support, so with the ordering in (4.26), the clock is defined by
the closed quadratic form [62, Chapter VI, Section 2]14
⃦⃦⃦ˆ︁¯u
1/2
∗
|ψ⟩
⃦⃦⃦
2
=
∫︂
S
ϵ0(y)
∫︂1
ϵ
dv
⃦⃦⃦e
ˆ︁Ξy(v)/2ˆ︁ϱS(y)ˆ︁a−1/2|ψ⟩
⃦⃦⃦
2
.
(4.27)
To insert an observable in an amplitude, we turn on j and vary H, ιt and χt as in (3.53b). For a fixed
smearing function with coefficient j, we define for r ≥1 the operator ˆ︁
Or = −∂r
j ˆ︁H[j]
⃓⃓
j=0. Hence, denoting by
Uj time evolution with ˆ︁H[j], expanding in j yields
∂2
j (U †
0Uj)
⃓⃓⃓
j=0 = i
ℏ
∫︂
dt ˆ︁
O2,I(t) −2
ℏ2
∫︂
t>s
dt ds ˆ︁
O1,I(t) ˆ︁
O1,I(s).
(4.28)
The subscript I denotes the interaction picture of ˆ︁H = Q(Hc[0]). Varying a time ordered product with respect
to j or to the metric can in general produce contact terms [58,63], and in fact ˆ︁
O2 is the contribution from
varying j twice at the same time.15
4.4
Finiteness of transition amplitudes
An amplitude obtained by varying a source as in (4.28) must be independent of how we subdivide the
cobordism. Introducing a spacelike cut requires us to sum over intermediate states, which can contain
gravitons of arbitrarily short wavelength even when we fix the incoming and outgoing states. To see why this
sum converges absolutely at finite GN, we first determine which states we can prepare on the cut by joining
neighboring subregions.
To join two neighboring subregions in space, the entangling product matches their fields at S and identifies
states related by a simultaneous change of frame [12,64]. Let Jt map the matched states at time t to states
on the union. For two subregions prepared at fixed corner areas A+ and A−, the charges for a simultaneous
uniform boost at S cancel only when A+ = A−. In the occupation number bases of Section 4.2, Jt joins

<!-- PDF Page 32 -->

S
|ψ⟩
Jt
+
+ · · ·
Jt|ψ⟩
Figure 18: Different spatial metrics in the interior can satisfy the same matching conditions at S. We form Jt|ψ⟩by joining
each pair with its amplitude in |ψ⟩. At fixed proper width w and induced metrics on both faces, larger intermediate areas
make the second collar enclose more volume.
superpositions of |n⟩+ ⊗|m⟩−that match the fields in (3.62) and are invariant under simultaneous surface
symmetries at S (Figure 18).
To compose amplitudes in time, we now fix a spacelike cut Σ and match the fields induced on the future
cap of M1 to those on the past cap of M2 as in (3.29) (Figure 19).16 Because the two caps have opposite
orientations, their terms in the action cancel. The action deformations thus add, and causal factorization (4.2e)
yields UM2◦ΣM1 = UM2UM1. By unitarity (4.18), the adjoints cancel the two time evolutions upon closing
the cut, inserting the identity (Figure 28a). Resolving this identity in an orthonormal basis |eα⟩on Σ yields
⟨ϕ|UM2UM1|ψ⟩=
∑︂
α
⟨ϕ|UM2|eα⟩⟨eα|UM1|ψ⟩.
(4.29)
M
Σ0
Σ1
M1
M2
Σ0
Σ1
Σ2
M
Σ0
Σ2
Figure 19: The outgoing cap Σ1 on the left becomes an intermediate cut when we glue M2 to M1 by matching hΣ1 on
their oppositely oriented caps (center). To obtain the amplitude for M2 ◦Σ1 M1 on the right, we therefore sum over states
on Σ1 (dashed ellipse) in the composition law (4.29), holding fixed the incoming state on Σ0, the outgoing state on Σ2 and
the state on the rest of the boundary.
The two factors in each summand of (4.29) are components of U †
M2|ϕ⟩and UM1|ψ⟩in the same basis on
Σ. Since time evolution preserves their norms, the Cauchy Schwarz inequality implies
∑︂
α
⃓⃓⟨ϕ|UM2|eα⟩⟨eα|UM1|ψ⟩
⃓⃓≤
√︁
⟨ϕ|ϕ⟩⟨ψ|ψ⟩.
(4.30)
Thus the resolution of identity in (4.29) converges absolutely in the amplitude, even when Σ admits infinitely
many independent states. Changing variables or boundary frame on Σ acts by Vji(t) on the incoming factor
and by Vji(t)−1 on the outgoing factor, including the phases from the boundary action (3.53a). These
unitaries cancel in the sum, as shown in Appendix C.1.
14In Appendix C.2 we argue that (4.27) is finite on a dense set of wavefunctions, as required for it to define a self adjoint
clock operator on KA .
15For deformations of I0 with bounded generators on KA , we obtain both terms in (4.28) by differentiating the time ordered
exponential of Appendix C.2 twice with respect to j. For polynomial interactions we evaluate these derivatives order by order
with ˆ︁
H = Q(Hc), keeping the same smearings in products and contractions.
16For two covers of the same solution (3.31), the change of variables on Σ preserves the amplitude (Appendix C.1).

<!-- PDF Page 33 -->

For several cuts, let Pj project onto the states included on cap j, and let Uj denote time evolution between
consecutive caps. Restoring the omitted states from the incoming cap onwards, we find that the state reaching
cut j is Uj · · · U1|ψ⟩. Only its component orthogonal to the range of Pj is missing there, and none of the
remaining unitary operators or projections can increase the norm of this component. Thus
⃓⃓⟨ϕ|(Um · · · U1 −UmPm−1Um−1 · · · P1U1)|ψ⟩
⃓⃓≤
√︁
⟨ϕ|ϕ⟩
m−1
∑︂
j=1
∥(ˆ︁1 −Pj)Uj · · · U1|ψ⟩∥.
(4.31)
On each cut, ∥(ˆ︁1 −Pj)Uj · · · U1|ψ⟩∥→0 as we include the remaining states, independently of the sums on
the other cuts. Restoring all intermediate states therefore recovers the amplitude between |ψ⟩on the initial
cap and |ϕ⟩on the final cap for any finite subdivision.
The sum over intermediate states in (4.30) converges at finite GN even when we include gravitons
of arbitrarily short wavelength. We would like to understand how summing over those wavelengths can
nevertheless yield a UV divergence when we calculate an amplitude order by order in GN. A familiar example
is 2 →2 graviton scattering about Minkowski spacetime in four dimensional pure gravity, where the on shell
amplitude at two loops requires a counterterm cubic in the Riemann tensor [1].
Even when the external momenta are small, a virtual pair can carry large and nearly opposite momenta.
With a fixed UV cutoff, the magnitude p of either graviton’s momentum stays bounded, so GNp2/ℏtends
uniformly to zero as GN →0. Removing the cutoff at fixed GN takes the integrals through p ∼ℏ/ℓP , where
the same parameter is of order unity. To see explicitly what exchanging these limits does to an amplitude,
we consider a connected two point function on a single incoming null cone (Figure 20). The first insertion
creates a graviton pair from the incoming Gaussian state. By choosing the phase with which the second
insertion annihilates the pair, we can calculate its contribution at each radial wavelength and perform the
sum at finite GN.
(a†
k)2
e−2ik/s a 2
k
S
∂Σ0
Figure 20: The two quadratic insertions on the incoming null cone create and annihilate a graviton pair in radial mode k.
Advancing the annihilation source by 1/(sω1) multiplies each graviton by e−ik/s, yielding the pair phase e−2ik/s.
At fixed corner area A , we select one polarization and one real valued angular harmonic. We expand its
profile along the null generators in radial modes as in Appendix D.3, so that increasing the mode number
k shortens the wavelength at fixed angular momentum. For the dimensionless canonical coordinates qk we
choose the Gaussian wavefunction (4.7) with q0
k = p0
k = 0, and write s = A /(4GNℏ). The variance has
the short wavelength dependence of the squared amplitude of one graviton. After subtracting its Gaussian
expectation value, the quadratic insertion creates a pair in mode k with amplitude
√
2(∆qk)2 by (4.9).
A Fourier mode proportional to exp(−ikω1u), where ω1 is the fundamental radial frequency, acquires the
phase exp(−ik/s) when we advance the affine parameter u by 1/(sω1). We choose this relative phase for
radial mode k at the second insertion by rotating the modes with a boundary unitary. The variance, the
quadratic insertion and this unitary are, respectively,
(∆qk)2 =
1
2sk ,
N
∑︂
k=1
ˆ︁q 2
k , exp[−(i/s)
N
∑︂
k=1
k a†
kak].
(4.32)

<!-- PDF Page 34 -->

At the annihilation insertion the two phases multiply, yielding exp(−2ik/s) for either Wick contraction
(Figure 21). Summing the connected overlap over modes, we obtain
lim
N→∞
N
∑︂
j,k=1
⟨︁
(eija†
jaj/s ˆ︁q 2
j e−ija†
jaj/s) ˆ︁q 2
k
⟩︁
c = lim
N→∞2
N
∑︂
k=1
(∆qk)4e−2ik/s = Li2(e−2i/s)
2s2
.
(4.33)
e−ik/s
e−ik/s
j
k
j
k
+ j
k
j
k
= 2 δjk(∆qk)4e−2ik/s
Figure 21: Each line carries δjk(∆qk)2e−ik/s, so the two connected Wick contractions have equal weight.
This sum converges absolutely for every s > 0.17
At fixed A each variance 1/(2sk) is of order GN. To obtain the cubic term before taking N →∞, we expand
the phase on one line (Figure 22),
G3
N
3!
∂3
∂G3
N
[︄
1
2s2
N
∑︂
k=1
e−2ik/s
k2
]︄⃓⃓⃓⃓⃓
GN=0
= −i
s3
N
∑︂
k=1
1
k = −i
s3
[︁
log N + O(1)
]︁
.
(4.34)
2
⎛

⎝
−ik/s
1
k
k
k
k
+
−ik/s
1
k
k
k
k
⎞

⎠= −i
s3k
Figure 22: Expanding either graviton’s phase at the annihilation insertion yields the linear term −ik/s on the marked line,
with an overall factor of two from the connected Wick contractions in Figure 21.
As GN →0, the phase shift tends to zero for each fixed radial mode, while a pair with k ∼s still
accumulates a phase of order unity. Summing before expanding converts the log N divergence in (4.34) into
the finite term −i log s/s3 in (4.33). The sum over graviton pairs of arbitrarily short wavelength thus defines
a finite amplitude at every positive GN, even though its third derivative diverges as GN →0+.
5
Hilbert space of a causal diamond and black hole entropy
In Section 4 we constructed the Hilbert space Hω on the incoming null cone, allowing both the corner
area and the reading of the gravitational clock to fluctuate. To determine how many orthogonal states we
can prepare in a causal diamond D of given maximum size, we restrict the clock readings as we did in JT
gravity (Section 2.2). There we bounded the proper width by projecting onto all readings up to ℓ(D) at once,
preserving coherence among them. Even with the dilaton fixed at both corners and the matter field in the
same state, varying only the phase of the clock wavefunction yielded infinitely many orthogonal states with
identical clock probabilities.
In four dimensions shear changes the affine parameter at which a null generator reaches a given area
element at S, so an upper limit on the reading of the gravitational clock (4.27) also restricts the graviton
states we can prepare at fixed corner area. Indeed, semiclassically the covariant entropy bound [66] suggests
that the corner area limits the number of orthogonal states this projection admits.
17The corner area enters both the amplitude for pair creation and the phase we choose for pair annihilation. To interpret this,
we can compare with the overlap for a pair of excitations on a closed string. In high energy scattering off a stack of D-branes,
the variation of their gravitational field across the string couples to the squared transverse displacement from its center of mass,
averaged along the string. For a given transverse direction and mode number n, this operator has matrix element −α′/n between
the vacuum and the state with one excitation in each of the left and right moving modes [65].
If we annihilate the pair a worldsheet time τ later, summing over n yields (α′)2 Li2(e−2iτ ). Just as the string tension sets the
size of a transverse fluctuation, the corner area density that generates boosts normalizes metric perturbations on the null cone.
In our Gaussian state the variance (∆qk)2 = 1/(2sk) scales with the ratio of Planck area to corner area, yielding the prefactor
1/(2s2) for the two insertions. Given fixed corner data, perturbing a shear free null cone increases the clock reading at quadratic
order in the shear, so one graviton in the fundamental radial mode increases the expected reading by a fraction of order 1/s. For
a mode spanning the null cone, this motivates the affine shift 1/(sω1) in our boundary source, with 1/s playing the role of τ.

<!-- PDF Page 35 -->

To show that this number is finite, we measure a relative boost at S by inserting a graviton operator on
each side of the corner. Closing the cut at S inserts the identity as in (4.29), so the sum over intermediate
states reproduces the unnormalized amplitude for the same preparation and insertions on the uncut causal
diamond. By comparing the change under the boost in the cut and uncut amplitudes, we show that the
Hilbert space of the causal diamond is finite dimensional and hence that its area operator has a discrete
spectrum. We use the distinct outcomes of an area measurement in this causal diamond to then also bound
the number of states in a finite interval of energy at a reflecting AdS boundary. When the corner is a
marginally trapped surface, the trace over the allowed interior states yields the Bekenstein Hawking entropy
and, for a large Schwarzschild black hole, its logarithmic correction.
5.1
Existence of states in a causal diamond
To prepare a state of a macroscopic causal diamond, we need an incoming wavefunction with nonzero probability
for an allowed clock reading. We estimate this probability at finite GN in the Gaussian wavefunction (4.7)
centered on a spherically symmetric incoming null cone of corner area A = 4πb2, with b ≫ℓP . On this null
cone the shear vanishes and ϱS(y) = b on every null generator, so the classical clock reads (1 −ϵ)b. Although
both graviton polarizations and the distribution of area over S fluctuate in |ΩA ⟩, the clock preserves total
area and we can project this state within KA .
On Hω the projection onto readings at most ℓ(D) of the clock operator (4.27) selects the Hilbert space of
the causal diamond,
HD = PDHω,
(5.1)
PD = 1[0,ℓ(D)](ˆ︁¯u∗).
(5.2)
Since ˆ︁¯u∗commutes with ˆ︂
A , selecting this range of clock readings preserves any specified interval of corner
areas. If an ideal observation of the clock in a normalized state |ψ⟩∈HD yields ¯u∗∈I, the conditional
probability that a subsequent observation finds the corner area A in J is
Pr
ψ (A ∈J | ¯u∗∈I) = ∥1J( ˆ︂
A )1I(ˆ︁¯u∗)|ψ⟩∥2
∥1I(ˆ︁¯u∗)|ψ⟩∥2
,
(5.3)
whenever the denominator is nonzero. Thus a reading of the gravitational clock ˆ︁¯u∗can condition a measurement
of the area operator ˆ︂
A even when neither observable has a sharp value in |ψ⟩.
But before we can condition a measurement of the area operator on the clock operator as in (5.3), we
need an allowed reading of ˆ︁¯u∗to occur with nonzero probability in |ΩA ⟩. Gravitons enter the clock operator
through exp(ˆ︁Ξy(v)) in (4.26), so ⟨ΩA |ˆ︁¯u∗|ΩA ⟩can diverge even when very long time delays carry little
probability. To bound the probability of a reading above ℓ(D), we seek a state |Ψ⟩close to |ΩA ⟩in norm for
which ⟨Ψ|ˆ︁¯u∗|Ψ⟩< ∞. To that aim, by the triangle inequality, we have as a starting point
⟨ΩA |(ˆ︁1 −PD)|ΩA ⟩≤
[︁
∥(ˆ︁1 −PD)|Ψ⟩∥+ ∥|ΩA ⟩−|Ψ⟩∥
]︁2.
(5.4)
To construct this state we first bound the exponential in (4.26) by replacing ˆ︁Ξy(v) with min(ˆ︁Ξy(v), Ξ∗).
The resulting clock operator ˆ︁¯u∗(Ξ∗) is positive and self adjoint (C.11). We then solve for an unnormalized
wavefunction |Ψ⟩that minimizes the functional
∥|Ψ⟩−|ΩA ⟩∥2 + ⟨Ψ|ˆ︁¯u∗(Ξ∗)|Ψ⟩
L
,
(5.5)
where 1/L > 0 is the Lagrange multiplier for ⟨ˆ︁¯u∗⟩. At each reading u the second term weights |⟨u|Ψ⟩|2 by
u/L, so varying ⟨Ψ|u⟩yields (1 + u/L)⟨u|Ψ⟩= ⟨u|ΩA ⟩(C.12). At fixed L this wavefunction converges in
norm as we remove the focusing cutoff (C.13),
|ΨL⟩=
lim
Ξ∗→∞
L
L + ˆ︁¯u∗(Ξ∗)|ΩA ⟩.
(5.6)

<!-- PDF Page 36 -->

Moreover, at fixed Ξ∗and finite u, ⟨u|Ψ⟩tends to ⟨u|ΩA ⟩as L grows. To bound the distance from |ΨL⟩to
|ΩA ⟩, we then integrate [u/(L+u)]2 ≤u/(L+u) over the clock readings in |ΩA ⟩before taking Ξ∗→∞(C.14),
∥|ΩA ⟩−|ΨL⟩∥2 ≤1 −⟨ΩA |ΨL⟩=
lim
Ξ∗→∞
⟨︃
ˆ︁¯u∗(Ξ∗)
L + ˆ︁¯u∗(Ξ∗)
⟩︃
ΩA
.
(5.7)
At zeroth order in the Weyl product (C.9), we evaluate the fraction in (5.7) with the full nonlinear
classical clock ¯u∗(q, p) at fixed GN, where (q, p) are the reduced canonical pairs on the incoming null cone.
As before, we use v = ϱ/ϱS as a coordinate in (3.26) when the area element increases along each incoming
null generator from ∂Σ0 to S, so that ∂uϱ > 0 throughout. Then, at fixed angular and radial resolution, the
focusing integral (3.26c) is finite for a conformal metric smooth in v, hence averaging the clock readings over
S as in (3.28) yields
¯u∗≤max
y∈S u∗(y) ≤(1 −ϵ) max
y∈S
[︁
ϱS(y)eΞy(1)]︁
< ∞.
(5.8)
In order to obtain 1 −⟨ΩA |ΨL⟩in (5.7), we now average over the incoming state. The Weyl ordering
in (4.20) represents each Fourier mode of f(q, p) by the displacement operator D(λ), so the measure with which
we perform the average is the inverse Fourier transform of ⟨ΩA |D(λ)|ΩA ⟩, namely the Wigner function [61].
At zeroth order in ℏthe Weyl product is ordinary multiplication, so the fraction removed at each clock
reading in (5.6) fixes the leading term f0,
⟨Q(f)⟩ΩA =
∫︂
dq dp WΩA (q, p) f(q, p), f0 =
¯u∗
L + ¯u∗
.
(5.9)
For each finite clock reading in (5.8), f0 tends to zero as L grows. Since 0 ≤f0 ≤1, its integral against
the positive, normalized Wigner function (C.15a) of the Gaussian state (4.7) also tends to zero, even if
⟨¯u∗⟩= ∞(C.15b).
Using the full nonlinear classical clock at fixed GN, we have thus shown at zeroth order in ℏthat
⟨ΩA |ΨL⟩→1 as L →∞. To see whether each higher order correction vanishes in the same limit, we
determine f from the inverse in (5.7) at finite Ξ∗,
Q(f) =
ˆ︁¯u∗(Ξ∗)
L + ˆ︁¯u∗(Ξ∗), (L + ˆ︁¯u∗(Ξ∗)) Q(f) = ˆ︁¯u∗(Ξ∗).
(5.10)
With the clock operator at its classical order in (5.10), f still depends on ℏthrough the Weyl product (C.9).
Since f0 in (5.9) depends only on ¯u∗, we have
(L + ¯u∗) ⋆f = ¯u∗,
(5.11a)
{L + ¯u∗, f0} = 0.
(5.11b)
With ϕ = (q, p) and JIJ = {ϕI, ϕJ} as in (4.20), expanding (5.11a) to first nonvanishing order thus yields
f −f0 = −
Lℏ2
8(L + ¯u∗)JIJJKM
∂2¯u∗
∂ϕI∂ϕK
∂2
∂ϕJ∂ϕM
(︃
1
L + ¯u∗
)︃
+ O(ℏ3).
(5.12)
Thus far we have computed the first correction to f from the Weyl product at fixed (q, p) in (5.12). To
now obtain the overlap in (5.7), we use (5.9) to average f over fluctuations of the incoming Gaussian state
about the spherical data ϕ0 = (q0, p0). For ∆ˆ︁ϕI = ˆ︁ϕI −ϕI
0, holding GN, b and (∆qj)2/ℏfixed in (4.7) yields
the propagator
ΣIJ = 1
2⟨{∆ˆ︁ϕI, ∆ˆ︁ϕJ}⟩ΩA = O(ℏ).
(5.13)
The classical term f0 therefore already contributes to the overlap at order ℏthrough the single Wick
contraction in Figure 23,
ΣIJ
2
∂2
∂ϕI∂ϕJ
(︃
¯u∗
L + ¯u∗
)︃⃓⃓⃓⃓
ϕ0
=
LΣIJ
2(L + ¯u∗)2
(︃∂2¯u∗
∂ϕI∂ϕJ −
2
L + ¯u∗
∂¯u∗
∂ϕI
∂¯u∗
∂ϕJ
)︃⃓⃓⃓⃓
ϕ0
.
(5.14)

<!-- PDF Page 37 -->

1
2ΣIJ∂I∂J
(︃
¯u∗
L + ¯u∗
)︃
=
L
2(L + ¯u∗)2
−
L
(L + ¯u∗)3
ΣIJ
Figure 23: Each blue line represents the propagator ΣIJ of canonical fluctuations in the incoming state.
A simple calculation shows that the contraction in (5.14) is O(L−1). For the full clock, expanding (5.10)
with ˆ︁ϱS and eˆ︁Ξy ordered as in (4.26) yields the same suppression for every fixed derivative of each coefficient of
f at ϕ0 (C.15d). Since each Wick contraction supplies one power of ℏ, only finitely many of these derivatives
enter the coefficient of ℏn in 1 −⟨ΩA |ΨL⟩. This coefficient is therefore O(L−1) for every n (C.15e).
Of course, derivatives at ϕ0 suffice order by order, but at finite ℏthe desired overlap also depends on the
probability of time delays in the incoming state itself. Given that a reading u ≥L removes at least half its
weight |⟨u|ΩA ⟩|2 from the overlap, since u/(L + u) ≥1/2 in (5.7), we must estimate the probability of clock
readings of order L or larger as L →∞, after first taking Ξ∗→∞at fixed L.
To estimate this probability we begin with clock readings that can be large even when Ξy(v) = 0 along every
null generator. At fixed A , concentrating the corner area density ϱS(y)2 on a small part of S decreases the
denominator of the angular average in (3.28) and increases the clock reading. In the clock operator (4.26) this
denominator is the positive operator ˆ︁a. At Ξ∗= 0 we have emin(ˆ︁Ξy(v),Ξ∗) = ˆ︁1, so the area normalization (4.25)
fixes the clock at finite ℏ. Bounding the same exponential at finite Ξ∗then yields
ˆ︁¯u∗(0) = (1 −ϵ)A ˆ︁a−1, ˆ︁¯u∗(Ξ∗) ≤eΞ∗ˆ︁¯u∗(0).
(5.15)
In (5.15) we choose Ξ∗= 1
2 log(L/b) so that the cutoff grows with L while Le−Ξ∗=
√
bL suppresses the
corner contribution (C.16a).
Taking Ξ∗→∞at this same L can increase a classical reading only if the focusing along some null
generator exceeds the chosen cutoff. Since u/(L + u) ≤1, we estimate the further loss of overlap by the
probability of this event, using both polarizations of the full conformal metric to evaluate Ξy(1) (C.16b),
1 −⟨ΩA |ΨL⟩≲
⟨︃
(1 −ϵ)A
(1 −ϵ)A +
√
bLˆ︁a
⟩︃
ΩA
+
∫︂
dq dp WΩA (q, p), L > b,
(5.16)
where we integrate over (q, p) with Ξy(1) >
1
2 log(L/b) for some y ∈S.
At fixed A > 0, the corner
term in (5.16) tends to zero because its denominator grows with L for every a > 0 and a = 0 has zero
probability (C.16a). On each smooth incoming null cone the focusing is bounded over S, so the probability
of exceeding the growing cutoff also tends to zero (C.16d). Together with (5.7), this provides strong evidence
at finite GN and ℏthat ∥|ΨL⟩−|ΩA ⟩∥→0 as L →∞.18
We can now combine this estimate of the distance to |ΩA ⟩with a bound on readings above ℓ(D) in |ΨL⟩,
as in (5.4). The weight u[L/(L + u)]2 in Figure 24 is at most L/4 (C.14), which bounds this probability at
finite GN and ℏ,
⃦⃦(ˆ︁1 −PD)|ΨL⟩
⃦⃦2 ≤⟨ΨL|ˆ︁¯u∗|ΨL⟩
ℓ(D)
≤
L
4ℓ(D).
(5.17)
⟨ΨL|ˆ︁¯u∗|ΨL⟩=
L
L + u
u
L
L + u
|ΩA ⟩
⟨ΩA |
⟨u′|u⟩
Figure 24: The green line represents the propagator ⟨u′|u⟩in the clock basis, so the same reading u passes through all
three insertions.
18Integrating (C.16c) against WΩA bounds the change in the classical expectation value of ¯u∗/(L + ¯u∗) as Ξ∗increases
from 1
2 log(L/b) to infinity at fixed L. Using it to estimate the increase of the exact matrix element (5.7) is a heuristic for the
noncommuting operators in (4.26).

<!-- PDF Page 38 -->

Combining (5.4) and (5.17) for |Ψ⟩= |ΨL⟩, we thus obtain
∥(ˆ︁1 −PD)|ΩA ⟩∥≤∥|ΩA ⟩−|ΨL⟩∥+ 1
2
√︄
L
ℓ(D).
(5.18)
We first choose L large to suppress the first term in (5.18), then raise ℓ(D) at that same L to suppress the
second, and thus argue that at fixed b
lim
ℓ(D)→∞
⃦⃦PD|ΩA ⟩
⃦⃦2 = 1.
(5.19)
The limit in (5.19) implies that the incoming wavefunction has nonzero projection for some finite maximum
reading ℓ(D). Normalizing this projection prepares |ψ⟩. Since PD commutes with ˆ︂
A , |ψ⟩has the same corner
area A as the incoming Gaussian state.19
At fixed A , acting on |ψ⟩can excite either radiative polarization or change the area element on S. Since
|ψ⟩̸= 0, insertions from the full algebra generate a dense subspace of Hω by the argument leading to (4.17).
Projecting these preparations onto the allowed clock readings yields
|ψ⟩=
PD|ΩA ⟩
∥PD|ΩA ⟩∥, {PDπω(X)|ψ⟩: X ∈A} = PDHω = HD.
(5.20)
The first projection prepares |ψ⟩. We apply PD again only after the last insertion in X (Figure 25), so
between successive insertions the state can range over Hω as in (C.21). By (4.17), PDπω(A)′′PD = B(HD)
on the allowed states. In particular, every interval of area with nonzero spectral projection in this space can
occur in a preparation from |ψ⟩. In Section 5.2 we identify a graviton insertion that connects two distinct
allowed areas.20
PD
PD
X
|ΩA ⟩
⟨v|
∑︁
v
X
X†
PD
⃦⃦PDX|ψ⟩
⃦⃦2
Figure 25: On the left the first clock projection prepares |ψ⟩from the Gaussian state, and the second selects allowed
readings after the insertion X. Summing the squared amplitudes over outgoing states |v⟩glues the preparation to its adjoint
on the right. The clock projections from the two sides of the shared cut select the same subspace.
5.2
The discrete spectrum of the area operator
In (5.20) we restricted every preparation from |ψ⟩to clock readings at most ℓ(D), which also limits the corner
area through the focusing in (4.27). If HD were infinite dimensional, we could therefore find infinitely many
orthogonal states supported in an arbitrarily narrow interval of corner area. A relative boost at S acts by
nearly the same phase throughout such an interval. On a smooth null cone, the same boost changes the
separation of two graviton insertions across S and hence their two point function. To compare these two
descriptions, we glue the future half of D to its time reflection along Σ1 (Figure 26). One copy of S carries a
bra and the other a ket, so closing the cut at S sums over the intermediate states in HD.
We can read the clock along either null boundary, from ∂Σ0 to S on Hp or from ∂Σ1 to S on Hq. On
each null generator the affine parameter is normalized at ∂Σi as in (3.27), and ˆ︁¯u∗averages its change from
19Small displacements of the Gaussian state centered on spherically symmetric data vary continuously in norm, so nearby
Gaussian states centered on data with shear in either polarization or angular variation in ϱS also have nonzero projection.
Time evolution to Σ1 preserves the norm of |ψ⟩by (4.18). The probability that the clock on Σ1 reads in an interval I is
∥1I(ˆ︁¯u∗)UM|ψ⟩∥2.
20We defer to future work whether different choices of ω in Section 4.2 yield unitarily equivalent representations for the same
range of clock readings.

<!-- PDF Page 39 -->

v = ϵ there to v = 1 at S.21 At fixed area, shear can only increase the clock reading. Indeed, ˆ︁Ξy(v) ≥0
in (4.27) bounds the clock from below, and Cauchy Schwarz on S bounds the angular integral of the area
density. Since [ˆ︁¯u∗, ˆ︂
A ] = 0, an upper limit on ˆ︁¯u∗also bounds ˆ︂
A on HD,
ˆ︁¯u∗≥(1 −ϵ) ˆ︂
A ˆ︁a−1,
(5.21a)
ˆ︁a 2 ≤4π
∫︂
S
ˆ︁ϱS(y)2ϵ0 = 4π ˆ︂
A ,
(5.21b)
ˆ︁¯u∗≥(1 −ϵ)( ˆ︂
A /4π)1/2,
(5.21c)
0 ≤PD ˆ︂
A PD ≤4πℓ(D)2
(1 −ϵ)2 PD.
(5.21d)
To calculate the weight of a state of given area, we follow the normal frame around the corner S. Recall
that real valued boosts are generated by
ˆ︂
K = ˆ︂
A /(8πGN),
αη( ˆ︁
O) = eiη ˆ︂
K /ℏˆ︁
Oe−iη ˆ︂
K /ℏ.
(5.22)
To prepare the future half of D, we analytically continue the boost to iπ and use U for time evolution from S
to Σ1 (Appendix C). Gluing to its time reflection along Σ1 pairs U with U † (Figure 26). By unitarity, only
the area dependence of the imaginary boost and the restriction on the clock remain in C†
DCD,
CD = Ue−ˆ︁
A /(8GNℏ)PD,
(5.23a)
C†
DCD = PDe−ˆ︁
A /(4GNℏ)PD.
(5.23b)
For the state of area A prepared in Section 5.1, PD|ψ⟩= |ψ⟩, so ∥CD|ψ⟩∥2 = exp[−A /(4GNℏ)] > 0. Closing
the cut at S inserts the identity on HD, so by (5.20) we can use a basis prepared from |ψ⟩before we know
the dimension. Each basis state enters with the weight fixed by (5.23).
To compare the amplitude on a smooth geometry with the sum over all allowed states, we choose a
preparation centered on the corner area of that geometry. We write the dimensionless area operator as
ˆs =
ˆ︂
A
4GNℏ.
(5.24)
On the bounded range of ˆs in (5.21d), e−sfb(s) is bounded away from zero for the positive continuous weight
fb centered at any sb = πb2/(GNℏ), as in (5.30c). We insert fb(ˆs) in the trace by replacing CD with
Cb = CDfb(ˆs)1/2, fb(s) = exp[−(s −sb)2/(2σ2
s)].
(5.25)
A freely falling observer can compare the local Lorentz frames in the normal plane on opposite sides of S by
following a null congruence across it. Matching qAB and K(ℓ)
AB as in (3.62) makes the expansion and shear
continuous along the congruence. In the observer’s affine parameter u, we can therefore separate the two
factors of σABσAB in the Raychaudhuri equation (3.25e), centering f AB
L
at −d and f AB
R
at d. We represent
ˆ︁σfL on the outgoing cap Σ1 and hold it fixed as we boost the null frame defining ˆ︁σfR across S.
To evaluate this two point function, we expand about a smooth solution g0 of the Einstein equations with
the chosen data on the spacelike cap and ¯u∗[g0] < ℓ(D) (Section 6.1). We can now choose 4πb2 = A [g0]
so that fb peaks at its corner area. In the local Lorentz frame parallel transported from the boundary
(Section 3.5), the radius of curvature of g0 is set by R−2
c
= supx∈D maxµ,ν,ρ,σ |Rµνρσ[g0](x)|. We therefore
take the induced metric on S to be spherically symmetric in the flat space approximation b ≪Rc, with
fractional corrections of order b2/R2
c from the curvature of g0.
21Closely related work uses null constraints to construct a gravitational clock [67] and quantize fields along null generators [68].
Their classical solution reproduces the nonlinear dependence of our clock on shear after changing to our affine parameter
(Appendix A), but their treatment of gravitons is perturbative. In [64] one quantizes the bulk fields about a classical background
and matches area and tangential momentum where two null boundaries intersect. The type of the resulting algebra and the
existence of a trace remain open in that construction. In our quantization of the full nonlinear reduced phase space, the pure
state we choose in Section 4.2 yields an irreducible representation in which the observables generate a type I factor.

<!-- PDF Page 40 -->

Σ1
S
Σ1
S
S
C†
D
CD
Future half
With its time reflection
Gluing along Σ1
Cross section perpendicular to S
cap
D
D
C†
DCD
Tr(C†
DCD)
Figure 26: Gluing the future half of D (blue) to its time reflection (green) along Σ1 forms C†
DCD. In cross section
perpendicular to S, the cut remains open until we take Tr(C†
DCD), which identifies the two copies of S.
For a boost of rapidity η of order one, we can localize both insertions near S by separating their widths
from their distance to the corner. For a smearing of width ∆u in u we take
ℓP ≪∆u ≪d ≪b ≪Rc.
(5.26)
We use the same transverse smearing on both sides, of size at least ∆u in a basis parallel transported along
the congruence. To see why perturbation theory applies at these distances, we write gab = g0 ab + hab, with
hAB the trace free transverse part of hab in this basis. For a graviton wave packet of size ∆u, the quadratic
part of the reduced action in (4.5) fixes the size of fluctuations with I(2)[h]/ℏ= O(1),
I(2)[h]
ℏ
∼(∆u/ℓP )2hABhAB, hAB = O(ℓP /∆u).
(5.27)
Each additional graviton loop then carries a factor GNℏ/(∆u)2.
To find how a relative boost changes the correlation across S, we first glue the two halves at fixed Cb, jL, jR
to obtain the unnormalized amplitude Z(jL, jR). On the shear free background the sources couple linearly to
the fluctuations at one loop. Completing the square with the Hessian K0 in (D.16) yields
Z(jL, jR)
Z(0, 0)
= (detC K0)−1/2
(detC K0)−1/2 exp

−iℏ
2
∑︂
a,c=L,R
jajc(δIσfa)(K−1
0 )IJ(δJσfc)

,
(5.28a)
1
2
⟨︁
{ˆ︁σfL, ˆ︁σfR}
⟩︁
= −Re ∂2 log Z(jL, jR)
∂jL ∂jR
⃓⃓⃓⃓
jL=jR=0
.
(5.28b)
For u < 0 < u′, we use σ(1)
AB = ∂uhAB/2 to obtain
Gσ(u, u′) = 1
2⟨{ˆ︁σAB(u), ˆ︁σAB(u′)}⟩≃1
8
⟨︁
{∂uhAB(u), ∂u′hAB(u′)}
⟩︁
,
(5.28c)

<!-- PDF Page 41 -->

and in the freely falling vacuum, before smearing in u, u′,
Gσ,0(u, u′) = −
c⊥
(u −u′)2 ,
(5.28d)
where c⊥> 0 is fixed by the transverse smearing. Since σAB is linear in the null tangent, boosting ℓa
R at
fixed ℓa
L takes σAB(u′) to eησAB(eηu′). For insertions centered at −d and d (Figure 27) we therefore obtain
eηGσ,0(−d, eηd)
Gσ,0(−d, d)
=
4eη
(1 + eη)2 .
(5.29)
S
−d
Before the boost
d
S
−d
After the boost
eηd
Figure 27: The wavy line contracts the two graviton insertions across S in (5.29). The left sided smearing stays fixed while
the right sided smearing moves along the null generator. The dashed tick marks its position before the boost.
For smearing functions reflection symmetric about −d and d, respectively, the boost thus reduces the
magnitude of the two point function by a fraction tanh2(η/2) + O((∆u/d)2). The supports of the two
insertions are disjoint, and their transverse normalization c⊥cancels in (5.29).
The vacuum subtracted correlators in (D.21) have finite coincidence limits at S in the point split
Raychaudhuri equation. With data on the cap and transverse smearing fixed in units of b, Gσ−Gσ,0 = O(c⊥/b2)
near S on the smooth background. Its contribution to (5.29) is therefore of order (d/b)2.
A boost acting by a single phase would preserve this two point function. If there were infinitely many
intermediate states, however, arbitrarily many orthogonal states could lie in a narrow area interval where
the boost phases are nearly equal. To bound the effect of the states outside that interval, we use a bounded
function of the two graviton insertions whose expectation value also changes under the boost (Appendix D.2).
On the intermediate states the boost in (5.29) acts by eiηˆs/(2π). Over the range of areas allowed by (5.21d),
the Gaussian weight fb in (5.25) has a positive minimum, so
0 ≤ˆs ≤s∗, s∗=
πℓ(D)2
GNℏ(1 −ϵ)2 ,
(5.30a)
˜︁ρD = C†
DCD, mb,D =
min
0≤s≤s∗fb(s) > 0,
(5.30b)
e−s∗mb,Dˆ︁1 ≤mb,D ˜︁ρD ≤C†
bCb = fb(ˆs)˜︁ρD ≤˜︁ρD ≤ˆ︁1.
(5.30c)
For a finite set of orthonormal intermediate states |i⟩, write P = ∑︁
i |i⟩⟨i|. Pairing each |i⟩with its time
reflection |i∗⟩across S, we obtain the expectation value of a bounded observable ˆ︁
O before the boost,
⟨ˆ︁
O⟩0,P =
∑︁
i,j(⟨i|C†
b ⊗⟨i∗|) ˆ︁
O (Cb|j⟩⊗|j∗⟩)
∑︁
i⟨i|C†
bCb|i⟩
.
(5.31)
If nearly all the weight of the normalized state ρP lies near s0, the boost acts nearly by the same phase on
those states. In Appendix D.2 we bound the resulting change in ⟨ˆ︁
O⟩by
ρP =
PC†
bCbP
Tr(PC†
bCb)
,
⃓⃓⟨ˆ︁
O⟩η,P −⟨ˆ︁
O⟩0,P
⃓⃓≤|η|
π ∥ˆ︁
O∥
√︁
Tr[ρP (ˆs −s0)2].
(5.32)
We evaluate (5.32) by coupling real valued sources jL and jR to the two graviton insertions and choosing
an observable with ∥ˆ︁
O∥≤1,
ˆ︁
O = sin(jLˆ︁σfL) sin(jRˆ︁σfR), ⟨ˆ︁σfLˆ︁σfR⟩= ∂jL∂jR⟨ˆ︁
O⟩
⃓⃓⃓
jL=jR=0 .
(5.33)

<!-- PDF Page 42 -->

(a)
S
Σ
Σ′
=
=
Σ1
Σ0
jR
jL
(b)
M2
M1
|eα⟩⟨eα|
⟨ϕ|
|ψ⟩
∑︂
α
|e1⟩⟨e1|
|e2⟩⟨e2|
|e3⟩⟨e3|
|e4⟩⟨e4|
|e1⟩⟨e1|
|e3⟩⟨e3|
|e2⟩⟨e2|
|e4⟩⟨e4|
=
=
+
+
+
+
+
+
+
+
· · ·
· · ·
Figure 28: (a) The cuts Σ and Σ′ share a boundary S, where we match the gravitational boundary data. At fixed external
states and sources jL, jR, diffeomorphism invariance of (4.5) requires the amplitude be the same regardless of where we
make the cut or whether we make one at all. (b) Closing the cut inserts the identity. Grouping the terms of (4.29) into
cycles of V includes each |eα⟩⟨eα| once.
The relative boost in (5.29) therefore deforms ⟨ˆ︁
O⟩when the right sided insertion moves from d to eηd. For
the freely falling vacuum |0⟩, we may fix jL, jR so that
∆η ˆ︁
O = ˆ︁
Oη −ˆ︁
O0, δη = ⟨0|∆η ˆ︁
O|0⟩̸= 0.
(5.34)
How closely Cb reproduces this change at the two separations 2d and (1 + eη)d depends on the excitation of
the polarization common to both insertions. For this polarization we use the smeared graviton operator
ˆ︁σ⊥(u) =
∫︂
S
f AB
⊥ˆ︁σ(1)
AB(u, y) dA.
(5.35)
Suppressing the boost deformation requires an excitation of this polarization on an interval containing both
insertions. Appendix D.2 bounds the integral of its normal ordered square from below for states that suppress
the deformation and from above for the uncut preparation Cb,
⃓⃓⟨∆η ˆ︁
O⟩
⃓⃓≤|δη|
2
=⇒
∫︂
g2⟨: ˆ︁σ2
⊥:⟩du ≳cf
d ,
(5.36a)
∫︂
g2⟨: ˆ︁σ2
⊥:⟩Cb du = O(cfB/b2), d ≪B ≪b.
(5.36b)
Here the real valued smearing function g equals one on both insertions before and after the boost (D.27) and
cf > 0 fixes the vacuum two point function of ˆ︁σ⊥.
If HD were infinite dimensional, one of finitely many narrow intervals partitioning the allowed areas would
have a spectral subspace of the same dimension as HD. In a basis adapted to that interval, we place each
vector outside it in a cycle with r −1 vectors inside, then group the remaining vectors inside into cycles of
the same length (Figure 29). The resulting permutation V satisfies V r(i) = i, and every cycle contains at
most one vector outside the interval. The bounds on the weight of each state in (5.30c) make the fraction of
the weight outside this interval small in every finite union of cycles as r increases. We can choose the interval
sufficiently narrow and r sufficiently large that (5.32) bounds the change in ⟨ˆ︁
O⟩P by |δη|/2 for every such
projection P (Appendix D.2). Every state enters with its cycle, as illustrated for r = 2 in Figure 28b, so
P →ˆ︁1 strongly as we include the cycles, ordered by inclusion for an uncountable basis. By diffeomorphism
invariance, closing this internal cut with Cb and both insertions fixed must reproduce the unnormalized
amplitude on the uncut preparation (Section 3.6).
To compare the two amplitudes, we subtract half the vacuum expectation value δη in (5.34) from ∆η ˆ︁
O
and insert the resulting operator X. Since the observable in (5.33) is odd in jL, we choose the sign of jL so

<!-- PDF Page 43 -->

Allowed areas
I
0
s∗
in I
outside I
One state outside I
i
V (i)
All states in I
Figure 29: The left panel partitions the allowed areas up to s∗. Dots are basis vectors in the narrow interval I, and the
square is a vector outside it. The arrows follow V around two cycles of length five. The first contains one vector outside I,
and the second lies wholly within it.
that δη > 0. The remainder estimate (D.36) then lets us choose B and b so that X has a positive expectation
value in the uncut preparation Cb,
X = ∆η ˆ︁
O −δη
2
ˆ︁1,
(5.37a)
⃓⃓⟨∆η ˆ︁
O⟩P
⃓⃓≤δη
2 < ⟨∆η ˆ︁
O⟩Cb.
(5.37b)
Gluing Cb to its time reflection multiplies ⟨X⟩Cb by its squared norm, so the unnormalized amplitude Z[X] is
strictly positive (Figure 30). On the cut, the same subtraction makes the unnormalized amplitude nonpositive
for every nonempty finite union of cycles,
ZP [X] = Tr(PC†
bCb)
(︃
⟨∆η ˆ︁
O⟩P −δη
2
)︃
≤0 < Z[X].
(5.38)
Uncut preparation
Σ1
S
Z[X] > 0
Cut at S
Σ1
ZP [X] ≤0
all cycles
Figure 30: In both amplitudes we glue Cb to its time reflection on Σ1 with the same graviton insertions. The ring at S
shows a cycle of the basis labels in Figure 29. Each ket is sewn to its own bra. Including all the cycles inserts the identity
on the cut, so the partial sums in (5.38) must reproduce the uncut amplitude.
Every basis vector belongs to a cycle, so gluing at S requires these partial sums to approach the uncut
amplitude Z[X] by (4.29). Their sign in (5.38) makes this impossible. Hence HD is finite dimensional.22
Since 0 < ˜︁ρD ≤ˆ︁1, finiteness of the dimension also bounds the thermal trace. For a boundary insertion ˆ︁
O
the normalized amplitude is Tr(ρD ˆ︁
O), where
ρD = e−ˆ︁
A /(4GNℏ)
ZD,1
,
(5.39a)
ZD,1 = TrHD e−ˆ︁
A /(4GNℏ) < ∞,
(5.39b)
dD = dim HD = ZD,1 Tr
(︂
ρDe
ˆ︁
A /(4GNℏ))︂
< ∞.
(5.39c)
22Restricting ˆ︁¯u∗to a smaller interval selects a subspace of HD, so the conclusion also holds when the interval is too short to
contain the smooth causal diamond used to evaluate Gσ.

<!-- PDF Page 44 -->

The corner area can therefore take at most dD distinct values. Denoting its eigenvalues by A1, . . . , Am, we
can resolve the physical Hilbert space by area,
HD =
m
⨁︂
j=1
HD,Aj.
(5.40)
As an independent check, in Appendix D.3 we evaluate the amplitudes for two copies of C†
bCb joined
cyclically or closed separately through one loop. The calculation also illustrates how focusing restricts the
radiative modes. For a graviton of given angular momentum, a higher radial frequency reduces the effect of
angular variation on the inward expansion at S but strengthens focusing along the past null boundary. The
resulting bounds on occupation numbers for both polarizations yield a positive ratio in (D.49).
We can now identify an insertion that changes the area of a state prepared from |ψ⟩. Within the chosen
range of clock readings, PAj = PD1{Aj}( ˆ︂
A ) projects onto states of area Aj. If sin(jRˆ︁σfR) acted only within
each area eigenspace, the boost phases of its bra and ket would cancel. By (D.36) we have ⟨∆η ˆ︁
O⟩Cb ̸= 0, so
the right sided insertion has a matrix element between different eigenspaces of ˆ︂
A . By (5.20), the vectors
PAjπω(X)|ψ⟩span the eigenspace at Aj. Hence for some X ∈A and k ̸= j we have
PAk sin(jRˆ︁σfR)PAjπω(X)|ψ⟩̸= 0.
(5.41)
The two distinct area eigenvalues connected by (5.41) also let us constrain the spectrum of energy at a
reflecting AdS boundary. We close a thermal cylinder disjoint from D and use a measurement of area on D
to determine whether the sum over states on the joint cut converges. We take the conformal boundary metric
to be
ds2 = −dt2 + L2
AdS dΩ2
2.
(5.42)
Taking E0 to be the lower bound of the boundary Hamiltonian ˆ︁H, we measure energies from E0 and write
the operator for time evolution through half the period ℏβ as
C = exp
[︃
−β
2 ( ˆ︁H −E0)
]︃
, C†C = e−β( ˆ︁
H−E0) ≤ˆ︁1.
(5.43)
We choose an area band I containing one of the eigenvalues distinguished by the relative boost (5.29) and
excluding the other. Its probability in the thermal state on D then satisfies 0 < p < 1, with p = Tr[ρD1I( ˆ︂
A )].
On the causal diamond we use an orthonormal area eigenbasis |a⟩and write va = ⟨a|ρD|a⟩. On the AdS
boundary we can choose any orthonormal basis |i⟩and write wi = ⟨i|C†C|i⟩. We insert 1I( ˆ︂
A ) −pˆ︁1 on the
causal diamond before closing the joint cut. Time evolution acts independently on the two components, so
summing over a finite set F of pairs |i⟩⊗|a⟩yields the unnormalized amplitude
∑︂
(i,a)∈F
wiva
[︁
1I(Aa) −p
]︁
.
(5.44)
For each basis vector |i⟩on the reflecting AdS boundary, summing over all |a⟩in (5.44) yields zero since
∑︁
a va = 1 and ∑︁
Aa∈I va = p. Since the causal diamond has a finite basis, every pair on the joint cut enters
as we complete the sum for each |i⟩. Closing the joint cut with the insertion held fixed must therefore yield
zero. Now choose |a0⟩with Aa0 /∈I. After completing any finite set of pairs, we can add |i⟩⊗|a0⟩for a finite
set J of unused indices i, changing the sum by −p va0
∑︁
i∈J wi. Since p va0 > 0, a divergent ∑︁
i wi would
allow arbitrarily negative sums after any such completion, contradicting convergence to zero. Hence for each
admitted β > 0,
Zβ = Tr(C†C) =
∑︂
i
wi < ∞.
(5.45)
For states in [E0, E0 + Λ], C†C ≥e−βΛˆ︁1, so
dim
(︂
1[E0,E0+Λ]( ˆ︁H)H
)︂
≤eβΛZβ < ∞.
(5.46)

<!-- PDF Page 45 -->

Since C†C is compact, ˆ︁H has a lowest eigenvalue with finite multiplicity.
To identify the observables on the sector generated from a ground state, we let M∂denote the von
Neumann algebra generated by bounded functions of the smeared boundary stress tensor, observables of
the boundary frame and bounded functions of ˆ︁H. In particular the ground state projection Q0 belongs
to M∂[17]. Its range is finite dimensional, so Q0M∂Q0 contains a minimal nonzero projection P0. For a
normalized ground state |0⟩in its range and for every ˆ︁
O ∈M∂, minimality implies
P0M∂P0 = CP0, P0 ˆ︁
O|0⟩= ⟨0| ˆ︁
O|0⟩|0⟩.
(5.47)
Thus P0 acts as |0⟩⟨0| on the sector H∂= M∂|0⟩. For |vi⟩= ˆ︁
Oi|0⟩, we therefore have on this sector
ˆ︁
OiP0 ˆ︁
O†
j = |vi⟩⟨vj|.
(5.48)
Since these vectors span a dense subspace, the boundary algebra on H∂is B(H∂).
Time translations preserve H∂, so closing the thermal circle with an insertion ˆ︁
O computes its expectation
value TrH∂(ρ ˆ︁
O) in a normal Hartle Hawking state. This state satisfies the KMS condition on B(H∂), including
for operators that change area. Since C†C = e−β( ˆ︁
H−E0), it follows that
ρ = e−β ˆ︁
H
Z
, Z = TrH∂e−β ˆ︁
H ≤e−βE0Zβ < ∞.
(5.49)
5.3
Entropy of marginally trapped surfaces
In (5.39) we obtained a density operator on the finite dimensional Hilbert space of a causal diamond, with
thermal weights determined by the area operator. Its von Neumann entropy is therefore
S(ρD) = −Tr(ρD log ρD) = ⟨ˆ︂
A ⟩
4GNℏ+ log ZD,1.
(5.50)
To identify the area term in (5.50) with the Bekenstein Hawking entropy, we need a condition on S that we
can impose on the interior states in the trace before gluing on an exterior. But whether S lies on the event
horizon depends on which exterior we glue to the same interior data, since later infall can trap outgoing null
generators that would otherwise reach future null infinity [54] (Figure 31).
For this reason we use a marginally trapped surface as our local notion of a black hole. More precisely, on
a spherically symmetric cut of the Schwarzschild horizon, ℓa is tangent to the stationary horizon, so the area
element is constant along it, whereas it decreases along na. With ℓ· n = −1, we vary A subject to
Θ(ℓ)
⃓⃓
S = 0, Θ(n)
⃓⃓
S < 0.
(5.51)
With S specified, the correction to the area term in (5.50) depends on how ZD,1 grows with A . To define
the gravitational clock that selects the states in this trace, we truncate the future inward null cone of S at
Σ1 before its null generators reach a caustic and normalize their affine parameter there (3.27). Fixing the
maximum reading ℓ(D) then specifies which interior states enter (5.39b).
To determine the weight of each state admitted by the clock, we glue the future half of D to its time
reflection along Σ1 (Figure 32). The time evolution cancels against its adjoint in the sum over states on
Σ1 (5.23), so the weight is fixed by the relative boost at S. Analytically continuing only this boost through
a half turn on each copy yields the full 2π rotation. As at any corner of a causal diamond, a state of
dimensionless area si (5.24) therefore enters the trace with weight exp(−si) (5.39a). This boost weight yields
the Bekenstein Hawking term [69,70] in (5.50) at finite GN [18–20].
For a large Schwarzschild black hole in equilibrium, we compare the average clock reading on the inward
null cone with its maximum ℓ(D) to show that log ZD,1 contributes only a logarithmic correction to the
entropy. We will evaluate this correction at one loop from the Lorentzian trace and, at fixed mass with
angular momenta summed, recover the result Sen obtained from the Euclidean path integral [34].

<!-- PDF Page 46 -->

Recall that we end each null generator on Σ1 at ϱ = ϵϱS(y), with fixed ϵ ≪1. Choosing u = 0 and
∂uϱ = 1 there makes u∗(y) in (3.27) just the value of u at S.
On the Schwarzschild background we choose ϵ0 invariant under rotations. Then ϱ is constant on each
spherically symmetric cut by (3.17d), and its two null derivatives determine the expansions in (5.51). We
thus obtain
∇aϱ ∇aϱ|S = −ϱ2
S
2 Θ(ℓ)Θ(n)
⃓⃓
S = 0.
(5.52a)
Thus on the Schwarzschild background the area A entering the clock is the horizon area. On the future
inward null cone of S, spherical symmetry and (3.27) yield
¯u∗= ϱS
∫︂1
ϵ
dv = (1 −ϵ)
r
A
4π .
(5.52b)
Figure 31: Penrose diagram of a black hole formed from collapse. The shaded region is a radial section of D bounded on
the left by the regular centre. The green curve tracks marginally trapped surfaces and joins the event horizon H + after an
incoming perturbation δh.
Open cut
U
U †
S
S
|i⟩
⟨j|
Σ1
Closed trace
i
PD
∑︁
i
Figure 32: The blue arrow follows the time evolution from one copy of S to Σ1, and the green arrow follows its adjoint back
to the other copy. Gluing at Σ1 identifies the outgoing label j with the incoming label i. The orange semicircles show the
two corner boosts analytically continued to half turns. Closing at S sums the weights exp(−si) over the states admitted by
the clock projection PD.

<!-- PDF Page 47 -->

Although focusing can increase this reading in a microstate at the same area, the classical contribution to the
average time delay vanishes at each horizon area in the expansion about Schwarzschild. Thus, as rh/ℓP →∞
at fixed GN,
⟨ˆ︁¯u∗−(1 −ϵ)( ˆ︂
A /4π)1/2⟩= o(rh), 4πr2
h = ⟨ˆ︂
A ⟩.
(5.53)
To compare these interiors as the black hole grows, we must specify how the maximum clock reading
scales with horizon area. In (3.27) the integral multiplying ϱS(y) depends only on the conformal metric along
null generator y as a function of v. Rescaling lengths in a given interior therefore rescales its clock reading by
the same factor. At fixed ℓ(D)/rh > 1 −ϵ the maximum exceeds (1 −ϵ)rh by an amount of order rh. The
o(rh) average time delay in (5.53) therefore keeps the average reading a finite fraction below the maximum as
the black hole grows. For the limiting ratio q we obtain an upper bound from concavity of the square root
and a lower bound from focusing along the null generators,
⟨ˆ︂
A 1/2⟩≤⟨ˆ︂
A ⟩1/2 =
√
4π rh,
(5.54a)
q =
lim
rh/ℓP →∞
⟨ˆ︁¯u∗⟩
ℓ(D) ≤(1 −ϵ) rh
ℓ(D) < 1,
(5.54b)
q ≥
[︃
(1 −ϵ) rh
ℓ(D)
]︃2
> 0.
(5.54c)
Combining the bound (5.21c) from the Raychaudhuri equation with ¯u∗≤ℓ(D), we obtain the lower bound
from the second moment,
(1 −ϵ)2r2
h ≤⟨(ˆ︁¯u∗)2⟩≤ℓ(D)⟨ˆ︁¯u∗⟩.
(5.55)
To relate ⟨ˆ︁¯u∗⟩to ZD,1, we vary only the upper limit ℓin the clock projector. We write Z(ℓ) for the
thermal trace and ⟨·⟩ℓfor expectation values with 1[0,ℓ](ˆ︁¯u∗) in place of PD. Since ˆ︁s and ˆ︁¯u∗commute by (5.21),
a joint eigenstate starts to contribute weight e−si as soon as the upper limit reaches its reading ¯u∗,i. In the
integral over ℓ′ this state contributes from ¯u∗,i to ℓ, so
Z(ℓ) =
∑︂
¯u∗,i≤ℓ
e−si,
∫︂ℓ
0
Z(ℓ′) dℓ′ =
∑︂
¯u∗,i≤ℓ
(ℓ−¯u∗,i)e−si = Z(ℓ)
(︁
ℓ−⟨ˆ︁¯u∗⟩ℓ
)︁
,
(5.56)
where the sum counts independent states with the same (si, ¯u∗,i) separately. This integral is continuous
across eigenvalues of ˆ︁¯u∗, and between them (5.56) implies
ℓd
dℓlog
[︄
1
ℓ
∫︂ℓ
0
Z(ℓ′) dℓ′
]︄
=
⟨ˆ︁¯u∗⟩ℓ
ℓ−⟨ˆ︁¯u∗⟩ℓ
.
(5.57a)
1
ℓ
∫︂ℓ
0
Z(ℓ′) dℓ′ = [1 −q + o(1)]Z(ℓ).
(5.57b)
Since q < 1, the average in (5.57b) is asymptotically a positive multiple of Z(ℓ) by (5.54b) and (5.56). The
right hand side of (5.57a) tends to q/(1 −q), so integrating from any fixed ℓ0 with
∫︁ℓ0
0 Z(ℓ′) dℓ′ > 0 up to
ℓ(D) yields
log ZD,1 =
∫︂ℓ(D)
ℓ0
∑︁
¯u∗,i≤ℓ′ ¯u∗,ie−si
∑︁
¯u∗,i≤ℓ′(ℓ′ −¯u∗,i)e−si
dℓ′
ℓ′ + O(1) =
[︃
q
1 −q + o(1)
]︃
log ℓ(D)
ℓ0
.
(5.58)

<!-- PDF Page 48 -->

To express (5.58) in terms of horizon area at fixed ℓ(D)/rh,23 we use
⟨ˆ︁s⟩= πr2
h
GNℏ, log ℓ(D)
ℓ0
= 1
2 log⟨ˆ︁s⟩+ log
(︃ℓ(D)
rh
ℓP
√π ℓ0
)︃
.
(5.59)
For q < 1, log ZD,1 grows only logarithmically with the maximum clock reading (5.58). Using (5.59) to
compare the correction with the Bekenstein Hawking term at large horizon area, we obtain
log ZD,1
⟨ˆ︁s⟩
= O
(︃log⟨ˆ︁s⟩
⟨ˆ︁s⟩
)︃
.
(5.62)
The entropy (5.50) of a large Schwarzschild black hole is therefore24
S(ρD) = ⟨ˆ︂
A ⟩
4GNℏ+
q
2(1 −q) log
(︄
⟨ˆ︂
A ⟩
4GNℏ
)︄
+ o(log⟨ˆ︁s⟩) .
(5.65)
We now explicitly compute q at one loop. The probability of finding s∗/4 < s < s∗/2 in the state ρD tends
to a positive limit as the black hole grows. By (5.58), it therefore suffices to evaluate how the contribution of
these states to Z(ℓ) grows with ℓ. Choosing σ2
s = 2sb in (5.25), the following integral is unity at each area
eigenvalue s, so we can express the trace as
∫︂∞
0
fb(s)
dsb
(4πsb)1/2 = 1, Z(ℓ) =
∫︂∞
0
dsb
(4πsb)1/2 Tr(C†
bCb).
(5.66)
To evaluate the integrand we expand the reduced action about the Schwarzschild background with horizon
area 4GNℏsb. The Gaussian term −⟨log fb(ˆs)⟩Cb in the entropy of the state prepared by Cb is O(1) (5.50).
The logarithmic correction to the area term therefore determines the power of sb in Tr(C†
bCb).
On this background the logarithmic term in the graviton and ghost determinant is proportional to a bulk
curvature integral [71]. At fixed s, we use the same Schwarzschild interior on each of the n copies, whether
we join them cyclically in the Lorentzian trace [72] or close them separately. The smooth bulk and cap
contributions to the logarithm therefore cancel, leaving only the change in opening angle at S (Appendix D.3
and Figure 33). On the smooth background Rab = 0, so the integral takes the four dimensional Gauss Bonnet
form,
∫︂
D
RabcdRabcd ϵg =
∫︂
D
(︁
RabcdRabcd −4RabRab + R2)︁
ϵg.
(5.67a)
23We can also evaluate the coefficient from r2
h = ⟨ˆ︁
A ⟩ℓ/(4π). With x = (1 −ϵ)rh/ℓ, the focusing inequality (5.21c) and the
Schwarzschild expectation value in (5.53) fix the second moment of the clock. To recover the first moment from the second, we
use the following identity for each reading u,
⟨(ˆ︁¯u∗/ℓ)2⟩ℓ= x2 + o(1), u = u2
ℓ+
∫︂ℓ
u
(u/t)2 dt.
(5.60)
Summing this identity over clock readings as in (5.56) yields
q = x2(2 −q), q =
2x2
1 + x2 ,
q
2(1 −q) =
x2
1 −x2 .
(5.61)
24We can also infer how many orthogonal states lie below a given area from their contribution to Z(ℓ). To see this, write
s∗= πℓ2/[(1 −ϵ)2ℓ2
P ] for the upper bound on si from focusing. Using (5.56) and the relation between clock reading and area
given just above (5.54), we find for any fixed 0 < a ≤1 as the black hole grows
Pr
ρD(si ≤as∗) →aq/[2(1−q)].
(5.63)
For any fixed 0 < δ < a, the band ((a −δ)s∗, as∗] has positive limiting probability in ρD. Since each state has weight e−si in
the trace and log Z(ℓ) = o(s∗), the number of orthogonal states below the given area satisfies
dim
(︁
1[0,as∗](ˆ︁s)HD
)︁
= exp[as∗+ o(s∗)].
(5.64)

<!-- PDF Page 49 -->

Closed separately
S
i
S
j
[Tr(C†
bCb)]2
Cyclic gluing
0
2π
4π
S
i →j →i
i
j
Tr[(C†
bCb)2]
Figure 33: The disks show the plane normal to S on two copies of the preparation. Closing the copies separately returns to
the same copy in one turn and sums the state indices i and j independently. Cyclic gluing joins the ket of each copy to the
bra of the other, so the two copies form a single trace with opening angle 4π at S.
Varying the opening angle 2πn in the first integral of (5.67a) yields a term supported on S at n = 1 [73].
Using the Gauss equation at Rab = 0 and marginality (5.51), we obtain
2KabK(n)
ab −2Rabcdℓanbℓcnd = R[q] + 2Θ(ℓ)Θ(n) = R[q],
(5.67b)
log Tr(C†
bCb) =
53
45(4π)2
(︃
8π
∫︂
S
R[q] dA
)︃
log(s1/2
b
) + O(1) = 106
45 log sb + O(1),
(5.67c)
where we used
∫︁
S R[q] dA = 8π by the Gauss Bonnet theorem for a cut of two-sphere topology. In (5.66) the
measure adds a factor of 1/2 to the power 106/45 from (5.67c). Using s∗∝ℓ2 in (5.58) then yields
q = 257
302.
(5.68)
The area term in (5.65) follows from the boost weight at S. The logarithm depends on how many
interior states contribute at each area. To compare its coefficient with the first quantum correction to
the thermodynamic entropy, we fix the mass measured at infinity. Evaluating (5.52a) on a Schwarzschild
background of mass M fixes the area of S to be 16πG2
NM 2. Integrating over horizon areas in (5.66) therefore
includes different Schwarzschild masses. To extract the density of states at a given M, we restore the factor
exp(s) at each area and change variables from horizon area to mass. Rotational fluctuations shift s by O(1)
at fixed M. With angular momenta summed, this change of variables yields the coefficient of log sb in the
entropy at fixed mass,
sb = 4πGNM 2
ℏ
, dsb
s1/2
b
∝dM,
q
2(1 −q) −1
2 = 106
45 ,
(5.69)
in agreement with Sen’s classic result [34].
To expound upon this result, in deriving (5.68) we fix the maximum clock reading on the future null cone
and sum over states on Σ1 by gluing the future half of D to its time reflection. Only the relative boost at S
is analytically continued to a rotation. We can form this trace at any smooth marginally trapped surface
bounding D, including one inside the event horizon of a black hole formed by collapse (Figure 31). In the
Euclidean calculation of [34], one instead expands the gravitational path integral about the Euclidean black
hole saddle, where smoothly shrinking the thermal circle at the bifurcation surface fixes its period at infinity
in terms of M. By computing q for the gravitational clock on the future null cone of a marginally trapped
surface, we have thus recovered the same logarithmic correction to the entropy of a Schwarzschild black hole
at fixed mass.
5.4
Spatial topology and null states
When we build a spatial slice from causal diamonds, we can hold the data at its boundaries fixed and still
vary how we join them in the interior. For example, a slice can connect two boundaries, or it can have two

<!-- PDF Page 50 -->

components, one ending on each boundary. To determine which fillings prepare independent quantum states,
we compute their overlaps by gluing (4.29).
This issue arises even for a single boundary Σ in the thermal trace (5.39b), since we can add arbitrarily
many handles to the interior. For the states |vi⟩= |Mi⟩prepared by these fillings, gluing Mj to the time
reflection of Mi along Σ yields
Gij = ⟨vi|vj⟩,
⃦⃦∑︂
i
ci|vi⟩
⃦⃦2 = c†Gc, rank G ≤dD.
(5.70)
Any set of more than dD such fillings therefore admits a null superposition [74].
Since the boundary
preparations in (5.20) already span HD, adding a handle can change an amplitude without adding an
independent state to the trace.
With two boundaries we can prepare product states by filling each boundary separately. Gluing the
connected filling M to its time reflection yields the squared norm of the state it prepares. A natural, as well
as important, question is whether the Hilbert space of the two boundaries factorizes [26,74], in which case
the squared overlaps with an orthonormal basis of product states must sum to this norm.
To this aim, we compute each overlap by gluing one filling to each of the two boundaries of M . These
overlaps are the matrix elements of an operator NM on HΣ. Time reflection conjugates amplitudes, so gluing
M2 to the reflection of M1 sums their products over states at both boundaries,
⟨M1|M2⟩= TrHΣ
(︁
N †
M1NM2
)︁
.
(5.71)
We can prepare a complete orthonormal basis |ui⟩independently at each boundary when boundary sources
generate B(HΣ). For the cap Hilbert space constructed in Section 5.1, boundary sources generate B(HD), so
we can choose the basis states to have definite area or to be superpositions of different areas. The disjoint
union qij corresponds to |ui⟩⟨uj|,
qij = ui ⊔u†
j, ⟨qij|M ⟩= (NM)ij.
(5.72)
Subtracting the superposition over these product states with their respective overlaps yields
⃦⃦|M ⟩−
∑︂
i,j
(NM)ij|qij⟩
⃦⃦2 = Tr(N †
MNM) −
∑︂
i,j
|(NM)ij|2 = 0.
(5.73)
At an AdS boundary the sum in (5.73) can be infinite. With the boundary energies restricted to bounded
intervals, Tr(N †
MNM) < ∞(Appendix E.3), so the superposition of product states converges in the physical
norm. Since |M ⟩and this superposition differ by a null state, they represent the same physical state.
Interactions in Hc enter the coefficients (NM)ij, while (5.73) follows directly from gluing.
The reflected states |u∗
j⟩form a basis of the conjugate Hilbert space H∗
Σ, so for the two boundaries we
have
KΣ ≃HΣ ⊗H∗
Σ.
(5.74)
In the model of [74], a state of connected topology can have a nonzero component orthogonal to all product
states. Here that component is null by (5.73), so spatial topology does not correspond to a superselection
sector within B(HΣ), whose center contains only multiples of the identity. At fixed area, we use CD = cA U
from Section 5.2, where cA = exp[−A /(8GNℏ)]. In the basis U|ui⟩at the cap, we obtain coefficients cA δij;
each term on the right of (5.73) is then dA |cA |2, where dA = dim HΣ,A . After normalization, all dA states
on either side have equal probability, since the physical trace assigns unit weight to each rank one projection,
so the entropy on either side is log dA .
The Hartle Hawking state of a two sided Schwarzschild black hole illustrates the geometric content
of (5.73) [75]. In the connected spacetime, a generator of the left past horizon continues through the
bifurcation surface onto the right future horizon. On the disconnected caps, each horizon has its own
corner (Figure 34). To compare the two descriptions, we place a reflecting wall in each exterior. At inverse
temperature βR measured at either wall, the path integral over half the thermal circle assigns the product
state |qij⟩the amplitude ⟨ui|e−b ˆ︁
H/ℏ|uj⟩up to normalization, where b = ℏβR/2 and ˆ︁H = Q(Hc) generates

<!-- PDF Page 51 -->

proper time translations at the wall [76,77]. For a horizon of radius rh ≫ℓP , we expand Hc to second order
and retain one odd parity quadrupole [78]. At wall frequency ω, the thermal amplitude pairs the state of n
gravitons on the left with its time reflection on the right,
|Ψω⟩∝
∞
∑︂
n=0
e−nbω|n⟩L|n∗⟩R, ⟨aLaR⟩=
1
2 sinh(bω),
(5.75)
where aL and aR are the annihilation operators for the respective graviton modes.
Choose future directed affine parameters −uL < 0 and uR > 0 on the two horizons, measured from their
respective corners with the same normalization under time reflection. A translation in proper time at the
right wall rescales uR by eπδtR/b, so a pair at frequency ν = bω/π enters the shear two point function with
phase (uL/uR)iν. For ℓP ≪uL, uR ≪rh, with c⊥as in (D.19), summing the paired modes yields
Gσ(−uL, uR) = −c⊥
uLuR
∫︂∞
0
ν cos[ν log(uL/uR)]
sinh(πν)
dν = −
c⊥
(uL + uR)2 .
(5.76)
H −
L
SL
H +
R
SR
(a)
S
−uL
uR
(b)
Figure 34: On the disconnected spacetime we dress each graviton insertion (violet) to the null frame at its own corner
(orange), where the area operator generates boosts. Violet dashes denote entanglement between the modes in (5.75). In this
state the Raychaudhuri equation along each horizon yields the same two point function (5.77b) of second null derivatives of
area as at the two marked cuts on one generator through S.
The dependence on uL +uR in (5.76) follows from entangling the left and right graviton modes as in (5.75),
even on two fixed Schwarzschild backgrounds. When the horizons themselves fluctuate, the same entanglement
correlates the areas of the two cuts, since the shear on each horizon focuses its null generators. For the
odd parity quadrupole YAB with
∫︁dA0 YABY AB = 1, the expansion vanishes through first order, so the
Raychaudhuri equation (3.25e) yields
∂2
u ˆ︂
A (2)(u) = −
∫︂
dA0 : ˆ︁σ(1)
AB(u)ˆ︁σAB
(1) (u) :,
(5.77a)
⟨︁
∂2
uL ˆ︂
A (2)
L (uL) ∂2
uR ˆ︂
A (2)
R (uR)
⟩︁
c = 2Gσ(−uL, uR)2 =
2c2
⊥
(uL + uR)4 .
(5.77b)
The factor of two counts the Wick contractions between cuts after normal ordering in the freely falling
vacuum. Thus the area fluctuations on the disconnected caps reproduce the dependence on affine parameter
along one Schwarzschild horizon generator from −uL to uR.
6
The semiclassical limit
A state sharply peaked about smooth initial data hΣ0 specifies a classical geometry on the incoming null
cone. For its time evolution to describe a spacetime between the external boundaries, metrics reconstructed
in neighboring causal diamonds must agree on their overlap. We follow the metric measured relative to the
local Lorentz frame of the boundary in each causal diamond. In this limit, invariance of the amplitude under
field shifts in the interior yields the Einstein equations in each subregion, and matching Cauchy data across

<!-- PDF Page 52 -->

the intermediate slices joins their solutions into a single spacetime between the external boundaries, as in
Figure 19.
At the next order the center of the incoming state no longer suffices to determine the metric.
Its
fluctuations propagate into both the bulk fields and the boundary frame relative to which they are dressed.
For an incoming coherent state, the connected two point function of the metric through O(ℏ) determines the
correction ⟨ˆ︁gab⟩−g0 ab to the classical metric g0.
6.1
The classical solution
In an incoming coherent state the expectation values of the canonical variables specify smooth boundary data
hΣi. We can use their time evolution to determine which classical spacetime the state describes. In canonical
variables ϕ = (q, p), with h = ιt(ϕ), we take ℏ→0 at fixed initial data ϕi. The variance of each smeared
canonical variable is O(ℏ), so over a time interval on which the state remains localized in the reduced phase
space, the expectation value of a smoothly smeared observable follows the classical trajectory through ϕi
generated by Hc in (3.53b).
With the quantization of Appendix C.2, the Heisenberg time evolution of Q(O) reduces at leading order
to Hamiltonian time evolution. For ιti(ϕi) = hΣi, the classical trajectory ϕ(t) satisfies Hamilton’s equations
with incoming data ϕ(ti) = ϕi,
i
ℏ[Q(Hc), Q(O)] = Q({O, Hc}) + O(ℏ2),
(6.1a)
˙qk = {qk, Hc}, ˙pk = {pk, Hc}.
(6.1b)
Given a dimensionless functional f[ϕ], we deform the action to IM + ℏf and calculate
⟨RVM (ℏf)⟩ϕi = eif[ϕ][︁
1 + O(ℏ)
]︁
,
(6.2)
where VM = −
∫︁
Hc dt and ⟨·⟩ϕi denotes expectation values in the incoming state. For smooth f the correction
starts at O(ℏ) because ⟨ˆ︁ϕI −ϕI
i ⟩ϕi = 0 and ⟨(ˆ︁ϕI −ϕI
i )2⟩ϕi = O(ℏ) for each smeared component of the incoming
data.
Hamiltonian time evolution specifies a trajectory for the incoming data, so to establish that the metric
along it solves the Einstein equations, we use the invariance of the amplitude under changes of the fields in
the interior. For a shift ϕ ↦→ϕ + rs supported there, (4.2d) implies invariance for every r. Differentiating at
r = 0 and evaluating the variation on the classical trajectory at leading order using (6.2) yields
RVM (∆rsIM) = ˆ︁1, ⟨δsIM⟩ϕi = 0, δsIM[ϕ] = 0.
(6.3)
On S = T = 0, stationarity imposes the field equations (3.5).
Using Bµν = (1/2)ϵµνρσeρ ⋏eσ and
ϵµνρσΦµνρσ = 4Λ, we then obtain
Rab −1
2Rgab + Λgab = 0.
(6.4)
Thus ϕ(t) determines a solution of the nonlinear Einstein equations with incoming data hΣi.
To calculate the outgoing expectation values, we write EM(hΣi) for the classical data on Σf. For f+
supported after VM, composition in time implies SI0(VM + ℏf+) = SI0(ℏf+)SI0(VM), so RVM(ℏf+) =
U †
MSI0(ℏf+)UM. Consequently,
⟨︂
U †
MSI0(ℏf+)UM
⟩︂
ϕi = eif+[EM(hΣi)][︁
1 + O(ℏ)
]︁
.
(6.5)
Matching the classical solutions across a glued boundary implies EM2◦M1 = EM2 ◦EM1.

<!-- PDF Page 53 -->

6.2
Graviton fluctuations and backreaction
A graviton fluctuation with vanishing expectation value can still source the metric through the quadratic
term in the Einstein tensor. The relevant quantity at one loop is the connected graviton two point function.
For an incoming Gaussian state ρG, fluctuations of the initial data have variance O(ℏ), whereas the first
correction to Hamiltonian time evolution in the commutator of Section 6.1 is O(ℏ2) [61]. Through one loop,
⟨ˆ︁gab⟩therefore depends on classical time evolution of fluctuations in incoming data.
For fixed smearings, let ϕI denote the components of the incoming canonical pairs (q, p). The two point
function of their fluctuations is
ΣIJ = 1
2⟨{∆ˆ︁ϕI, ∆ˆ︁ϕJ}⟩ρG = O(ℏ),
(6.6)
where ∆ˆ︁ϕI = ˆ︁ϕI −ϕI
0 and ϕI
0 = ⟨ˆ︁ϕI⟩ρG. To propagate these fluctuations to the interior, we vary the initial
data and solve for the resulting perturbation of the classical fields. At a fixed spacetime point, varying (3.5)
yields
∇[a(δB)µν
bc] + δω[a
µ
ρBρν
bc] + δω[a
ν
ρBµρ
bc] = 0,
(6.7a)
2∇[aδωb]
µν = (δΦ)µν
ρσBρσ
ab + Φµν
ρσ(δB)ρσ
ab,
(6.7b)
with δS = 0. Varying ∇[aeµb] = 0 fixes δω in terms of δeµa. Together with the linearized simplicity constraint,
the second equation then implies δRab = Λ δgab. We use the reduced symplectic form Ωto normalize the
graviton modes that solve these linearized equations.
When we dress the metric to the boundary frame, the same variation can displace the event at which
we measure the field. We therefore vary X∗g using (3.40), with χa = (δX ◦X−1)a for the map X of
Section 3.5 [13,20]. Under a second variation δ′, the event at which we evaluate δg moves by χ′a = (δ′X◦X−1)a,
and χa itself varies. For commuting variations we therefore have
δ′δ(X∗g) = X∗[︁
δ′δg + £χ′δg + £χδ′g + £δ′χg + £χ′£χg
]︁
.
(6.8)
At a fixed reference point p, expanding the pulled back metric gab(p) about ϕ0 = ⟨ˆ︁ϕ⟩yields
¯gab(p) = gab(p) + 1
2(δIδJgab)(p)ΣIJ + O(ℏ2),
(6.9a)
Gabc′d′(p, p′) = (δIgab)(p)ΣIJ(δJgc′d′)(p′) + O(ℏ2).
(6.9b)
Here ¯gab = ⟨ˆ︁gab⟩and G is the two point function of metric fluctuations, symmetrized in its arguments. Primed
indices refer to the second point. Moreover, with JIJ = {ϕI, ϕJ}, the connected Wightman function is
⟨ˆ︁gab(p)ˆ︁gc′d′(p′)⟩c = (δIgab)(p)
(︃
ΣIJ + iℏ
2 JIJ
)︃
(δJgc′d′)(p′) + O(ℏ2).
(6.10)
To determine ¯gab −g0 ab, we use Eab[g(ϕ)] = 0 for every solution in the family containing g0 = g(ϕ0),
where Eab[g] = Gab[g] + Λgab by (3.5). With the convention
Eab[g0 + εh] = εE(1)
ab [h] + ε2E(2)
ab [h, h] + O(ε3),
(6.11)
commuting variations δ, δ′ of the incoming data satisfy E(1)
ab [δg] = 0 and
E(1)
ab [δ′δg] = −2E(2)
ab [δg, δ′g].
(6.12)
To obtain backreaction from (6.12), we use the two point function ΣIJ of fluctuations in the incoming data.
By (6.9), 1
2ΣIJδIδJg is the shift ¯g −g0 to order ℏ, while ΣIJ pairs δIg with δJg to form the graviton two
point function G. Keeping terms through first order in ℏin (6.11) and (6.12), the equation for the expectation
value becomes
Eab[¯g] + ⟨E(2)
ab [h, h]⟩G = O(ℏ2).
(6.13)

<!-- PDF Page 54 -->

Here ⟨hab(p)hc′d′(p′)⟩G = Gabc′d′(p, p′) is the associated symmetrized two point function. With smearing held
fixed, we differentiate at separated points before taking p′ →p, for example
⟨∇ehab∇fhcd⟩G = [∇e∇f ′Gabc′d′(p, p′)]p′=p .
(6.14)
We expand the contracted Bianchi identity for g0 + εh with hab = δgab. At order ε2 the terms from
varying the divergence operator vanish by the background field equations and their linearization, so the
quadratic source in (6.13) is conserved,
E[g0] = E(1)[h] = 0, ∇aE(2)
ab [h, h] = 0.
(6.15)
With the initial and boundary data fixed, the retarded solution for ¯g = g0 + ∆g obeys
∆g = ∆g0 −GR⟨E(2)[h, h]⟩G + O(ℏ2),
(6.16)
where GR is the retarded Green’s function of the linearized Einstein equations on the reduced phase space.
The homogeneous solution ∆g0 propagates perturbations of initial data from Σ0, with only graviton and edge
mode fluctuations in the causal past of the event at which we evaluate ∆g entering the integral against GR.
Finally, joining the forward time evolution to its adjoint at the final cap sums over final states while
keeping the incoming state fixed [79]. Appendix D.1 shows that, with the reduced measure and the same
boundary conditions, the resulting one loop generating functional agrees with that of constrained general
relativity [80]. For coherent incoming data, its source derivatives yield the graviton two point function in (6.9)
that drives the backreaction in (6.13).
Acknowledgements
For helpful discussions and comments on the draft, I thank Ahmed Abdalla, Raphael Bousso, Xi Dong,
Éanna Flanagan, Tom Hartman, Luca Iliesiu, Adam Levine, Guanda Lin, Juan Maldacena, Geoff Penington,
Eva Silverstein, Andy Strominger, Gabriele Di Ubaldo, Misha Usatyuk, and especially Wayne Weng. I
also thank Sam Altman, Sebastien Bubeck, and my OpenAI colleagues for encouragement throughout the
project. Several of the calculations and proofs in this paper were developed through detailed, back and forth
collaboration with GPT-6 Astra over the course of many months, amounting to ∼400M total tokens spent; I
thank OpenAI for providing this compute.
A
Null constraints and symplectic reduction
To quantize the gravitational boundary data of Section 3, we need the Poisson brackets of the radiative
modes on intersecting null cones, both with one another and with the degrees of freedom at the corner. We
derive these brackets here from the first order action, allowing the cuts to move as we vary the fields. After
imposing the null constraints, we invert the reduced symplectic form including the terms that couple the
corner area and boundary frame to the radiative modes.
A.1
The tetrad and spin connection on a null boundary
To identify the momentum conjugate to the conformal metric on a null cone, we separate the terms supported
on the two cuts bounding it from the radiative part of the variation of the first order action. In (3.37) the
area form µ pairs with δβ. For ℓ· n = −1, the components of βa = −nµ∇aℓµ in (B.2h) are
βv = ∂v log N, βA = wA −1
2
˚∇Af, f = −log N.
(A.1)
Holding the tetrad fixed in (3.37), we obtain
∫︂
H
θM
⃓⃓⃓⃓
δe=0
= −ϵH
8πGN
∫︂
H
η
(︁
δκ + δΘ(ℓ)
)︁
.
(A.2)

<!-- PDF Page 55 -->

The variation of the null boundary action cancels this term for the orientation in (3.15b) [43,44]. To see how
this cancellation works before we impose vanishing torsion, we use the relation between the expansion and
the area two form,
£ℓµ = (Θ(ℓ) + Eµ
AT µ
ℓA)µ, IH =
ϵH
8πGN
∫︂
H
η
(︁
κ −Eµ
AT µ
ℓA
)︁
.
(A.3)
For T µ = δT µ = 0 we thus have
δIH =
ϵH
8πGN
δ
∫︂
H
η κ.
(A.4)
On Σ0 and Σ1 the extrinsic curvature terms in (3.15a) cancel the terms proportional to δKi. We can
now read off the boundary momenta from the remaining coefficients of δeµ. In particular, separating the
trace of KAB from the shear identifies the momenta conjugate to ϱ2 and the conformal metric in Section 3.
The improvement dα in (3.34) makes a simultaneous local Lorentz transformation of the tetrad and spin
connection a degeneracy of the symplectic form on torsion free configurations [50].
With both null normals allowed to vary, the variations of ∇[aeµb] = 0 and F µνab are
∇[aδeµ
b] + δωµ
ν[aeν
b] = 0, δF µν
ab = 2∇[aδωb]
µν.
(A.5)
Writing hab = 2eµ(aδeµb) and h = gabhab, we use the torsion free connection in (A.5) to express the potential
θM + dα in metric variables [50],
(θ)abc =
ϵdabc
16πGN
(∇ehde −∇dh).
(A.6)
Writing the null normal as
ℓa = −exp(ψ)∇at,
(A.7)
we separate a change in its normalization from a change in its direction by setting υa = δℓa −ℓaδψ = −habℓb.
Indeed, ℓaυa = 0, and it is the angular part of υa that changes the direction. With qabhab = h −2naυa the
projection of (A.6) onto a cut then yields
θ
⃓⃓
H =
1
8πGN
δ(κη) + db + E,
(A.8)
with
16πGN E = η
[︃
σabhab −
(︃
κ + 1
2Θ(ℓ)
)︃
qabhab −2(ϖa + Θ(ℓ)na)υa + 2Θ(ℓ)δψ
]︃
,
(A.9)
where 16πGN b = (h −2δψ)µ + iυη. For habℓaℓb⃓⃓
H = 0,
δκ −κ δψ −ℓa∇a(δψ) = υa∇aψ + 1
2na∇a(hbcℓbℓc).
(A.10)
The boundary action thus cancels the exact variation of κη with the sign appropriate to the orientation of
the null boundary, yielding the symplectic current ω = δE + dδb [25].
A.2
Corners and edge modes
We saw in Section 3.2 that the corner charge K (y) is conjugate to a relative boost. To compute the brackets
of these variables with the radiative modes in (A.9), we first need to know what freedom remains in identifying
the null generators on the two null boundaries once their induced metrics agree at the corner. For HL and
HR intersecting at S, we write the induced metric on Hj as
qAB = ϱS(y)2v2
j ¯qAB,
(A.11)
where j = L, R, vj|S = 1 and ϱS(y) = ϱ|S. In these coordinates the induced metrics agree when ¯qL|S = ¯qR|S,
while the relative normalization of the two null generators can still vary through λ = −log |∂vL · ∂vR|.
Varying the angular identification also displaces the null generators on one null boundary relative to those
on the other. The momenta for these displacements depend on the normal connections ϖL, ϖR. The angular

<!-- PDF Page 56 -->

coordinates si
j(y) specify where the null generator labeled by y meets the cut, and their gradients form the
Jacobian of sj. Choosing the left sided null generators as coordinates sets sL = id, so the relative angular
identification Y = sR has momentum pi,
tL = ϱS(y)2(dλ + ϖL −ϖR),
(A.12a)
tR = ϱS(y)2(dλ −ϖL + ϖR),
(A.12b)
˜︁tji˚∇asi
j = tja,
(A.12c)
pi =
˜︁tRi
16πGN
.
(A.12d)
Together with the pair (K (y), λ), the two angular pairs (Y i, pi) account for the three corner degrees of
freedom and their momenta. Their coupling to the conformal metric on each null boundary follows from the
symplectic form in these coordinates.
On each null boundary we use the coordinates zj of (4.21a) and define ξj = δsj ◦s−1
j , so
δyzj = δzj −£ξjzj, δozj = δyzj −vj
2 δy log(ϱS(y)2) ∂vjzj.
(A.13)
Here δyzj removes the variation induced by changing sj, while δozj compares variations at the same area.
The Lie derivatives act on the conformal metric, then on its coordinates zj. Substitution in Ωyields [23,24]
Ω=
1
16πGN
∑︂
j=L,R
∫︂
S
ϵ0
[︃
δλ ∧δ(ϱS(y)2) + δ˜︁tji ∧δsi
j −1
2δy(ϱS(y)2) ∧gαβ ∂vjzα
j δyzβ
j
+ ϱS(y)2
∫︂bj
1
v2
j gαβ ∇vj(δozj)α ∧(δozj)βdvj
]︃
.
(A.14)
Along a curve zα(v) the covariant derivative of a variation Xα is
∇vXα = ∂vXα + Γα
βγ(∂vzβ)Xγ,
(A.15)
with Γαβγ determined by gαβ. For the three corner pairs we obtain [51]
Ω⊃
∫︂
S
ϵ0
[︁
δλ ∧δK (y) + δpi ∧δY i]︁
,
(A.16)
while the mixed terms in (A.14) couple ϱS(y)2 and sj to zj.
At an outer cut Cj = {vj = bj} the variation depends on how we specify its location. Fixing ϱ2
Cj
determines bj. Holding the affine coordinate u(b, z) fixed instead determines the displacement of the cut and
hence its area variation,
b2
j = ϱCj(sj)2|det(˚∇asi
j)|
ϱS(y)2
,
(A.17a)
δb = (∂uv)|v=b [δ[u(b, z)] −(δzu)(b)],
(A.17b)
δµC = [b2δ(ϱS(y)2) + 2ϱS(y)2b δb]ϵ0.
(A.17c)
The symplectic potential on the spacelike cap bounded by C contains
−
ϵC
8πGN
∫︂
C
log(−nC · ℓ) δµC,
(A.18)
where nC is the future unit normal of the cap and ϵC is its oriented sign.
A cut at fixed affine parameter can move in the area coordinate as we vary the fields. Its displacement Yu
enters the variation Xα of the conformal metric,
Yu = δyu −v δy log(ϱS(y)2)
2∂uv
, Xα = δy
uzα + Yu∂uzα.
(A.19)

<!-- PDF Page 57 -->

For a second variation δ′ we write X′α and Y ′
u for the same quantities. The contribution of the null boundaries
to the symplectic form is
ΩH (δ, δ′) =
1
16πGN
∑︂
j
∫︂
S
ϵ0
∫︂
ϱS(y)2v2 [X′
α∇uXα −Xα∇uX′α] du.
(A.20)
In addition to terms linear in the displacements Yu and Y ′
u, the integrand in (A.20) contains the mixed term
gαβY ′
u(∂uzβ)∇u(Yu∂uzα) −(δ ↔δ′).
(A.21)
At the corner, varying (3.27) yields the displacement entering (A.19),
δu(1, y) = δu(ϵ, y) + δ
[︃u∗(y)
pϵ,y
]︃
.
(A.22)
To find how the affine parameter of a cut at fixed v depends on the conformal metric, we vary the null
constraint Cℓ= 0. Writing u = u(1, y) + exp(Γ)s, we separate off changes in affine origin and normalization
by introducing f. Holding the area parameter fixed under variations, we obtain
f = (∂uv)[δu −δu(1, y) −(u −u(1, y))δΓ],
(A.23a)
δvz = δy
uz + f∂vz,
(A.23b)
δ log(∂uv) = −δΓ −∂vf −κvf,
(A.23c)
κv = −∂v log(∂uv) = v
4gαβ(∂vzα)(∂vzβ).
(A.23d)
Linearizing Cℓ= 0 yields
(︂
∂2
v −κv∂v + κv
v
)︂
f = v
2gαβ(∂vzα)∇v(δy
uz)β.
(A.24)
The corner data f(1) and (∂vf)(1) fix the coefficients of the two homogeneous solutions
v, v
∫︂v
1
dw
w2(∂uv)(w).
(A.25)
Including variations of radiative modes, we obtain
f(v) = vf(1) + G(v, 1)[(∂vf)(1) −f(1)] +
∫︂v
1
G(v, w)w
2 gαβ(∂wzα)∇w(δy
uz)β dw,
(A.26)
where
G(v, w) = vw(∂uv)(w)
∫︂v
w
ds
s2(∂uv)(s).
(A.27)
On a smooth null cone, (∂v¯q)ABδ¯qAB = 2gαβ(∂vzα)δzβ expresses the shear terms of (3.42) in these coordinates.
Varying the angular identification also yields the terms involving sj in (A.14).
For the null normals ℓp, ℓq on the intersecting null cones, we write kq = exp(Γq)ℓq. Then Γq = log(−ℓp ·
kq) −η, where η = log(−ℓp · ℓq). At fixed ℓp, ℓq, kq ↦→exp(s)kq implies Γq ↦→Γq + s. The two corner terms
therefore combine into one canonical pair, (K (y), λ −γ),
−K (y)δλ + K (y)δγ = −K (y)δ(λ −γ).
(A.28)
As for the angular coordinates, Y identifies the copies of S on Hp and Hq, so we match their area two forms
after pullback by Y . The clock on each null cone fixes its own ϱS,p or ϱS,q through (3.26d). With inward null
generators, the area elements and normal connections obey
Y ∗(ϱ 2
S,qϵ0,q) = ϱ 2
S,pϵ0,p, ϖp + Y ∗ϖq = dη.
(A.29)

<!-- PDF Page 58 -->

A.3
The null constraints
At a given affine parameter the area element depends on the shear integrated from the vertex. In using this
relation to define a clock it matters whether we vary the null data or merely reparametrize the same null
generator. For a choice of parameter v the constraint Cv = 0 generates the latter transformation, while the
momentum conjugate to ϱ2 in the symplectic potential is proportional to µ = κ + (∂vϱ2)/(2ϱ2). Including
the terms at the cuts in Θ∂, we have [53]
Θ =
1
8πGN
∫︂[︃
−µ δ(ϱ2) + ϱ2
2 gαβ ∂vzα δzβ
]︃
dv + Θ∂,
(A.30a)
Cv = ∂2
vϱ2 −µ(∂vϱ2) + ϱ2
2 gαβ(∂vzα)(∂vzβ) = 0.
(A.30b)
For affine u, Cu = ϱ2Cℓ.
A reparametrization generated by (8πGN)−1 ∫︁
fCv dv has charge [ϱ2∂vf −
f∂vϱ2]/(8πGN) at a cut [53].
We choose a parameter V satisfying µ = ∂v log(∂vV ) [67,68], and write ϱ2 = ϱ(V )2 and z = ζ(V ). With
˙ζα = ∂V ζα and ˙ζα = gαβ ˙ζβ, the constraint involves a second order differential operator,
Dϱ2 = ∂2
V + 1
2
˙ζα ˙ζα, Cv = (∂vV )2Dϱ2(ϱ2).
(A.31)
In the coordinate V the symplectic potential is
Θ =
∫︂
Cv
8πGN(∂vV ) δV dv +
1
16πGN
∫︂
ϱ2 gαβ ∂V ζα δζβdV + Θ∂
+
1
8πGN
[︃
ϱ2 δ log(∂vV ) −∂vϱ2
∂vV δV
]︃
∂
.
(A.32)
Thus Cv = 0 sets the momentum conjugate to V to zero in the interior, while the terms at the cuts still enter
the symplectic potential. To determine the variation of the area element we hold ϱ(V0)2 and (∂V ϱ2)(V0) fixed.
The linearized constraint then determines the area variation,
Dϱ2 δ(ϱ2) = −1
2ϱ2δ( ˙ζα ˙ζα),
(A.33a)
δ(ϱ2)(V ) = −1
2
∫︂V
V0
Gϱ2(V, s)ϱ(s)2δ( ˙ζα ˙ζα)(s)ds,
(A.33b)
Gϱ2(V, s) = ϱ(V )2ϱ(s)2
∫︂V
s
dt
ϱ(t)4 .
(A.33c)
The affine parameter u satisfies dV/du = cϱ for a positive normalization constant c, and hence ∆u =
c−1 ∫︁
dV/ϱ.
At fixed area element, the momenta πα conjugate to zα obey second class constraints whose Poisson
brackets act as a differential operator on δzα [23,81],
πα −
ϱ2
16πGN
gαβ∂vzβ = 0, (∆Cδz)α = −
ϱ
8πGN
gαβ∇v(ϱ δzβ).
(A.34)
The inverse along a null generator involves parallel transport P(v, w) from z(w) to z(v). Integration by parts
yields the boundary term
−
1
16πGN
[︁
ϱ2gαβ δzβ δ′zα]︁
∂,
(A.35)
which enters the boundary conditions together with δΘ∂from the cuts. With these contributions included
the kernel is
(∆−1
C )αβ(v, w) = −8πGN sgn(v −w)
2ϱ(v)ϱ(w)
Pα
γ(v, w)gγβ(z(w)) + kαβ
∂(v, w).
(A.36)

<!-- PDF Page 59 -->

The conditions at the cuts and corners in (A.14) fix k∂. On a null cone, ϱ2 = ϱS(y)2v2, so the coefficient of
parallel transport is −sgn(v −w)/(2K (y)vw). Configurations of the conformal metric at separated points
on one null generator thus have a nonzero reduced bracket [23]. To allow the area element to vary as well, we
must include δ(ϱ2) from (A.33b) in the symplectic form before taking its inverse.
For a variation U of the bulk degrees of freedom between cuts V−and V+, we solve for the area variation
with homogeneous data at V−and for b with homogeneous data at V+,
δU(ϱ2) = −D−1
ϱ2,−[ϱ2 ˙ζα∇V U α],
(A.37a)
δU(ϱ2)(V−) = (∂V δU(ϱ2))(V−) = 0,
(A.37b)
b = D−1
ϱ2,+[ ˙ζαU α],
(A.37c)
b(V+) = (∂V b)(V+) = 0.
(A.37d)
In terms of these solutions, the operator acting on U is
(DzU)α = (2ϱ2∇V + ∂V ϱ2)U α + ˙ζαδU(ϱ2) −∇V (ϱ2 ˙ζαb).
(A.38)
Pairing DzU with a second variation η yields the bulk integral in the symplectic form,
Ω(U, η) =
1
16πGN
∫︂V+
V−
ηα(DzU)αdV + Ω∂(U, η).
(A.39)
The contribution Ω∂includes all terms at V−, V+ from δΘ in (A.32). In terms of
w = U −b
2
˙ζ, y = δU(ϱ2) −b
2 ∂V (ϱ2),
(A.40)
the equation DzU = f then reduces to
∂2
V y = −1
2
˙ζαf α, (2ϱ2∇V + ∂V ϱ2)wα = f α −˙ζαy, ∂2
V b = ˙ζαwα,
(A.41)
with U = w + (b/2) ˙ζ. The initial conditions in (A.37b) then imply
y(V−) = −1
2(∂V ϱ2)(V−)b(V−), (∂V y)(V−) = −1
2
[︁
(∂2
V ϱ2)(V−)b(V−) + (∂V ϱ2)(V−)(∂V b)(V−)
]︁
.
(A.42)
Together with the boundary contribution Ω∂these conditions fix y(V−), (∂V y)(V−) and w(V−). For nonzero
δ(ϱ2)(V−) or (∂V δ(ϱ2))(V−) the homogeneous solution enters the boundary symplectic form Ω∂at V±. This
form also depends on variations of e|V−. It is thus the full symplectic form in (A.14) that determines
the brackets of bulk degrees of freedom and edge modes for arbitrary angular dependence, and hence the
normalization of the canonical variables used in Section 4.
B
Boundary terms in the Hamiltonian
Although we evaluate the Hamiltonian HΣ at the cuts in Section 3, the spin connection there depends on the
radiative modes between them. To use the Poisson brackets of Appendix A to generate time evolution, we
make this dependence explicit by solving the null constraints for the connection in terms of the conformal
metric and corner data. Translating a cut varies its embedding and hence its normal frame in the boundary
action. At an interior cut the two contributions cancel when the fields and normal frames match, since the
two sides induce opposite orientations.

<!-- PDF Page 60 -->

B.1
The Hamiltonian
On a null cone, qAB(v, y) fixes the shear, while the charge (3.47) for a displacement in t also depends on
derivatives along the other null normal, which we determine from corner data using the constraints. With the
tetrad of Appendix A in coordinates (t, v, yA) adapted to the intersecting null cones, we write the spacetime
metric near S as
ds2 = −F dt2 −2N dt dv + qAB(dyA + V Adt)(dyB + V Bdt).
(B.1)
Where the null boundary is expanding, we use area per unit solid angle to define a radial coordinate,
ϱ2 = ϱS(t, y)2v2, with ϱS(t, y) = ϱ(t, 1, y).
Since √det qAB d2y = ϱ2ϵ0, we can choose local angular
coordinates for which ϵ0 = d2y. In these coordinates it remains to determine N, V A, F from the null
constraints.
With ˚∇A the derivative operator compatible with qAB and f = −log N, we write K(n)
AB for the extrinsic
curvature along the other null normal n and obtain
KAB = 1
2∂vqAB = 1
2Θ(ℓ)qAB + σAB,
(B.2a)
NK(n)
AB = 1
2(∂t −£V )qAB −F
2N KAB,
(B.2b)
ηAB = NK(n)
AB −1
2ϑqAB,
(B.2c)
wA = −1
2N qAB∂vV B,
(B.2d)
µc = (∂t −V A˚∇A)f + ∂vF
2N ,
(B.2e)
n = 1
N
[︃
∂t −V A∂A −F
2N ∂v
]︃
,
(B.2f)
ϑ = NqABK(n)
AB,
(B.2g)
ϖA = wA −1
2
˚∇Af,
(B.2h)
where Θ(ℓ) = 2/v. The tensors σAB, ηAB are trace free. For ℓ= ∂v the inaffinity is (∂vN)/N, and we
normalize the transverse null normal by ℓ·n = −1. Here µc denotes a transverse component of the connection,
whereas µ = κ + (∂vϱ2)/(2ϱ2) in (A.30) involves derivatives along the null generators.
The ℓℓprojection of F µν = ΦµνρσBρσ is Rvv = 0, hence
∂vf = −σABσAB
Θ(ℓ)
.
(B.3)
The integration constant fixes the normalization of the affine parameter at the corner. Once f is known, the
constraint Cℓa = 0 in Section 3.5 determines the momentum ΠA = −2ϱ2wA and angular shift V A along each
null generator,
∂vΠA = ϱ2(︁
2˚∇BσB
A + ˚∇A∂vf −˚∇AΘ(ℓ) −Θ(ℓ)˚∇Af
)︁
,
(B.4a)
V A(v) = V A(v0) +
∫︂v
v0
N(s)
ϱ(s)2 qAB(s)ΠB(s)ds.
(B.4b)
Here ΠA(v0) and V A(v0) specify the momentum and angular frame at the corner, respectively, with angular
derivatives taken with respect to qAB.

<!-- PDF Page 61 -->

The other normal and transverse projections of F µν = ΦµνρσBρσ propagate the connection components
ηAB, ϑ, µc [54],
∂v(ϱ2ϑ) = −Nϱ2
[︃1
2R[q] −˚∇AϖA −ϖAϖA −Λ
]︃
,
(B.5a)
(∂vηAB)TF = 1
2Θ(ℓ)ηAB −1
2ϑσAB + N(˚∇(AϖB) + ϖAϖB)TF,
(B.5b)
∂vµc = σABηAB −1
2Θ(ℓ)ϑ + N
[︃
−1
2R[q] −1
4
˚∇Af˚∇Af + 3wAwA + wA˚∇Af
]︃
.
(B.5c)
Here the intersecting null boundary and its normal supply the initial values. Since Rabℓanb = −Λ, Λ enters
the equation for ϱ2ϑ directly and the one for µc through ϑ.
We can now use (B.2) to read off the coefficient F together with the time derivatives of qAB and f,
F = Nv [∂t log(ϱS(y)2) −˚∇AV A −ϑ],
(B.6a)
∂tqAB = £V qAB + 2ηAB + ϑqAB + F
N KAB,
(B.6b)
∂tf = µc −∂vF
2N + V A˚∇Af.
(B.6c)
Once qAB, N, V A are known, equations (B.5) for ϱ2ϑ, ηAB, µc are linear along each null generator. Their
values on one cut thus suffice to determine them along the adjacent null boundary.
On a solution of the constraints the terms proportional to Nϱ2 in (3.47) form a divergence. With
ϖA = wA −˚∇Af/2, the first equation in (B.5) reads
Nϱ2
[︃
−R[q] −1
2
˚∇Af˚∇Af + 2wAwA + 2Λ
]︃
= 2∂v(ϱ2ϑ) −2∂A(Nϱ2ϖA).
(B.7)
For a closed cut C, the angular divergence integrates to zero, so only the terms at v± survive. Including dα
from (3.34), we thus recover the surface charge (3.54). Translating a cut also varies the boundary action I∂M
through its boundary frame e.
B.2
Translating the boundary
We now evaluate the charge on the displaced null boundary. In the coordinates of (B.1) its new location
v = b(t, y) fixes the normal sa, which must satisfy sasa = 0 there. The corresponding null generator ma
has mt = 1 and mb∇bma = κmma. For na = d ma to be affinely parametrized the normalization must
compensate the inaffinity. In terms of the metric on the displaced boundary, these conditions read
sa = N∇a(v −b),
(B.8a)
ma = −gabsb,
(B.8b)
ma∇a log d = −κm,
(B.8c)
sasa = F + 2N(∂tb −V A˚∇Ab) + N 2qAB˚∇Ab˚∇Bb,
(B.8d)
m = ∂t + (N ˚∇Ab −V A)∂A + N 2qAB˚∇Ab˚∇Bb −F
2N
∂v,
(B.8e)
κm = ma∇a log N −∂v(sasa)
2N
,
(B.8f)
ma∇a log(dN) = ∂v(sasa)
2N
.
(B.8g)
Here ∂v(sasa) is evaluated at fixed b, ∂tb and ∂Ab. Specifying d on one cut fixes the normalization of na
along each null generator of the displaced boundary. If cL fixes the scale of the other null normal, the boost
angle is log(cLdN/2). For the affine coordinate r used below, the metric has the form (B.1) with r in place of
v and N = 1.

<!-- PDF Page 62 -->

Translating a cut also changes the limits of integration in the action. To see which surface terms this
entails, we evaluate the bulk action in the null coordinates of (B.1), keeping the total derivatives that arise
upon integration by parts. For the expansions and shears along the two coordinate directions we set
Θ(t) = (∂t −£V )ϱ2
ϱ2
,
(B.9a)
Θ(r) = ∂rϱ2
ϱ2 ,
(B.9b)
σt AB = 1
2[(∂t −£V )qAB −Θ(t)qAB],
(B.9c)
σr AB = 1
2(∂rqAB −Θ(r)qAB).
(B.9d)
Substituting the spin connection determined by ∇[aeµb] = 0 into the bulk action and writing the total
derivatives as ∂aLa, we obtain
Bµν ⋏F µν −1
2Bµν ⋏ΦµνρσBρσ = (L0 + ∆L0 + ∂aLa) dt ⋏dr ⋏d2y,
(B.10)
where
L0 = ϱ2 [︁
2σAB
t
σr AB −Θ(t)Θ(r) + R[q] + 2wAwA −2Λ
]︁
,
(B.11a)
∆L0 = (∂rϱ2)(∂rF) + F
[︃(∂rϱ2)2
2ϱ2
−ϱ2 σAB
r
σr AB
]︃
,
(B.11b)
Lt = 2(∂rϱ2),
(B.11c)
Lr = 2(∂tϱ2) −2∂A(ϱ2V A) −ϱ2(∂rF) −2F(∂rϱ2),
(B.11d)
LA = −2(∂rϱ2)V A.
(B.11e)
Here wA = −qAB(∂rV B)/2. On r = b(t, y) we use the null condition sasa = 0 to evaluate the boundary term
from the divergence,
saLa = 2(∂tϱ2) −2∂A(ϱ2V A) −ϱ2(∂rF) −F(∂rϱ2) + (∂rϱ2)qAB˚∇Ab˚∇Bb.
(B.12)
Since gtt = 0 in (B.1), we describe each spacelike cap Σi locally by t = τi(r, y). We choose wi = t −τi to
increase toward the future. With its future unit normal fixed by this choice, pulling the divergence in (B.10)
back to this cap brings in all three components,
Wi = (−∇awi∇awi)1/2 > 0, ni a = −∂awi
Wi
, La∂awi = Lt −Lr∂rτi −LA∂Aτi.
(B.13)
Writing λ = Lai∂a(dt ⋏dr ⋏d2y) for the corresponding three form, we thus obtain
I =
1
16πGN
[︃∫︂
M
(L0 + ∆L0)dt dr d2y +
∫︂
H
λ +
[︃∫︂
Σi
La∂awi dr d2y
]︃1
i=0
]︃
+ I∂M,
(B.14a)
IH =
1
8πGN
∫︂
dt
∑︂
s
ϵs
∫︂
Cs
ϱ2[κm + ma∇a log d]d2y.
(B.14b)
We orient H outward in the first line while in the second we use coordinates r = b(t, y) on each null boundary
and integrate over its cuts Cs at fixed t. In the boundary action (3.15a), the cap volume form and extrinsic
curvature are
ϵΣ = ϱ2Wi dr d2y, Ki = ∂a(ϱ2na
i )
ϱ2
.
(B.15)
The two cap integrals therefore combine with the divergence to yield the density La∂awi −2ϱ2WiKi in the
boundary terms. At ∂Σ0 and ∂Σ1 we then evaluate −ni · ℓs = ℓa
s∂awi/Wi for s = p, q, respectively, where the
joint at S preserves the relative normalization of the two null normals in (3.15a).

<!-- PDF Page 63 -->

When Σi deforms, we vary the pullback of each surface or joint integrand a by its embedding X, so
δ(X∗a) = X∗(δa + £χa),
(B.16)
with χ = δX ◦X−1. This includes the displacement of ∂Σi. We vary IH before imposing (B.8g). If two
subregions share this null boundary, matching identifies the integrands and their contributions then cancel by
opposite orientations.
For χ = δX ◦X−1 with χt = 0 near the cut C at r = b(t, y), the torsion free Noether charge of Section 3.4
yields
Qχ
⃓⃓
C =
1
16πGN
ϱ2 [︂
∂rχr −qAB(∂rV A)χB −qAC˚∇Cb ∂r(qABχB)
]︂
d2y.
(B.17)
The term ∂rχr generates a boost, while χA is the angular displacement of X along C. When we vary X at
fixed t, the symplectic potential contains the surface charge
∫︂
C
QδX◦X−1.
(B.18)
For a translation of the spacelike cap XT (Σ) at fixed canonical data ϕ, the charge enters the Hamiltonian
with the opposite sign,
−
∫︂
C
Q∂T XT ◦X−1
T .
(B.19)
For this deformation we use the covariant charge (3.50c), since ∂T XT can have a component along ∂t.
Equivalently, the pulled back first order fields vary as
δ(X∗Bµν) = X∗(︁
δBµν + £χBµν)︁
, δ(X∗ωµν) = X∗(︁
δωµν + £χωµν)︁
.
(B.20)
The extended potential is
Θ(X)
Σ
=
∫︂
Σ
(θ + iχL) +
∫︂
∂Σ
Qχ,
(B.21)
Here θ is the bulk symplectic potential with the improvement (3.34), and L is the first order Lagrangian.
In writing the potential this way we include δI∂M only once [13]. Since δ2 = 0 on the pulled back fields,
δχ+(1/2)[χ, χ] = 0, and the last integral contains the charge Qχ, which reduces to (B.17) for the displacement
at fixed t.
After gluing, we integrate the divergence in (B.10) in the original coordinate us of each null boundary
segment s. Its contribution to the symplectic potential is
1
16πGN
δ
[︄∑︂
s
ϵs
∫︂us,+
us,−
(︁
2∂usϱ2
s −ϱ2
s∂usfs
)︁
dus d2y
]︄
.
(B.22a)
When the cuts Cs move, their velocities ˙us in the coordinates us enter the Hamiltonian through
−
1
16πGN
∑︂
s
ϵs
∫︂
Cs
˙us
(︁
2∂usϱ2
s −ϱ2
s∂usfs
)︁
d2y.
(B.22b)
Equation (B.22) accounts for the null segments, while the terms on the spacelike caps and their joints enter
through (B.14a). The terms involving δe on adjacent null boundaries remain when ∂usfs = 0.
B.3
The reduced Hamiltonian
The term −ΘT (∂T ιT ) in (3.53b) accounts for the change in the embedding ιT of the reduced data as we
deform ΣT = XT (Σ) at fixed ϕ. On this slice the spin connection enters (3.47) through
ωT = i∂T XT ◦X−1
T ω.
(B.23)

<!-- PDF Page 64 -->

We include the cap and joint terms in (B.14a) and vary the embedding as in (B.21) before setting CA = 0 or
κs = 0. At fixed ϕ, the boundary terms [BS]Tf
Ti in the action shift ΘT by δBS and H by −∂T BS in (3.53b).
For two null boundaries joined at S, the shift δBS appears explicitly in the symplectic potential (3.66).
After subtracting [BS]Tf
Ti from the action, we have Υ = 1
2δ log |cL/d| in (3.42a), where the normalization
factors cL and d of the null normals depend on the metric and on the location r = b(t, y) of the boundary.
When we translate an intermediate cut, the displacements on the two sides must also preserve the matching
there. Thus the map ιt in (3.53b) is constrained even after we identify configurations related by simultaneous
gauge transformations. For an angular displacement, the counterpart of the boost charge in Section 3 for the
canonical pairs (qi, Πi) and (K (y), ΠK ) is
∫︂
S
ϵ0
[︄∑︂
i
Πi£ξqi + ΠK ∂A(K (y)ξA)
]︄
.
(B.24)
C
Representations of the algebra of observables
The relations of Section 4 determine products of SI(F) before we specify any state. Choosing a positive
normalized state ω supplies the inner product ⟨a|b⟩= ω(a†b) with which we represent SI(F) on physical
states and sum over intermediate states when we glue. For a causal diamond we can then identify which
states enter the equilibrium trace once we impose the boundary condition on the clock.
C.1
Physical inner product
A change of boundary variables acts on a preparation by a unitary that includes the phase from the boundary
action. To follow this phase through two successive shifts at fixed cosmological constant, we restrict the
variation of the Lagrange multiplier by ϵµνρσφµνρσ = 0 and include I∂M in the action whenever a shift
reaches a cut. For states on the cap Σt, the unitary Vji(t) implements the change from boundary variables i
to j. Since I + F s + ∆sI = (I + F)s, changing variables on Σta and Σtb yields
UI+F s+∆sI(tb, ta) = Vji(tb) UI+F (tb, ta) Vji(ta)−1.
(C.1)
In particular, (4.2d) sets SI(∆sI) = ˆ︁1 for a shift supported in the interior, whereas a shift at an outer
boundary acts on the edge modes there and thus enters the identification of boundary states. For successive
shifts s from i to j and s′ from j to k,
∆s+s′I = (∆sI)s′ + ∆s′I.
(C.2)
Applying (C.1) twice yields
UI+F s+s′+∆s+s′I(tb, ta) = Vkj(tb)Vji(tb) UI+F (tb, ta) Vji(ta)−1Vkj(ta)−1.
(C.3)
For a change of reference action by V , the admissible deformations of I + V are precisely those F for
which V + F is admissible for I. The relative S matrix RV of Section 4 identifies the two algebras [57,59],
βI,V (SI+V (F)) = RV (F).
(C.4)
For ϕ ↦→ϕ + s with s vanishing near the boundary, applying (4.2d) to V + F yields
∆s(I + V ) = ∆sI + V s −V, RV (F s + ∆s(I + V )) = RV (F).
(C.5)
When s reaches an outer boundary we include its action on the boundary state, along with its phase, in
comparing amplitudes via (C.4). Thus a state ωI for the original action corresponds to the pullback state
ωI+V for the deformed action.

<!-- PDF Page 65 -->

Consequently, for a normalized state ω, the change of reference action in (C.4) preserves the physical
inner product (4.16) and hence its null states [32],
ωI+V = ωI ◦βI,V , ⟨a|b⟩ωI+V = ⟨βI,V (a)|βI,V (b)⟩ωI.
(C.6)
Since βI,V preserves products and is onto, |a⟩↦→|βI,V (a)⟩extends to a unitary between the two Hilbert
spaces, with a and βI,V (a) acting identically on corresponding states. Time evolution likewise preserves null
states by (4.18). In a causal diamond, ρD is strictly positive on HD by (5.39a), so Tr(ρDQ†Q) = 0 precisely
when Q annihilates every state in HD. For a product of insertions Q this criterion applies to the product
itself, with its intermediate states summed as in (C.21).
Under a change of boundary variables, a state on Σt acquires the phase exp(iχt/ℏ) from (3.53a). At an
intermediate cap the adjacent factors in (C.1) cancel as Vji(t)−1Vji(t) = ˆ︁1 and only the identifications at the
outer boundaries survive gluing.
C.2
Weyl ordering and contact terms
To obtain the contact terms in (4.28) we vary Uj with respect to j, holding the canonical coordinates ϕ fixed.
The boundary data hj = ιj,t(ϕ) still varies on the constraint surface since ιj,t depends on j. We therefore
evaluate the tetrad and metric on the same hj when differentiating Hc[j] in (3.53b).25
For a deformation F =
∫︁
ft dt of I0, suppose Q(ft) is bounded, self adjoint and strongly continuous with
∫︁
∥Q(ft)∥dt < ∞. The time evolution operator on KA is
U(tb, ta) = T exp
[︃i
ℏ
∫︂tb
ta
Q(ft) dt
]︃
.
(C.7)
Differentiating Uj at j = 0 thus inserts the operator
ˆ︁
O1(t) = −∂j ˆ︁H[j](t)
⃓⃓⃓
j=0
(C.8)
between U0(tf, t) and U0(t, ti), as in Section 4.3. For functions f, g of smeared canonical variables, Weyl
ordering expresses the product of their operators as [61],
Q(f)Q(g) = Q(f ⋆g), f ⋆g = f exp
[︃iℏ
2
←−δ IJIJ−→δ J
]︃
g.
(C.9)
To evaluate eˆ︁Ξy(v), let x denote the phase space function obtained by multiplying the factors in (4.22) with
the indicated ordering using (C.9), so that ˆ︁Ξy(v) = Q(x). Order by order,
e
ˆ︁Ξy(v) = Q(1 + x + 1
2x ⋆x + 1
3!x ⋆x ⋆x + · · · ).
(C.10)
To now justify the norm limit in (5.6), let QΞ∗denote the quadratic form (4.27) with ˆ︁Ξy(v) replaced by
min(ˆ︁Ξy(v), Ξ∗). At positive corner area, ˆ︁a has trivial kernel. Indeed, if ˆ︁aψ = 0, positivity of ˆ︁ϱS(y) implies
ˆ︁ϱS(y)ψ = 0 for almost every y. The area normalization in (4.25) then yields A ∥ψ∥2 = 0, hence ψ = 0. It
follows that ˆ︁a−1/2 has dense domain, on which the same normalization yields
(1 −ϵ)A ∥ˆ︁a−1/2ψ∥2 ≤QΞ∗[ψ] ≤(1 −ϵ)A eΞ∗∥ˆ︁a−1/2ψ∥2.
(C.11)
Thus QΞ∗is closed and defines the positive self adjoint operator ˆ︁¯u∗(Ξ∗). As we raise Ξ∗, the quadratic forms
QΞ∗increase to the integral Q in (4.27).
For any normalized incoming state |ψ⟩, write ψ(u) and Ψ(u) for the wavefunctions in the spectral
representation of ˆ︁¯u∗(Ξ∗). Completing the square in the integrand of (5.5) yields
∥Ψ(u) −ψ(u)∥2 + u
L∥Ψ(u)∥2 =
(︂
1 + u
L
)︂⃦⃦⃦⃦Ψ(u) −
L
L + uψ(u)
⃦⃦⃦⃦
2
+
u
L + u∥ψ(u)∥2.
(C.12)
25For two tetrad variations the contact term in (4.28) is −Q(∂jr∂jsHc)|0 in the interaction picture [58,59].

<!-- PDF Page 66 -->

At fixed L, monotone convergence for closed quadratic forms determines the norm limit as Ξ∗→∞. If M is
the closure of the domain of Q, with PM the projection onto M and the clock acting on M, the resulting
wavefunction is
L(L + ˆ︁¯u∗(Ξ∗))−1ψ −→ΨL = L(L + ˆ︁¯u∗)−1PMψ.
(C.13)
Its projections onto finite readings extend by zero on M ⊥[82, Theorem 4.2].
Integrating uL2/(L + u)2 ≤L/4 over the clock readings in PMψ bounds Q[ΨL]. Taking the inner product
of (ˆ︁1 + ˆ︁¯u∗/L)ΨL = PMψ with ΨL then relates the integral to the overlap with ψ,
Q[ΨL] ≤L
4 , ∥ψ −ΨL∥2 + Q[ΨL]
L
= 1 −⟨ψ|ΨL⟩.
(C.14)
As L →∞, |ΨL⟩→PM|ψ⟩, so 1 −⟨ψ|ΨL⟩tends to ∥(ˆ︁1 −PM)|ψ⟩∥2.
For the finite set L of reduced canonical pairs, Fourier transformation of the density matrix in (4.7) with
respect to the difference of its configuration space arguments at fixed midpoint q yields
WΩA (q, p) =
∏︂
j∈L
1
πℏexp
[︄
−(qj −q0
j )2
2(∆qj)2
−2(∆qj)2(pj −p0
j)2
ℏ2
]︄
.
(C.15a)
For almost every (q, p) with respect to (C.15a), the reduced fields ι(q, p) in (3.45) have a conformal metric
smooth in v up to S. Thus ¯u∗(Ξ∗) increases to the finite reading (5.8). Monotone convergence in Ξ∗followed
by dominated convergence in L, with majorant WΩA , yields
sup
Ξ∗>0
∫︂
dq dp WΩA (q, p)
¯u∗(Ξ∗)
L + ¯u∗(Ξ∗) =
∫︂
dq dp WΩA (q, p)
¯u∗
L + ¯u∗
→0.
(C.15b)
For higher orders at fixed GN we choose a closed ball about the spherical data ϕ0 = (q0, p0) on which the
incoming null cones remain smooth with ∂uϱ > 0 up to S. At fixed resolution Ξy(v) is bounded on this ball,
so once Ξ∗exceeds its maximum the focusing limit drops out of the local expansion. At fixed L let un and
fn denote the coefficients of ℏn in the Weyl expansions of the clock and of f in (5.10) on this ball. With
u0 = ¯u∗, the Weyl product (C.9) in that identity yields
f1 =
L u1
(L + ¯u∗)2 ,
(C.15c)
fn =
1
L + ¯u∗
⎛
⎝un −


(︄
n
∑︂
m=0
ℏmum
)︄
⋆
n−1
∑︂
j=0
ℏjfj


ℏn
⎞
⎠, n ≥1.
(C.15d)
Here [·]ℏn denotes the coefficient of ℏn. Every derivative of (L + ¯u∗)−1 contains an inverse power of L + ¯u∗,
and every fixed derivative of un is bounded on the ball. Induction in (C.15d) therefore bounds fn and each
of its fixed derivatives there by a constant times 1/L.
The Taylor coefficient with 2m fluctuations in fn−m carries 1/(2m)!. After contraction with its symmetric
derivatives, the (2m)!/(2mm!) Wick contractions have equal weight. With ∂I = ∂/∂ϕI and the propagator
ΣIJ in (5.13), this yields
[︁
1 −⟨ΩA |ΨL⟩
]︁
ℏn =
n
∑︂
m=0
1
2mm!
[︃(︃ΣIJ
ℏ∂I∂J
)︃m
fn−m
]︃
ϕ=ϕ0
= O(L−1).
(C.15e)
For the first term in (5.16), we use operator monotonicity of u/(L + u) = 1 −L/(L + u) for u ≥0 in (5.15).
This yields
⟨︃
ˆ︁¯u∗(Ξ∗)
L + ˆ︁¯u∗(Ξ∗)
⟩︃
ΩA
≤
⟨︃
(1 −ϵ)A
(1 −ϵ)A + Le−Ξ∗ˆ︁a
⟩︃
ΩA
.
(C.16a)
At Ξ∗= 1
2 log(L/b) the integrand against the spectral measure of ˆ︁a is bounded by one and tends to zero for
every a > 0. Since ˆ︁a has trivial kernel at positive A by the argument for (C.11), dominated convergence
applies even when the corner area density is correlated with radiative modes.

<!-- PDF Page 67 -->

Substituting the conformal metric (4.21) on the reduced fields h = ι(ϕ) into (3.26c), then using (3.26b),
we obtain
Ξy(1; ϕ) = 1
4
∫︂1
ϵ
v
[︂
(∂vz1)2 + e2z1(∂vz2)2]︂
dv = log
(︃
pϵ,y
∂uϱ|v=1
)︃
.
(C.16b)
As we increase Ξ∗above 1
2 log(L/b) at fixed L, the classical clock (3.27), (3.28) is unchanged unless the
focusing on some null generator exceeds 1
2 log(L/b). Monotonicity of the reading in Ξ∗then implies
0 ≤
L
L + ¯u∗( 1
2 log(L/b)) −
L
L + ¯u∗(Ξ∗) ≤1{maxy∈S Ξy(1;ϕ)> 1
2 log(L/b)}.
(C.16c)
For any δ > 0 we choose a compact set K in the regular domain of ι(q, p) carrying at least 1 −δ of the
measure (C.15a). At fixed resolution Ξy(1; ϕ) in (C.16b) attains a finite maximum on K × S by continuity.
Once 1
2 log(L/b) reaches this maximum, the integral over the subset in (C.16c) receives contributions only
from outside K, so
L ≥b exp
[︃
2
max
ϕ∈K, y∈S Ξy(1; ϕ)
]︃
=⇒
∫︂
maxy∈S Ξy(1)> 1
2 log(L/b)
dq dp WΩA (q, p) ≤δ.
(C.16d)
Since K is independent of Ξ∗and δ is arbitrary, the classical integral of the difference in (C.16c) tends to
zero uniformly for Ξ∗≥1
2 log(L/b).
For (5.19) we need this estimate only for ΩA . To see how it extends to occupation number states, we
displace the center of mode j by a real valued coherent amplitude α. Choosing the phase so that ⟨ΩA |Ωα⟩> 0,
we have
eα2/2|Ωα⟩= eαa†
j|ΩA ⟩.
(C.17)
The finite differences defining the nth derivative at α = 0 converge in norm to (a†
j)n|ΩA ⟩. If 1 −⟨ψ|ΨL⟩
tends to zero as L increases for each nearby displaced wavefunction ψ, (C.14) implies that each belongs to M.
Since M is closed, it also contains their derivatives. Mixed derivatives in finitely many modes then yield
every occupation number state in (4.10a), so under the same estimate the domain of (4.27) is dense in KA .
C.3
Boundary operators
To construct the rank one operators of Section 4.2, we work at fixed corner area on the Hilbert space KA
before imposing PD. It suffices to realize a rank one operator on n canonical pairs tensored with the identity
on the remaining modes, since the projections in (C.20) converge on every state in KA as n →∞. In the
canonical coordinates ϕI of Section 4, with CA ◦ιt = 0, we therefore deform the reduced action by Fλ,f for
real valued f ∈S(R2n) and a smooth real valued j of compact support. To isolate the operator due to f
when I = I0 + V , we form Yf(λ) from the two relative S matrices. The factors of SI0(V )−1 in (C.4) cancel in
this product. On the incoming Fock space KA , the time ordered exponential of Appendix C.2 represents
SI0(Fλ,f). We denote this operator by ˆ︁Yf(λ). Since j(t) multiplies the same bounded operator Q(f) at every
t, time ordering is immaterial and
∫︁
j(t) dt = 1 yields
Fλ,f = λ
∫︂
j(t)f(q(t), p(t)) dt,
(C.18a)
Yf(λ) = SI(−V )−1SI(Fλ,f −V ),
(C.18b)
βI0,V (Yf(λ)) = SI0(Fλ,f),
(C.18c)
ˆ︁Yf(λ) = exp
[︃iλ
ℏQ(f)
]︃
.
(C.18d)

<!-- PDF Page 68 -->

To realize |u⟩⟨v| we take u, v to be Schwartz functions of the first n configuration variables. Weyl quantization
then yields
fuv(q, p) =
∫︂
dny e−ip·y/ℏu(q + y/2)v∗(q −y/2),
(C.19a)
Q(fuv) = |u⟩⟨v| ⊗ˆ︁1>n,
(C.19b)
|u⟩⟨u| ⊗ˆ︁1>n =
ˆ︁1 −ˆ︁Yfuu(πℏ)
2
, ∥u∥= 1.
(C.19c)
To realize the generally complex fuv using real valued deformations, we couple Re fuv and Im fuv separately.
For the Gaussian state |ΩA ⟩of Section 4.2 and operators ˆ︁a,ˆ︁b in the algebra generated by these deformations,
EN =
⨂︂
j≤N
|Ωj⟩⟨Ωj| ⊗ˆ︁1>N −→|ΩA ⟩⟨ΩA |, span{ˆ︁a|ΩA ⟩} = KA .
(C.20)
On a product vector with only finitely many factors different from |Ωj⟩, EN acts as |ΩA ⟩⟨ΩA | for all
sufficiently large N. Such products span a dense subspace of KA , and ∥EN∥= 1, so the convergence holds in
norm on every state. The products ˆ︁a|ΩA ⟩⟨ΩA |ˆ︁b† thus generate the rank one operators used in (4.11).
On KA , the reflected amplitude in (5.23) assigns zero norm precisely to ker PD(A ), since the weight
exp[−A /(4GNℏ)] is strictly positive. Each class [ξ] ∈KA / ker PD(A ) is thus represented by PD(A )ξ. For
the pure state on A subsequently chosen in Section 4.2, the inner product (4.16) embeds KA isometrically in
Hω. For boundary operators X, Y ∈πω(A), we restrict clock readings only on external states when evaluating
a matrix element of their product XY . Between Y and X we therefore insert a resolution of identity on KA
for insertions that preserve area and on Hω in general, so that
PDXY PD = (PDXPD)(PDY PD) + PDX(ˆ︁1 −PD)Y PD.
(C.21)
Since EN converges to |ΩA ⟩⟨ΩA | on every state, multiplication by the bounded operators PDˆ︁a and ˆ︁b†PD
preserves this limit, so
lim
N→∞PDˆ︁aENˆ︁b†PD = PDˆ︁a|ΩA ⟩⟨ΩA |ˆ︁b†PD.
(C.22)
These rank one operators generate all bounded operators on PD(A )KA .
D
Fluctuations about the classical solution
The backreaction of gravitons in Section 6.2 depends on the state on Σ0 through the boundary conditions for
the graviton two point function. We obtain this propagator here from the first order action, including the
boundary term for that state. With a graviton operator on each side of S, the same calculation lets us check
the boost dependence of Gσ after gluing in Section 5.2. At one loop we also bound the number of graviton
states allowed by focusing.
D.1
One loop determinant
Evaluating (3.53a) at nonzero j, we write the action in canonical coordinates on the Schwinger Keldysh
contour C. With Ω0 = δθ0, the action and its Hessian at the stationary point ϕj take the form
Ij[ϕ] =
∫︂
C
dt [pk ˙qk −Hc[j](ϕ, t)] + I∂,j,
(D.1a)
(Kj)IJ(t, t′) = [(Ω0)IJ∂t −δIδJHc[j]] δC(t −t′) + (K∂,j)IJ(t, t′),
(D.1b)
Symmetrizing pk ˙qk on each branch, we include 1
2[pkqk]tb
ta in the boundary action. The boundary action also
includes the initial density operator and the inner product on Σ1, where we join the two branches. Its second

<!-- PDF Page 69 -->

variation K∂,j, together with the surface terms from integration by parts, thus fixes the boundary conditions
for K−1
j
. The contour and the state fix the phase of the determinant, so normalizing at j = 0 yields
W[j+, j−] = ∆j
(︃
Ij[ϕj] + iℏ
2 TrC log Kj −iℏlog µ0,j
)︃
+ O(ℏ2).
(D.2)
Here ∆jf = f[j] −f[0] and µ0,j = µj[ϕj]. For independent sources on the two branches,
W[j+, j−] = −iℏlog Z[j+, j−].
(D.3)
Unitarity implies Z[j, j] = 1. Weyl ordering introduces no correction linear in ℏto the classical function
inserted in the integral.
To evaluate the one loop determinant in first order variables, we vary the independent fields about a
classical solution according to (B, ω, Φ) ↦→(B, ω, Φ) + ε(b, δω, φ) and keep the coefficient of ε2,
I(2)
M =
1
64πGN
∫︂
M
[︁
2bµνab∇[cδωµν
d] + 2Bµνabδω[c
µ
ρδωd]
ρν
−1
2bµνabΦµν
ρσbρσ
cd −bµνabφµν
ρσBρσ
cd
]︁
dxa ⋏dxb ⋏dxc ⋏dxd + I(2)
∂M.
(D.4)
With ϵµνρσφµνρσ = 0, δφI(2)
M = 0 imposes the linearization of (3.4). We can therefore eliminate δω using
the linearized torsion equation of Section 6.2 and write the result as I(2)
M [h, δe] with hab = 2eµ(aδeµb). The
boundary frame e must vary along with the bulk fields.
For two independent variations hab = δhgab and kab = δkgab, with k = gabkab and Eab = Gab + Λgab, we
have
δkδhI = −
1
16πGN
∫︂
M
ϵ hab
(︃
gacgbdE(1)
cd [k] + 1
2kEab −2kc(aEb)
c
)︃
+ δk
[︃∫︂
∂M
θg(h) + δhI∂M
]︃
.
(D.5)
Thus the boundary conditions for the inverse of the bulk operator in (D.5) follow from the surface integral
together with the second variation of I∂M in (3.15a). This includes the displacement of each boundary as
in (6.8). Then, on a vacuum solution Rab = Λgab, only the term with E(1)
ab [k] contributes to the bulk Hessian
in (D.5) [80]. On a classical solution with j ̸= 0, the terms proportional to Eab in (D.5), variations of F[j]
and the constraint terms also contribute. Furthermore, at fixed j, the fields h = ιj,t(ϕ) satisfy CA ◦ιj = 0, so
their variations are tangent to the constraint surface. At a stationary point of I ◦ιj we have δI = −λAδCA
so for fixed canonical variations δ, δ′, differentiating CA ◦ιj = 0 twice then yields
δ′δ(I ◦ιj) =
(︃δ2I
δh2 + λA δ2CA
δh2
)︃
(δh, δ′h).
(D.6)
Here I includes F[j] and the boundary state. Evaluating the quadratic form in parentheses on δIh and δJh
yields the components (Kj)IJ of the canonical Hessian.
It remains to include the measure in these coordinates. On a smooth nondegenerate region satisfying (3.4)
it takes the form
dµϕ = Dh δ(C(2))
√︂
| det{C(2), C(2)}| δ(C(1))δ(G)| det{G, C(1)}D|.
(D.7)
Here C(1) and C(2) denote first class constraints and second class constraints, G = 0 is the gauge condition,
and { , }D is the Dirac bracket after imposing C(2) = 0 [83]. In the canonical coordinates ϕ this reduces to
the Liouville measure, including the pairs at the corners. What the change of variables to ϕ preserves is the
combination µ0,j(detC Kj)−1/2, since the Jacobians in the measure and determinant cancel. In particular,
integrating out η with invertible Hessian Kηη yields the Hessian for the remaining fluctuations and a factor
in µ0,j, respectively,
Kj = Kϕϕ −KϕηK−1
ηη Kηϕ, (det Kηη)−1/2.
(D.8)
For the spin connection this is precisely the step that produced I(2)
M [h, δe], including the variation of the
boundary frame.

<!-- PDF Page 70 -->

To insert the metric at p we quantize gab(p), including its dependence on the boundary frame e(ϕ), and
use (C.9) for products. The j dependence of ιj,t and χj,t at fixed ϕ enters the contact term ˆ︁
O2 in (4.28). The
one loop contribution to δ′δW in (D.2) is
iℏ
2 TrC
(︁
K−1
j
δ′δKj −K−1
j
δ′KjK−1
j
δKj
)︁
−iℏδ′δ log µ0,j.
(D.9)
Here the derivatives with respect to j also act on ϕj and I∂,j. In particular (iℏ/2) TrC(K−1
j
δ′δKj) is the
contact term required by (4.28).
To obtain ⟨∆ϕI⟩to first order in ℏ, we need Ij through cubic order and µj[ϕ] through first order about
ϕj. With integrals over C understood,
⟨∆ϕI⟩= iℏ(K−1
j
)IJ
[︃δ log µj[ϕ]
δϕJ
−1
2(K−1
j
)KL
δ3Ij
δϕJ δϕK δϕL
]︃
ϕj
+ O(ℏ2).
(D.10)
Consequently the expectation value of a Weyl ordered observable is
⟨Q(O)⟩= O(ϕj) + (δIO)(ϕj)⟨∆ϕI⟩+ iℏ
2 (δIδJO)(ϕj)(K−1
j
)IJ + O(ℏ2).
(D.11)
The derivative of log µj in (D.10) accounts for the variation of the reduced measure on the contour.
The Schwinger Keldysh effective action [79], obtained by the Legendre transform in sources for the
canonical variables, has the expansion
ΓC[¯ϕ] = Ij[¯ϕ]
⃓⃓
j=0 + ℏΓ(1)
C
+ O(ℏ2), δΓ(1)
C
= i
2 TrC(K−1δK) −iδ log µ0.
(D.12)
With (6.12), stationarity of the effective action, δΓC = 0, thus recovers the semiclassical Einstein equations
(6.13).
D.2
Corner boosts and two sided graviton correlators
Section 5.2 uses the fact that boosting the normal frame on just one side of S changes a graviton two point
function across the cut. To determine this change, we evaluate the boost generated by ˆ︂
A /(8πGN) first on
σAB in a freely falling local Lorentz frame and then on the intermediate states over which we sum when we
close the cut.
To glue the normal frames (ℓa
R, na
R) and (ℓa
L, na
L) at S, we integrate over the rapidity α of the intermediate
normal frame. On a state |s⟩with ˆ︂
A |s⟩= 4GNℏs|s⟩, a boost of rapidity Γ acts by exp[iΓs/(2π)]. Composing
the boosts from ΓL to α and from α to ΓR yields
∫︂
R
dα
4π2 e i[sR(ΓR−α)+sL(α−ΓL)]/(2π) = δ(sR −sL) e isR(ΓR−ΓL)/(2π).
(D.13)
Thus the two areas must agree, sR = sL, but the amplitude still depends on the relative boost ΓR −ΓL. To
determine how this enters Gσ, we take a trace free radiative perturbation hAB of the shear free congruence in
Section 5.2. In the observer’s affine parameter u we have σ(1)
AB = ∂uhAB/2 to linear order, so to leading order
in d/b (see (5.25) and (5.28c)),
Gσ(u, u′) = 1
8∂u∂u′ ⟨{hAB(u), hAB(u′)}⟩.
(D.14)
In a transverse basis parallel transported along each null generator, the smearing functions of Section 5.2 are
f AB
L,R(u, y) = f AB(u ± d, y), with supp f in |u| < ∆u. To compute the two point function of ˆ︁σfL and ˆ︁σfR at
leading order, we rescale ∆ϕa ↦→λ∆ϕa on each half a = L, R and keep the coefficient I(2)
a
of λ2 in the action
and the coefficient of λ in each insertion σfa. By (5.20), the states PDπω(X)|ψ⟩span a dense subspace of
HD. Using an orthonormal basis obtained from these states, we insert a resolution of identity at the cut.
The external preparation Cb fixes the weight at each area, including the factor fb(ˆs)1/2. In the unnormalized

<!-- PDF Page 71 -->

amplitude at quadratic order we integrate once over the data ∆h on Σ1 and S in (5.23). For the ordering
exp(ijLˆ︁σfL) exp(ijRˆ︁σfR) this yields
Z(jL, jR) =
∫︂
D∆h
∏︂
a=L,R
[︁∫︂
∆h
D∆ϕa e iI(2)
a
/ℏ+ija(δIσfa)∆ϕI
a]︁
.
(D.15)
After matching at S, the bulk and boundary terms on the two oriented halves add to a single quadratic
action,
I(2)
L
+ I(2)
R
= 1
2∆ϕI(K0)IJ∆ϕJ.
(D.16)
Completing the square with the Hessian K0 in (D.1b) at jL = jR = 0 yields the same factor (detC K0)−1/2 in
Z(jL, jR) and Z(0, 0). Since shear vanishes on the background, the logarithm of the normalized amplitude is
quadratic in jL, jR,
log Z(jL, jR)
Z(0, 0)
= 1
2
∑︂
a,c=L,R
jajc
∂2 log Z
∂ja ∂jc
⃓⃓⃓⃓
0
= −iℏ
2
∑︂
a,c
jajc(δIσfa)(K−1
0 )IJ(δJσfc).
(D.17)
Here we evaluate the derivatives at jL = jR = 0. For real valued smearing functions the two orderings are
complex conjugates, so taking the real part yields Gσ,
1
2⟨{ˆ︁σfL, ˆ︁σfR}⟩= −Re ∂2 log Z
∂jL ∂jR
⃓⃓⃓⃓
0
= Re
[︁
iℏ(δIσfL)(K−1
0 )IJ(δJσfR)
]︁
.
(D.18)
We implement ℓa
R ↦→eηℓa
R in (D.17) by transforming σfR while keeping σfL fixed. On a flat null plane the
radiative symplectic form fixes the positive frequency measure of σAB to be proportional to ω dω [24,68].
With the transverse smearing of Section 5.2, the freely falling vacuum at u ̸= u′ therefore has
Gσ,0(u, u′) = c⊥lim
τ↓0
∫︂∞
0
ωe−τω cos[ω(u −u′)] dω = −
c⊥
(u −u′)2 ,
(D.19)
where c⊥> 0 includes the transverse smearing and both polarizations. We choose a polarization for which the
correlator in (5.29) changes under the boost. For this choice, the two graviton insertions commute since their
supports are disjoint and [ˆ︁σ(1)
AB(u), ˆ︁σ(1)
CD(u′)] is proportional to ∂uδ(u −u′) at this order. We may therefore
use (D.17) at fixed jL, jR to evaluate (5.33) in the freely falling vacuum. Writing Gac = 1
2⟨0|{ˆ︁σfa, ˆ︁σfc}|0⟩for
a, c ∈{L, R}, we obtain
⟨0| ˆ︁
O|0⟩= exp[−(j2
LGLL + j2
RGRR)/2] sinh(jLjRGLR).
(D.20)
A relative boost preserves GLL and GRR but deforms GLR by (5.29), so δη ̸= 0 for suitable jL, jR.
Since the background is shear free, this same contraction determines ⟨σABσAB⟩in the Raychaudhuri
equation (3.25e) through one loop.
In particular the derivatives in (D.14) act at separated points as
in (6.14). We subtract the local vacuum singularity before taking coincidence in both the affine and transverse
coordinates, then integrate against the transverse smearing function [33,63]. The local curvature terms agree
under both approaches to S. If boosting ℓa
R at fixed ℓa
L preserved Gσ, subtracting (D.19) would require
d2[︁
(Gσ −Gσ,0)(−d, d) −eη(Gσ −Gσ,0)(−d, eηd)
]︁
= c⊥
4 tanh2(η/2).
(D.21)
Both subtracted two point functions have a finite coincidence limit at S, so the left hand side vanishes as
d →0 for fixed η ̸= 0. This is incompatible with the positive right hand side. At finite separation, the ratio
in (5.29) measures the same change in Gσ.
To evaluate the same boost on intermediate states in (5.31), we pair |i⟩with its conjugate |i∗⟩on the
oppositely oriented copy of S, so the sum computes an expectation value in
|ΨP ⟩=
∑︁
i Cb|i⟩⊗|i∗⟩
√︂
Tr(PC†
bCb)
.
(D.22)

<!-- PDF Page 72 -->

Since an overall phase drops out of ⟨ˆ︁
O⟩, we are free to multiply the boosted state by e−iηs0/(2π) for any s0.
Writing ˆs∗for the area in units of 4GNℏon the conjugate copy of S, we can therefore use |eix −1| ≤|x| to
bound the distance between the two states,
⃦⃦⃦
(︁ˆ︁1 ⊗eiη(ˆs∗−s0)/(2π) −ˆ︁1
)︁
|ΨP ⟩
⃦⃦⃦
2
≤η2
4π2 Tr[ρP (ˆs −s0)2].
(D.23)
The corresponding change in ⟨ˆ︁
O⟩is at most 2∥ˆ︁
O∥times this distance in norm, which proves (5.32).
Under the hypothesis dim HD = ∞, infinitely many orthogonal states have support in the interval I of
width at most ∆s chosen in Section 5.2, whether the spectrum in I is discrete or continuous. Given any k
orthonormal intermediate states we can therefore add N more from I, orthogonal to the first k. For s0 ∈I,
Tr[P(ˆ︁1 −1I(ˆs))] ≤k, and (5.30c) implies PC†
bCbP ≤P and Tr(PC†
bCb) ≥(k + N)e−s∗mb,D. It follows that
Tr[ρP (ˆs −s0)2] ≤(∆s)2 +
s2
∗k
(k + N)e−s∗mb,D
.
(D.24)
To keep the fraction of states outside I in (D.24) small for every finite union of complete cycles, it suffices
to include at most one such state in each cycle of length r. We can arrange this for an infinite basis of
any cardinality by partitioning [0, s∗] into finitely many intervals of width at most ∆s. Since their spectral
subspaces span HD, at least one interval I satisfies dim(1I(ˆs)HD) = dim HD. A basis adapted to 1I(ˆs) thus
has enough vectors in I to group r −1 of them with each vector outside I and to form any further cycles
entirely within I. For the resulting permutation V , every projection P onto a finite union of complete cycles
then satisfies V PV † = P. By (D.24) the fraction of states outside the interval bounds the spread in area,
Tr[P(ˆ︁1 −1I(ˆs))] ≤rank(P)
r
, Tr[ρP (ˆs −s0)2] ≤(∆s)2 +
s2
∗
re−s∗mb,D
.
(D.25)
For a fixed boost with δη ̸= 0 in (D.20), we may thus choose ∆s and r so that the upper bound in (5.32) is
less than |δη|/2 for every finite union of cycles.
The sum over cycles can thus suppress ⟨∆η ˆ︁
O⟩P even though δη ̸= 0. To determine what this would cost
in focusing along the null generators through S, we use the transverse smearing f AB
⊥
of (5.35). Writing
f AB
L
= pL(u)f AB
⊥(y) and f AB
R
= pR(u)f AB
⊥(y), we have pR,α(u) = pR(e−αu) for a relative boost of rapidity
α. For smearing in the affine parameter we write
ˆ︁σ⊥[h] =
∫︂
h(u)ˆ︁σ⊥(u) du.
(D.26)
To include both insertions before and after the boost, we choose a real valued function g(u) = g0(u/B) with
g0 ∈C∞
c ((−1, 1)), g0(v) = 1 (|v| ≤1
2),
(D.27a)
2 max(1, eη)(d + ∆u) < B ≪b.
(D.27b)
To the order used in (D.19), dA = b2dΩat S. With cf the coefficient of that two point function for f AB
⊥,
subtracting the freely falling vacuum before taking u′ →u yields
Eg =
∫︂
g2⟨: ˆ︁σ2
⊥:⟩du + cf
2 ∥∂ug∥2
2 = 1
π
∫︂∞
0
⟨ˆ︁σ⊥[geiku]†ˆ︁σ⊥[geiku]⟩dk.
(D.28)
Indeed, the commutator cancels out upon subtraction, so ⟨: ˆ︁σ⊥(u)ˆ︁σ⊥(u′) :⟩= ⟨: ˆ︁σ⊥(u′)ˆ︁σ⊥(u) :⟩and integrating
over k > 0 takes u′ to u. For ˜︁g(k) =
∫︁
e−ikug(u) du, the integral on the right in |0⟩is
cf
π
∫︂∞
0
dk
∫︂∞
0
dξ ξ|˜︁g(k + ξ)|2 = cf
2 ∥∂ug∥2
2.
(D.29)
We can use the positive integral in (D.28) to bound the change in ⟨ˆ︁
O⟩because the two graviton insertions
commute. Before and after the relative boost,
2 ˆ︁
Oα = cos ˆ︁σ⊥[hα,−] −cos ˆ︁σ⊥[hα,+],
(D.30)

<!-- PDF Page 73 -->

where
hα,± = jLpL ± jRpR,α, α ∈{0, η}.
(D.31)
For each such h we use its positive frequency part to define the mode operator. Since gh = h, the operator
and its adjoint sum to the smeared graviton operator,
h+(u) = 1
2π
∫︂∞
0
˜︁h(k)eiku dk, ah = ˆ︁σ⊥[gh+], ah + a†
h = ˆ︁σ⊥[h].
(D.32)
Where g differs from the identity, h+ is purely imaginary, so Im(h+∂uh+) = 0 there and
[ah, a†
h] = vhˆ︁1, vh = cf
∫︂∞
0
k|˜︁h(k)|2 dk.
(D.33)
The Fock space vacuum ah|0h⟩= 0 reproduces ⟨0| cos ˆ︁σ⊥[h]|0⟩= e−vh/2 since vh = ⟨0|ˆ︁σ⊥[h]2|0⟩. For a
state ρh of this mode, the expectation value of the occupation number bounds the probability of a nonzero
occupation and hence the trace distance to the vacuum. Using ∥cos ˆ︁σ⊥[h]∥≤1 in the trace distance bound
and applying Cauchy Schwarz to the integral for ah, we obtain
1 −⟨0h|ρh|0h⟩≤⟨a†
hah⟩
vh
,
(D.34a)
1
2∥ρh −|0h⟩⟨0h|∥1 ≤(1 −⟨0h|ρh|0h⟩)1/2,
(D.34b)
⃓⃓⃓⟨cos ˆ︁σ⊥[h]⟩−e−vh/2⃓⃓⃓
2
≤4
vh
⟨a†
hah⟩≤∥h∥2
2
vh
Eg.
(D.34c)
For any state on (−B, B), we can now sum (D.34c) over the four functions h in (D.31). Using Eg
from (D.28), we find
∫︂
g2⟨: ˆ︁σ2
⊥:⟩du ≥4
⃓⃓⟨∆η ˆ︁
O⟩−δη
⃓⃓2
(︂∑︁
h
∥h∥2
√vh
)︂2
−cf
2 ∥∂ug∥2
2.
(D.35)
At fixed √cf jLpL and √cf jRpR as functions of u/d, δη is independent of d and (∑︁
h ∥h∥2/√vh)2 ∝d/cf.
Since ∥∂ug∥2
2 = B−1∥∂vg0∥2
2, this proves the lower bound in (5.36a) for d ≪B. For the uncut preparation
Cb we have ⟨: ˆ︁σ2
⊥:⟩Cb = O(cf/b2) on the smooth background as in Section 5.2. Applying (D.35) to this state
therefore yields
⃓⃓⟨∆η ˆ︁
O⟩Cb −δη
⃓⃓2 ≲d
B + dB
b2 .
(D.36)
At fixed ℓP ≪∆u ≪d, we can thus choose B and b so that |⟨∆η ˆ︁
O⟩Cb −δη| < |δη|/2, as required in (5.37b).
D.3
Focusing and the number of graviton states
We can also check the finiteness result of Section 5.2 at one loop by bounding the number of graviton states
allowed by focusing at fixed corner area. To that end we expand about a causal diamond with a spherical
corner, for which 4πϱ2
S = A and corrections to the flat spacetime calculation are of order ϱ2
S/R2
c. The
dependence on Λ is especially simple. For a spherical cut Cu at affine parameter u we have
∫︂
Cu
R[q] dA = 8π,
(D.37)
so integrating (3.57d) over Cu yields
∂u
∫︂
Cu
Θ(n) dA = −4π +
∫︂
Cu
|ϖ|2 dA + Λ A (Cu).
(D.38)
With the affine parameter fixed at ∂Σi as in (3.27), the Λ term is suppressed by O(|Λ|ϱ2
S) relative to the
spherical term, while Rabℓaℓb = 0 on the original null boundary.

<!-- PDF Page 74 -->

Where ∂uϱ > 0, we write a regular perturbation of the conformal metric in tensor harmonics normalized
on the unit sphere, with coefficients hI(v). Here I = (j, m, p), with p distinguishing the two polarizations.
With t2
j = (j −1)(j + 2)/2 the coefficient ϖI of the induced normal connection obeys the linearized angular
constraint
∂v(v2ϖI) = −tj
2 v2∂vhI.
(D.39)
The regular data at ∂Σi fixes the integration constant for the normal connection. In terms of v, the change
in Θ(n) in (D.38) contains the following positive contribution at second order in hI,
Q[h] =
∑︂
I
∫︂1
ϵ
dv
(︃
|ϖI|2 + v2
8 |∂vhI|2
)︃
.
(D.40)
The |ϖI|2 term comes from transverse focusing [54], while v2|∂vhI|2/8 accounts for the change in affine slope
on the original null boundary. With the corner data fixed, specifying
∫︁
Cu Θ(n) dA at Cu = ∂Σi in (D.38)
bounds Q[h] by Q∗.
The short wavelength behavior of Q[h] already indicates how focusing limits the number of states. For one
graviton of radial frequency |k|, the symplectic form (3.42b) fixes s|k| |hI|2 at a given radial profile. By (D.39)
the shear and normal connection terms in (D.40) then scale at large j as
k2|hI|2 ∝|k|
s , j(j + 1)|hI|2 ∝j(j + 1)
s|k|
.
(D.41)
Increasing the radial frequency thus suppresses the second contribution at the expense of the first.
To bound the number of radiative modes, we hold the data on Σi and at S fixed in the spherically
symmetric causal diamond. The symplectic pairing of two perturbations h, g in one harmonic depends on
their first derivatives along a null generator. Since g(ϵ) = g(1) = 0, integration by parts in (D.39) expresses
this pairing in terms of the normal connection ϖI[h] induced by h. Cauchy Schwarz in (D.40) therefore
bounds the pairing,
Ω(h, g) ∝ϱ2
S
GN
∫︂1
ϵ
v2[(∂vh)g −(∂vg)h] dv,
(D.42a)
∫︂1
ϵ
v2(∂vh)g dv = 2
tj
∫︂1
ϵ
v2ϖI[h]∂vg dv,
(D.42b)
|Ω(h, g)| ≤Cϵ
ϱ2
S
GNtj
√︁
Q[h]Q[g].
(D.42c)
The radial dependence constrains the same pairing. With x = vh and y = vg the integral in (D.42a)
becomes
∫︂1
ϵ
[︁
(∂vx)y −(∂vy)x
]︁
dv,
(D.43)
where ∥∂vx∥2
2 ≤CϵQ[h] by (D.40). On the complement of the first N −1 radial sine modes we also have
∥x∥2 ≤(1 −ϵ)∥∂vx∥2
πN
,
(D.44)
and similarly for y, so the pairing there is suppressed by 1/N.
Combining the angular and radial bounds, the two polarizations with j ≤J in the first J radial modes
account for 2J ∑︁J
j=2(2j + 1) = O(J3) directions. On their complement the pairing is suppressed by order
1/J in the Q norm, whereas quantization requires a symplectic area of order ℏper excitation. If a graviton
in mode i increases Q[h] by νi, these estimates bound the number of modes with νi ≤ν. The radiative
harmonics start at j = 2, and a radially constant perturbation that vanishes at ∂Σi must vanish everywhere.

<!-- PDF Page 75 -->

At fixed s, d(s) includes only states whose graviton occupation numbers ni satisfy ∑︁
i niνi ≤Q∗. For every
β > 0 we therefore have
∑︂
i: νi≤ν
1 ≤Cϵ(sν)3,
(D.45a)
log d(s) ≤βQ∗−
∑︂
i
log
(︁
1 −e−βνi)︁
≲ϵ βQ∗+ (s/β)3 + 1.
(D.45b)
For the logarithm in (D.45b), we bound the sum using the number of modes, then choose β to minimize the
bound for Q∗> 0,
∑︂
m≥1
m−1 ∑︂
i
e−mβνi ≲ϵ (s/β)3 ∑︂
m≥1
m−4,
(D.46a)
β = (s3/Q∗)1/4,
(D.46b)
log d(s) ≲ϵ 1 + (sQ∗)3/4.
(D.46c)
On the expanding null cone in flat spacetime, Q∗≲ϵ 1 + [ℓ(D)/ϱS −(1 −ϵ)]1/3, so sQ∗stays bounded even
as ϱS tends to zero. On a weakly curved background the correction from Λ is controlled by (D.38).
We can now use the bound on d(s) to compare the two ways of closing the thermal trace. We first sum
over a finite dimensional subspace V of intermediate states, with ˜︁ρV = PVC†CPV and ZV = TrV ˜︁ρV. Closing
n copies separately then yields Zn
V, whereas cyclic gluing carries a single state index through all n copies.
For 0 ≤C†C ≤ˆ︁1 and n > 1, this bounds their ratio on V. If the ratio has a positive limit as we include all
intermediate states, then
RV(n) = TrV(˜︁ρ n
V )
Zn
V
≤Z1−n
V
, RV(n) →R(n) > 0, Tr(C†C) ≤R(n)−1/(n−1).
(D.47)
For C = CD, we have R(n) = Tr(ρ n
D), so dim HD < ∞(Section 5.2) implies R(2) > 0 and limn↓1 R(n) = 1.
To evaluate both choices of gluing for Cb at one loop, we sum over the d(s) states allowed by focusing at
each s. Their weights for one copy are the eigenvalues ka(s) ≥0 of the reflected amplitude obtained from the
Hessian (D.6). In addition to fb, each ka(s) includes a factor es from a disk normal to S. Indeed, by the
Gauss Bonnet theorem the Euclidean action of this disk tends to −ℏs as it shrinks, once its boundary term is
included [51]. With two copies glued cyclically there is only one such disk, so ka(s)2 enters with a factor
es/e2s = e−s,
Zreg
1
=
∫︂
ds
d(s)
∑︂
a=1
ka(s), Zreg
2,cyc =
∫︂
ds e−s
d(s)
∑︂
a=1
ka(s)2.
(D.48)
The area integral runs over the regular family of saddles within 0 ≤s ≤s∗. Applying Cauchy Schwarz to
exp(s/2) and exp(−s/2)ka(s) under the integral and the sum over a yields
Rreg
2
= Zreg
2,cyc
(Zreg
1 )2 ≥
1
∫︁
ds esd(s) > 0.
(D.49)
Since (D.45b) bounds the number of graviton states throughout the allowed range of s, this lower bound
stays positive when we include them all.
Even if shear is concentrated on a region P of area AP , the clock and the radiative symplectic form weight
it by the same area element dA = ϱ2
Sϵ0. Positivity in (3.27) and the bound on area in (5.21d) imply
∫︂
P
dA
∫︂1
ϵ
eΞy dv ≤(1 −ϵ)A∗(D), A∗(D) = 4GNℏs∗.
(D.50)
Along null generator y we write the total variation of the conformal metric as
D(y) =
∫︂1
ϵ
[︁
(∂v¯q)AB∂v¯qAB
]︁1/2 dv.
(D.51)

<!-- PDF Page 76 -->

With t = [1 + log(A∗(D)/AP )]−1, Cauchy Schwarz along each null generator and Hölder’s inequality on
P × [ϵ, 1] yield
D(y)2 = 8
(︃∫︂1
ϵ
(∂vΞy/v)1/2dv
)︃2
≤8[1 −e−tΞy(1)]
ϵt
∫︂1
ϵ
etΞydv,
(D.52a)
∫︂
P
D(y)2dA ≤8(1 −ϵ)AP
ϵt
(︃A∗(D)
AP
)︃t
≤8e(1 −ϵ)AP
ϵ
[︃
1 + log
(︃A∗(D)
AP
)︃]︃
.
(D.52b)
To see whether deformations confined to P can enclose a symplectic area of order ℏ, we compare four
radiative profiles that agree outside P and at ∂Σi and S. We vary only the conformal metric, keeping ϱS(y),
the null normals (ℓa, na) at ∂Σi and at S, and the angular coordinates yA fixed. At fixed (v, y), zt lies a
fraction t of the way along the geodesic between successive profiles z0 and z1, with distance measured by gαβ
in (4.21b). Since the profiles agree at ∂Σi and distances between geodesics are convex in t,
|∂tzt| ≤D0 + D1
√
2
, |∂vzt| ≤(1 −t)|∂vz0| + t|∂vz1|,
(D.53)
where Di = D(y) on profile i. By (3.27) the entire loop lies within the allowed range of the gravitational
clock,
¯u∗[zt] ≤(1 −t)¯u∗[z0] + t¯u∗[z1] ≤ℓ(D).
(D.54)
Since the corner data is fixed, only the radiative term of (3.42b) contributes to its symplectic area. The exact
variations integrate to zero around the loop, and (D.52b) along each edge (i, j) implies
⃓⃓⃓⃓
∮︂
Θrad
⃓⃓⃓⃓≤
1
64πGN
∑︂
(i,j)
∫︂
P
(Di + Dj)2 dA ≲ϵ
AP
GN
[︃
1 + log
(︃A∗(D)
AP
)︃]︃
.
(D.55)
At fixed ℓ(D) the symplectic area enclosed by these four deformations falls below ℏfor sufficiently small AP ,
even if the polarization changes along each null generator.
If only A is fixed, the classical clock attains the lower bound in (5.21c) for vanishing shear and ϱS(y) =
√︁
A /(4π).
E
Axiomatic formulation of Lorentzian quantum gravity
The overlap of a connected preparation with a disconnected one was determined entirely by closing their
boundaries in Section 5.4. More generally, amplitudes on closed spacetimes can tell us which states propagate
across a cut and with what multiplicities they enter a trace. We would like to recover that Hilbert space and
its operator algebra from the amplitudes themselves.
In Euclidean gravity these properties follow from axioms for amplitudes on closed manifolds [36]. Reflection
positivity ensures a positive inner product after quotienting by null states, while the full set of axioms
determines type I algebras of boundary observables with positive integer weights in their traces. These
traces identify entropy computed by the replica trick with von Neumann entropy at finite coupling, without
assuming a dual field theory.
E.1
Conditions on amplitudes
Gluing a Lorentzian preparation to its time reflection pairs the time evolution operator with its adjoint. We
denote a cut with compact spatial sections and specified boundary sources j by Σ. Reversing the orientation
of a cobordism M and conjugating j defines M †. Once every boundary has been closed, ζL(M ) is its
unnormalized amplitude.

<!-- PDF Page 77 -->

1. Diffeomorphism invariance. We require invariance under diffeomorphisms that preserve the boundary
conditions and under changes of intermediate cuts. For three adjacent subregions we may glue either
neighboring pair first, and in a closed configuration we may start gluing at any cut. We allow adjoints,
disjoint unions and every pairing of labelled boundaries with matching data, including pairings between
different components.
2. Reality and positivity. Let |Mi⟩Σ denote the states prepared by a finite collection of cobordisms with
matching boundaries in the domain of condition 5. For every allowed pairing of any number of boundary
components and all coefficients ci we require
ζL(M †) = ζL(M )∗,
(E.1a)
⟨M1|M2⟩Σ = ζL(M †
1 ∪Σ M2),
(E.1b)
∑︂
i,j
c∗
i cj⟨Mi|Mj⟩Σ ≥0.
(E.1c)
3. Factorization. For disjoint closed configurations, we require
ζL(M ⊔N ) = ζL(M )ζL(N ), ζL(∅) = 1.
(E.2)
4. Continuous unitary time evolution. Real time evolution U from Σ to Σ′ has inverse U † and preserves
the inner product. At fixed Σ the translations form a one parameter unitary group with continuous
matrix elements between preparations,
TΣ(t + s) = TΣ(t)TΣ(s), TΣ(t)† = TΣ(−t), TΣ(0) = ˆ︁1.
(E.3)
5. Spectrum and finiteness.
To restrict boundary energies to bounded intervals we superpose time
translations using the Fourier transforms of smooth functions g(E) of compact support,
FΣ,g =
∫︂
R
dt ˇg(t)TΣ(t),
(E.4a)
ˇg(t) =
1
2πℏ
∫︂
R
dE g(E)eiEt/ℏ.
(E.4b)
where t and E denote time and energy for time translations, or rapidity and boost charge at a corner. We
evaluate these integrals in matrix elements between preparations of finite norm. Gluing and conjugation
respect superposition.
For a cobordism M we allow FΣ,gM FΣ,h, their finite linear combinations, products and adjoints. Every
compatible pairing that closes their boundaries must have finite amplitude. Denoting the identification
of the last two matching boundaries by clΣ, we require
ζL
(︂
clΣ(F †
Σ,gFΣ,h)
)︂
=
∫︂
g∗(E)h(E) dνΣ(E).
(E.5)
where νΣ is a positive measure supported in [E0,Σ, ∞).
E.2
Equivalence with Euclidean formulation
To continue a boundary time translation to a Euclidean cylinder, we first construct the Hilbert space on
which it acts. For two matching boundaries Σ, let A0 be the span of the preparations FΣ,gM FΣ,h. Closing
the boundaries of a ∈A0 fixes its trace, and gluing b to the time reflection of a yields their inner product,
τ0(a) = ζL(clΣ a), ⟨a|b⟩L = τ0(a†b).
(E.6)
We quotient by null states and complete to obtain KΣ.
Gluing on the two open boundaries acts by
L(a)|b⟩= |ab⟩and R(a)|b⟩= |ba⟩. Moving the cut yields τ0(ab) = τ0(ba), so reversal is isometric. Exchanging

<!-- PDF Page 78 -->

the left boundaries of a ⊔b and applying Cauchy Schwarz yields ∥L(a)∥≤∥a∥2 [36]. For em = FΣ,χm
choose 0 ≤χm ≤1 smooth of compact support, χm+1 = 1 on supp χm, and χm(E) →1. Composing the
smearings in (E.4) yields em = emTΣ(0)em+1 ∈A0 and ema = aem = a for all sufficiently large m. The
preparations thus form a Hilbert algebra, whose trace extends to a faithful normal semifinite trace τL on the
left algebra [84].
The boundary translations are strongly continuous by unitarity and continuity of their matrix elements.
Smearing their self adjoint generators yields L(FΣ,g) = g( ˆ︁HL) and R(FΣ,g) = g( ˆ︁HR). A smearing supported
below E0,Σ has zero norm by (E.5), so both generators are bounded below. With QL,R
m
= χm( ˆ︁HL,R) ↑ˆ︁1,
normality and (E.5) yield, for A ≥0 and any closed bounded interval I,
τL(A) = sup
m ⟨em|A|em⟩L,
(E.7a)
τL(1I( ˆ︁HL)) = νΣ(I) < ∞.
(E.7b)
Continuing the left boundary translation to t = −is inserts a Euclidean cylinder between the two
preparations. Cutting it in half yields reflection positivity,
C(s) = e−s ˆ︁
HL/ℏ, ⟨ψ|C(s)|ψ⟩L = ∥C(s/2)|ψ⟩∥2.
(E.8)
The lower bound ˆ︁HL ≥E0,Σ ensures norm continuity for s > 0, with ∥C(s)∥≤e−sE0,Σ/ℏ. As s ↓0, strong
convergence to the identity recovers ⟨a|b⟩L.
For a bounded insertion A and smooth g of compact support, the spectral bound (E.7b) lets us close the
cylinder,
⃓⃓τL(Ag( ˆ︁HL)C(s))
⃓⃓≤∥A∥∥g∥∞e−sE0,Σ/ℏτL(1supp g( ˆ︁HL)) < ∞.
(E.9)
Without an energy restriction, |τL(AC(s))| ≤∥A∥τL(C(s)) suffices whenever the cylinder has finite trace, as at
a reflecting AdS boundary in (5.45). Reversal conjugates the amplitude and disjoint closures multiply. At fixed
insertions we require all decompositions of a given closed configuration to be related by the diffeomorphisms
and changes of cut of axiom 1.
Conversely, for cylinder amplitudes satisfying the Euclidean axioms [36], gluing and reflection yield
C(s + t) = C(s)C(t), C(s) = C(s/2)†C(s/2) ≥0.
(E.10)
If C(s0)ψ = 0, composition gives C(s)mψ = 0 for ms > s0, and positivity implies C(s)ψ = 0 for all s > 0.
The ranges of short cylinders span densely because every preparation admits one at its boundary, so ψ = 0.
Subdivision and continuity then determine
C(s) = C(s0)s/s0, ˆ︁H = −ℏ
s0
log C(s0).
(E.11)
The Hamiltonian is self adjoint, bounded below and independent of s0.
By [36] the Euclidean boundary algebra is a sum of type I factors B(Hµ) with positive integer weights
m(µ) in the trace. In this trace each energy E ≤R carries weight at least e−s0R/ℏ. Closing the cylinder thus
bounds the spectral weight in condition 5,
τE(1(−∞,R]( ˆ︁H)) ≤es0R/ℏτE(C(s0)) < ∞, νΣ =
∑︂
µ,j
m(µ)δEµj.
(E.12)
Since m(µ) ≥1, the spectral projection below R has finite rank across all sectors. As R increases these
subspaces span the Hµ. Smearing multiplies each eigenvector by g(Eµj), with weight m(µ) in (E.5). With
compact energy support each gluing is a finite contraction of the indices fixed by the pairing. Euclidean
reflection ensures positivity and conjugation, and disjoint components factorize.
For a, b ∈A0, let ι(a), ι(b) denote their Euclidean preparations. Choose smooth g of compact support
equal to one on their left boundary energy intervals. Smearing with gs(E) = g(E)e−sE/ℏinserts the cylinder,
L(Fgs) = g( ˆ︁HL)CL(s), ⟨ι(a)|CE(s)|ι(b)⟩E = ⟨a|L(Fgs)|b⟩L.
(E.13)

<!-- PDF Page 79 -->

Taking s ↓0 equates the two inner products, since CE(s) →ˆ︁1 strongly and gs →g uniformly. Thus
V |a⟩L = |ι(a)⟩E extends by completion to an isometry.
For any finite norm Euclidean preparation built from these insertions and cylinders of positive length,
QL
mQR
m|M ⟩E →|M ⟩E in norm. At fixed m, replace each internal cylinder in turn by the smearing with
χn(E)e−sE/ℏ. Uniform convergence for E ≥E0,Σ approximates the restricted preparation in norm by ι(a)
with a ∈A0. Thus V maps onto this Euclidean sector. Gluing identifies ι(ab) = ι(a)ι(b), so V intertwines
both boundary algebras and their cylinders. Smearing also identifies V |eL
m⟩= |eE
m⟩, hence for AE = V AV † ≥0
we have
V |a⟩L = |ι(a)⟩E,
(E.14a)
V CL(s)V † = CE(s),
(E.14b)
τL(A) = sup
m ⟨eE
m|AE|eE
m⟩= sup
m τE(A1/2
E χm( ˆ︁H)2A1/2
E ) = τE(AE)
(E.14c)
by normality, including for infinite trace. The same trace therefore determines the positive integer sector
weights and identifies the normalized replica moments with those of an ordinary density operator, as in the
Euclidean theory [36].
E.3
Realization in first order gravity
In first order gravity we can evaluate the same amplitude by closing a cobordism in the path integral or by
summing over the states already constructed on the cut. For either HΣ = HD or HΣ = H∂of Section 5.2, this
comparison lets us verify the axioms directly. If ˆ︁a represents a linear combination a of cobordisms, closing a
sums its diagonal matrix elements. Gluing b to the reflection of a then computes their overlap,
ζL(clΣ a) = TrHΣ ˆ︁a,
(E.15a)
⟨a|b⟩Σ = TrHΣ(ˆ︁a†ˆ︁b).
(E.15b)
The boundary identifications in (C.1) act by unitaries V whose factors V −1V cancel at a cut, including the
phases from the boundary action, and for a causal diamond, the map Y in (3.62) identifies the points on
the two copies of S that label the null generators. Changing variables by Y in (4.27) and conjugating each
operator by V , we thus obtain
ˆ︁¯u
′
∗= V ˆ︁¯u∗V †, P ′
D = V PDV †.
(E.16)
Therefore, V identifies the allowed subspaces and maps null states to null states. Relabeling several boundaries
permutes their matching conditions and clock projectors together, preserving the pairing in (E.15).
The trace in (E.15) is positive on ˆ︁a†ˆ︁a, respects conjugation and factorizes on tensor products. Unitary
time evolution preserves this inner product, and self adjoint generators yield strongly continuous unitary
groups.
Finally, in (5.39c), we proved dD = dim HD < ∞for a causal diamond with a fixed range of the clock.
We can therefore choose a smooth function g of compact support equal to unity on the bounded spectrum of
the boost generator:
FΣ,g = g( ˆ︂
K ) = ˆ︁1, |TrHD ˆ︁a| ≤dD∥ˆ︁a∥.
(E.17)
Every closed contraction of finitely many allowed operators is consequently finite, as required by condition 5
on the full physical Hilbert space.
On the AdS boundary sector, the thermal trace bounds the number of states in each bounded energy
interval by (5.46). It follows that g( ˆ︁H) has finite rank for every smooth g of compact support, and all
compatible contractions of g( ˆ︁H)ˆ︁a h( ˆ︁H) are finite. This lets us approximate any state of finite norm in (E.15)
by states prepared with boundary sources. Indeed, ∥ˆ︁a∥2
2 = Tr(ˆ︁a†ˆ︁a) is a sum of squared matrix elements.
When it converges, ∥PΛˆ︁aPΛ′ −ˆ︁a∥2 →0 as Λ, Λ′ →∞, where PΛ = 1[E0,E0+Λ]( ˆ︁H). Since the energy levels
are isolated, we can choose a smooth g of compact support with g( ˆ︁H) = PΛ. The time smearings in (E.4)
thus restrict the approximation to finitely many matrix elements in these two intervals.

<!-- PDF Page 80 -->

In Section 5.2 we also showed that boundary sources generate B(H∂), so we can choose uniformly bounded
ˆ︁ai in the algebra of boundary insertions with ˆ︁ai|ψ⟩→ˆ︁a|ψ⟩for every |ψ⟩. Between the selected intervals this
convergence controls the error in the physical inner product,
∥PΛ(ˆ︁ai −ˆ︁a)PΛ′∥2
2 =
∑︂
Em≤E0+Λ
En≤E0+Λ′
|⟨m|(ˆ︁ai −ˆ︁a)|n⟩|2
i→∞
−−−→0.
(E.18)
Gluing a bounded insertion ˆ︁b on either side preserves finite norm even when ˆ︁b changes area, since
max{∥ˆ︁bˆ︁a∥2, ∥ˆ︁aˆ︁b∥2} ≤∥ˆ︁b∥∥ˆ︁a∥2. This verifies condition 5 even when H∂is infinite dimensional.
References
[1] M.H. Goroff and A. Sagnotti, The ultraviolet behavior of Einstein gravity, Nucl. Phys. B 266 (1986) 709.
[2] J. Scherk and J.H. Schwarz, Dual models for non-hadrons, Nucl. Phys. B 81 (1974) 118.
[3] A. Ashtekar, New Variables for Classical and Quantum Gravity, Phys. Rev. Lett. 57 (1986) 2244.
[4] J.F. Barbero, Real Ashtekar Variables for Lorentzian Signature Space-times, Phys. Rev. D 51 (1995)
5507 [gr-qc/9410014].
[5] A. Ashtekar, J. Lewandowski, D. Marolf, J. Mourao and T. Thiemann, Quantization of diffeomorphism
invariant theories of connections with local degrees of freedom, J. Math. Phys. 36 (1995) 6456
[gr-qc/9504018].
[6] T. Thiemann and K. Giesel, Hamiltonian Theory: Dynamics, 2023.
[7] J.M. Maldacena, The large N limit of superconformal field theories and supergravity, Adv. Theor. Math.
Phys. 2 (1998) 231 [hep-th/9711200].
[8] S. Ryu and T. Takayanagi, Holographic derivation of entanglement entropy from AdS/CFT, Phys. Rev.
Lett. 96 (2006) 181602 [hep-th/0603001].
[9] A. Almheiri, X. Dong and D. Harlow, Bulk locality and quantum error correction in AdS/CFT, JHEP
04 (2015) 163 [1411.7041].
[10] D. Harlow, The Ryu-Takayanagi formula from quantum error correction, Commun. Math. Phys. 354
(2017) 865 [1607.03901].
[11] G. Penington and E. Witten, Algebras and states in JT gravity, 2301.07257.
[12] W. Donnelly and L. Freidel, Local subsystems in gauge theory and gravity, JHEP 09 (2016) 102
[1601.04744].
[13] A.J. Speranza, Local phase space and edge modes for diffeomorphism-invariant theories, JHEP 02 (2018)
021 [1706.05061].
[14] L. Freidel, M. Geiller and D. Pranzetti, Edge modes of gravity. Part II. Corner metric and Lorentz
charges, JHEP 11 (2020) 027 [2007.03563].
[15] T. Regge and C. Teitelboim, Role of surface integrals in the Hamiltonian formulation of general
relativity, Ann. Phys. 88 (1974) 286.
[16] V. Iyer and R.M. Wald, Some properties of Noether charge and a proposal for dynamical black hole
entropy, Phys. Rev. D 50 (1994) 846 [gr-qc/9403028].
[17] D. Marolf, Unitarity and holography in gravitational physics, 0808.2842.
[18] V. Chandrasekaran, G. Penington and E. Witten, Large N algebras and generalized entropy, JHEP 04
(2023) 009 [2209.10454].
[19] V. Chandrasekaran, R. Longo, G. Penington and E. Witten, An algebra of observables for de Sitter
space, JHEP 02 (2023) 082 [2206.10780].
[20] V. Chandrasekaran and É.É. Flanagan, Subregion algebras in classical and quantum gravity,
2601.07915.
[21] Y. Choquet-Bruhat, P.T. Chruściel and J.M. Martín-García, The Cauchy problem on a characteristic
cone for the Einstein equations in arbitrary dimensions, Ann. Henri Poincaré 12 (2011) 419
[1006.4467].

<!-- PDF Page 81 -->

[22] P.T. Chruściel, The existence theorem for the general relativistic Cauchy problem on the light-cone,
1209.1971.
[23] M.P. Reisenberger, The Poisson bracket on free null initial data for gravity, Phys. Rev. Lett. 101 (2008)
211101 [0712.2541].
[24] M.P. Reisenberger, The symplectic 2-form for gravity in terms of free null initial data, Class. Quantum
Grav. 30 (2013) 155022 [1211.3880].
[25] V. Chandrasekaran and É.É. Flanagan, Horizon phase spaces in general relativity, 2309.03871.
[26] D. Harlow and D. Jafferis, The Factorization Problem in Jackiw-Teitelboim Gravity, JHEP 02 (2020)
177 [1804.01081].
[27] R. Andrade e Silva and T. Jacobson, Causal diamonds in (2+1)-dimensional quantum gravity, Phys.
Rev. D 107 (2023) 024033 [2203.10084].
[28] S. Collier, L. Eberhardt and M. Zhang, Solving 3d gravity with Virasoro TQFT, SciPost Phys. 15 (2023)
151 [2304.13650].
[29] T. Hartman, Conformal Turaev-Viro Theory, 2507.11652.
[30] J.F. Plebański, On the separation of Einsteinian substructures, J. Math. Phys. 18 (1977) 2511.
[31] R. Haag and D. Kastler, An algebraic approach to quantum field theory, J. Math. Phys. 5 (1964) 848.
[32] R. Haag, Local Quantum Physics: Fields, Particles, Algebras, Springer, Berlin, Heidelberg, 2 ed. (1996),
10.1007/978-3-642-61458-3.
[33] R.M. Wald, Quantum Field Theory in Curved Spacetime and Black Hole Thermodynamics, University of
Chicago Press, Chicago (1994).
[34] A. Sen, Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in
Different Dimensions, JHEP 04 (2013) 156 [1205.0971].
[35] J. McNamara and Z. Wang, Wormholes as red herrings: reflection positivity and the reconstruction of
unitary quantum field theories, 2607.01322.
[36] E. Colafranceschi, X. Dong, D. Marolf and Z. Wang, Algebras and hilbert spaces from gravitational path
integrals: Understanding Ryu-Takayanagi/HRT as entropy without AdS/CFT, JHEP 10 (2024) 063
[2310.02189].
[37] B.S. DeWitt, Quantum Theory of Gravity. I. The Canonical Theory, Phys. Rev. 160 (1967) 1113.
[38] W. Donnelly and S.B. Giddings, Diffeomorphism-invariant observables and their nonlocal algebra, Phys.
Rev. D 93 (2016) 024030 [1507.07921].
[39] L.V. Iliesiu, S.S. Pufu, H. Verlinde and Y. Wang, An exact quantization of Jackiw-Teitelboim gravity,
JHEP 11 (2019) 091 [1905.02726].
[40] D. Bak, C. Kim and S.-H. Yi, Quantization of Jackiw-Teitelboim gravity with a massless scalar, JHEP
05 (2023) 045 [2303.05057].
[41] R. Penrose, Techniques of Differential Topology in Relativity, Society for Industrial and Applied
Mathematics, Philadelphia (1972), 10.1137/1.9781611970609.
[42] D. Harlow and J.-q. Wu, Covariant phase space with boundaries, JHEP 10 (2020) 146 [1906.08616].
[43] I. Jubb, J. Samuel, R.D. Sorkin and S. Surya, Boundary and Corner Terms in the Action for General
Relativity, 1612.00149.
[44] L. Lehner, R.C. Myers, E. Poisson and R.D. Sorkin, Gravitational action with null boundaries, Phys.
Rev. D 94 (2016) 084046 [1609.00207].
[45] A.D. Rendall, Reduction of the characteristic initial value problem to the Cauchy problem and its
applications to the Einstein equations, Proc. R. Soc. Lond. A 427 (1990) 221.
[46] A.S. Cattaneo, P. Mnev and N. Reshetikhin, Classical BV Theories on Manifolds with Boundary,
Commun. Math. Phys. 332 (2014) 535 [1201.0290].
[47] Y. Choquet-Bruhat and R. Geroch, Global aspects of the Cauchy problem in general relativity, Commun.
Math. Phys. 14 (1969) 329.
[48] M.P. Reisenberger, The symplectic 2-form and Poisson bracket of null canonical gravity, 2007.
[49] A. Fuchs and M.P. Reisenberger, Integrable structures and the quantization of free null initial data for
gravity, 1704.06992.
[50] E. De Paoli and S. Speziale, A gauge-invariant symplectic potential for tetrad general relativity, JHEP
07 (2018) 040 [1804.09685].

<!-- PDF Page 82 -->

[51] S. Carlip and C. Teitelboim, The Off-Shell Black Hole, Class. Quant. Grav. 12 (1995) 1699
[gr-qc/9312002].
[52] L. Freidel, R. Oliveri, D. Pranzetti and S. Speziale, Extended corner symmetry, charge bracket and
Einstein’s equations, JHEP 09 (2021) 083 [2104.12881].
[53] F. Hopfmüller and L. Freidel, Null conservation laws for gravity, Phys. Rev. D 97 (2018) 124029
[1802.06135].
[54] S.A. Hayward, General Laws of Black-Hole Dynamics, Phys. Rev. D 49 (1994) 6467 [gr-qc/9303006].
[55] S. Carrozza, S. Eccles and P.A. Höhn, Edge modes as dynamical frames: charges from post-selection in
generally covariant theories, SciPost Phys. 17 (2024) 048 [2205.00913].
[56] A. Zenginoğlu and C.R. Galley, Caustic echoes from a Schwarzschild black hole, Phys. Rev. D 86 (2012)
064030 [1206.1109].
[57] D. Buchholz and K. Fredenhagen, A C*-algebraic approach to interacting quantum field theories,
Commun. Math. Phys. 377 (2020) 947 [1902.06062].
[58] S. Hollands and R.M. Wald, Conservation of the stress tensor in perturbative interacting quantum field
theory in curved spacetimes, Rev. Math. Phys. 17 (2005) 227 [gr-qc/0404074].
[59] M. Dütsch and K. Fredenhagen, Algebraic Quantum Field Theory, Perturbation Theory, and the Loop
Expansion, Commun. Math. Phys. 219 (2001) 5 [hep-th/0001129].
[60] R.V. Kadison and I.M. Singer, Extensions of pure states, American Journal of Mathematics 81 (1959)
383.
[61] J.E. Moyal, Quantum mechanics as a statistical theory, Proc. Cambridge Philos. Soc. 45 (1949) 99.
[62] T. Kato, Perturbation Theory for Linear Operators, Classics in Mathematics, Springer, Berlin,
Heidelberg, 2 ed. (1995), 10.1007/978-3-642-66282-9.
[63] S. Hollands and R.M. Wald, Local Wick Polynomials and Time Ordered Products of Quantum Fields in
Curved Spacetime, Commun. Math. Phys. 223 (2001) 289 [gr-qc/0103074].
[64] L. Ciambelli and M.S. Klinger, Quantization of Gravity on Null Hypersurfaces, 2607.07785.
[65] G. D’Appollonio, P. Di Vecchia, R. Russo and G. Veneziano, High-energy string-brane scattering:
leading eikonal and beyond, JHEP 11 (2010) 100 [1008.4773].
[66] R. Bousso, A Covariant Entropy Conjecture, JHEP 07 (1999) 004 [hep-th/9905177].
[67] L. Ciambelli, L. Freidel and R.G. Leigh, Null Raychaudhuri: canonical structure and the dressing time,
JHEP 01 (2024) 166 [2309.03932].
[68] L. Ciambelli, L. Freidel and R.G. Leigh, Quantum null geometry and gravity, JHEP 12 (2024) 028
[2407.11132].
[69] J.D. Bekenstein, Black holes and entropy, Phys. Rev. D 7 (1973) 2333.
[70] S.W. Hawking, Particle creation by black holes, Commun. Math. Phys. 43 (1975) 199.
[71] F. Bastianelli, R. Bonezzi and M. Melis, Gauge-invariant coefficients in perturbative quantum gravity,
Eur. Phys. J. C 82 (2022) 1139 [2206.13287].
[72] S. Colin-Ellerin, X. Dong, D. Marolf, M. Rangamani and Z. Wang, Real-time gravitational replicas:
Formalism and a variational principle, JHEP 05 (2021) 117 [2012.00828].
[73] D.V. Fursaev, A. Patrushev and S.N. Solodukhin, Distributional geometry of squashed cones, Phys. Rev.
D 88 (2013) 044054 [1306.4000].
[74] D. Marolf and H. Maxfield, Transcending the ensemble: baby universes, spacetime wormholes, and the
order and disorder of black hole information, JHEP 08 (2020) 044 [2002.08950].
[75] J. Maldacena and L. Susskind, Cool horizons for entangled black holes, Fortschr. Phys. 61 (2013) 781
[1306.0533].
[76] J.B. Hartle and S.W. Hawking, Path-integral derivation of black-hole radiance, Phys. Rev. D 13 (1976)
2188.
[77] J. Louko and B.F. Whiting, Hamiltonian thermodynamics of the Schwarzschild black hole, Phys. Rev. D
51 (1995) 5583 [gr-qc/9411017].
[78] V. Moncrief, Gravitational perturbations of spherically symmetric systems. i. the exterior problem,
Annals Phys. 88 (1974) 323.
[79] E. Calzetta and B.L. Hu, Closed-time-path functional formalism in curved spacetime: Application to
cosmological back-reaction problems, Phys. Rev. D 35 (1987) 495.

<!-- PDF Page 83 -->

[80] B.S. DeWitt, Quantum Theory of Gravity. II. The Manifestly Covariant Theory, Phys. Rev. 162 (1967)
1195.
[81] S. Alexandrov and S. Speziale, First order gravity on the light front, Phys. Rev. D 91 (2015) 064043
[1412.6057].
[82] J. Behrndt, S. Hassi, H. de Snoo and R. Wietsma, Monotone convergence theorems for semi-bounded
operators and forms with applications, Proc. Roy. Soc. Edinburgh Sect. A 140 (2010) 927.
[83] P. Senjanović, Path integral quantization of field theories with second-class constraints, Ann. Phys. 100
(1976) 227.
[84] M. Takesaki, Tomita’s Theory of Modular Hilbert Algebras and its Applications, vol. 128 of Lecture
Notes in Mathematics, Springer, Berlin, Heidelberg (1970), 10.1007/BFb0065832.
