## 4 Quantum Fields in Curved Spacetime

In the previous chapter, we formulated quantum field theory in Minkowski spacetime in a way that eliminated any reference to a "plane wave basis". Indeed, the construction given in section 3.2 above relied upon only the structure naturally present in the classical theory, together with the choice of $\mathfrak{H}$ as the space of "positive frequency solutions". We also described how this construction could be generalized to allow other suitable choices of $\mathfrak{H}$. Consequently, we now are in a position to formulate quantum field theory in curved spacetime by a straightforward adaptation of this prescription. However, in order to do so, it is necessary that the causal behavior of the curved spacetime be sufficiently well behaved that the space of solutions to the classical field equations have the same basic structure as in Minkowski spacetime. As we shall see in section 4.1, the condition of global hyperbolicity ensures that this is the case. We shall construct quantum field theory in curved, globally hyperbolic spacetimes in section 4.2. The only significant difference from the Minkowski spacetime case is that, in general, we now do not have a preferred choice of $\mathfrak{H}$, so we must consider (on an essentially equal footing) the entire class of constructions. One important exception to this statement occurs for the special case of stationary spacetimes, where—as we shall see in section 4.3—a natural prescription exists for defining $\mathfrak{H}$ as the space of "positive frequency solutions". Section 4.4 analyzes the unitary equivalence of the different constructions and—as a very important byproduct—obtains an explicit construction of the S-matrix describing particle creation and scattering in situations where asymptotic notions of particles exist. The fact that different constructions can yield unitarily inequivalent quantum field theories is then faced directly in section 4.5. It is shown there how the algebraic approach allows one to give a fully satisfactory formulation of quantum field theory in curved spacetime which encompasses all of the different, unitarily inequivalent constructions. However, the theory is still a "minimal" one in that only the primary field observables, $\hat{\Omega}(\psi,\cdot)$, are directly represented. An additional observable of great importance for determining the "back-reaction" effects of the quantum field on the curved spacetime is the stress-energy tensor of the field. In section 4.6, we show how the expected stress-energy of states may be determined (up to some "local curvature" ambiguity), and we discuss the back-reaction problem. The Hadamard condition on states is introduced in section 4.6 as a necessary condition for a state to have a finite expected stress-energy, and it also is noted that the imposition of the Hadamard condition greatly restricts the number of unitarily inequivalent Hilbert space constructions of the theory. The chapter concludes with a brief discussion in section 4.7 of the formulation of quantum field theory in curved spacetime for other linear fields.

## 4.1 Curved Spacetimes; Global Hyperbolicity

In the framework of general relativity, spacetime structure is described by a four-dimensional manifold, M, on which there is present a Lorentz metric,  $g_{ab}$ . In addition, in general relativity  $g_{ab}$  is related to the matter distribution by Einstein's equation. However, except for issues related to "back-reaction" (to be discussed in section 4.6), the dynamics of  $g_{ab}$  will not concern us here. Thus, in the following, we shall view the spacetime structure (M,  $g_{ab}$ ) as being given, and focus upon the formulation of the quantum theory of a Klein-Gordon scalar field,  $\phi$ , in this fixed, curved background. Unless otherwise stated, we shall assume throughout these notes that  $g_{ab}$  is smooth.

The classical action of a Klein-Gordon field in curved spacetime is

$$
S = - \frac {1}{2} \int (\nabla_ {a} \phi \nabla^ {a} \phi + m ^ {2} \phi^ {2}) \sqrt {- g} d ^ {4} x\tag{4.1.1}
$$

and the curved spacetime version of the Klein-Gordon equation thus is

$$
\nabla^ {a} \nabla_ {a} \phi - m ^ {2} \phi = 0\tag{4.1.2}
$$

where  $\nabla_{a}$  is the derivative operator compatible with  $g_{ab}$ . Other natural generalizations of eq. (3.1.2) to curved spacetime involving the addition of a term  $\xi R\phi$  to eq. (4.1.2) are possible (where  $\xi$  is a constant and R denotes the scalar curvature). All of our discussion below would apply with equal validity to such modified versions of eq.(4.1.2).

In an arbitrary curved spacetime, the classical existence and uniqueness properties of solutions to eq. (4.1.2) can be very different from that of Minkowski spacetime. Two examples will suffice to illustrate this point: (i) Let spacetime be a flat 4-torus, with spatial periodicity L and time periodicity T, with  $T^{2}/L^{2}$  irrational. Then in this spacetime, eq. (4.1.2) with m = 0 admits only the solution  $\phi = constant$ . (ii) Consider any spacetime with a "timelike singularity", such as Minkowski spacetime with a timelike line removed, or the Schwarzschild solution with negative mass. Since eq. (4.1.2) does not restrict what can emerge from a singularity, there is no possibility that uniqueness can hold for solutions to eq. (4.1.2) with given initial conditions on a spacelike hypersurface.

We wish to restrict attention here to spacetimes where the classical dynamics governed by eq. (4.1.2) has a well posed initial value formulation analogous to that of Minkowski spacetime. In such cases, we shall be able to formulate quantum field theory constructions in a manner completely analogous to our construction of the previous chapter for a general choice of $\mathfrak{H}$. Generalizations of quantum field theory to spacetimes which do not admit a well posed classical initial value formulation may then be considered (see, in particular, Kay (1992)), although we shall not do so in these notes.

Fortunately, there is a simple condition on a spacetime (M,  $g_{ab}$ ) which guarantees that equations of the general form (4.1.2) have a well posed initial value formulation. First, we restrict attention to spacetimes which are time orientable, i.e., such that a continuous choice can be made throughout the spacetime of which half of each light cone constitutes the "future" direction and which half constitutes the "past." Let  $\Sigma \subset M$  be any closed set which is achronal, i.e., no pair of points  $p, q \in \Sigma$  can be joined by a timelike curve. We define the domain of dependence of  $\Sigma$  by

$$
\begin{array}{c} \mathsf {D} (\Sigma) = \{\text {p\in M I every (past and future) inextendible causal curve} \\ \text {through p intersects \Sigma} \} \end{array}\tag{4.1.3}
$$

(See, e.g., Wald (1984a) for the definition of extendibility of causal curves and further discussion of issues relating to the causal structure of spacetimes.) If  $D(\Sigma) = M$ , then  $\Sigma$  is said to be a Cauchy surface for the spacetime (M,  $g_{ab}$ ). It then follows that a Cauchy surface is automatically a 3-dimensional,  $C^{0}$ , hypersurface. If a spacetime admits a Cauchy surface, then the spacetime is said to be globally hyperbolic.

A key theorem regarding the structure of globally hyperbolic spacetimes is the following:

Theorem 4.1.1 (Geroch 1970; Dieckmann 1988): If $(\mathsf{M}, \mathsf{g}_{\mathsf{ab}})$ is globally hyperbolic with Cauchy surface $\Sigma$, then M has topology $\mathbb{R} \times \Sigma$. Furthermore, M can be foliated by a one-parameter family of smooth Cauchy surfaces $\Sigma_{t}$, i.e., a smooth "time coordinate" t can be chosen on M such that each surface of constant t is a Cauchy surface.

Since every causal curve "registers" on a Cauchy surface $\Sigma$, one might expect to have a well defined, deterministic classical evolution from initial conditions given on $\Sigma$. That this is indeed the case for eq. (4.1.2) is stated in the following theorem (see, e.g., Hawking and Ellis (1973)):

Theorem 4.1.2: Let $(\mathsf{M},\mathsf{g}_{\mathsf{ab}})$ be a globally hyperbolic spacetime with smooth, spacelike Cauchy surface $\Sigma$. Then the Klein-Gordon equation (4.1.2) has a well posed initial value formulation in the following sense: Given any pair of smooth $(C^{\infty})$ functions $(\phi_0,\dot{\phi}_0)$, on $\Sigma$, there exists a unique solution, $\phi$, to (4.1.2), defined on all of $\mathsf{M}$, such that on $\Sigma$ we have $\phi = \phi_0$ and $n^a\nabla_a\phi = \dot{\phi}_0$, where $n^a$ denotes the unit (future-directed) normal to $\Sigma$. Furthermore, for any closed subset $S\subset\Sigma$, the solution, $\phi$, restricted to $D(S)$ depends only upon the initial data on $S$. In addition, $\phi$ is smooth and varies continuously with the initial data (with a suitable, Sobolev space topology defined on the initial data).

Similar results hold for a much more general class of linear wave equations and systems of linear wave equations.

The above theorem continues to hold if a (fixed, smooth) "source term", f, is inserted on the right side of eq. (4.1.2). It then follows directly from the domain of dependence property of this theorem that there exist unique advanced and retarded solutions to the Klein-Gordon equation with source, i.e., in a globally hyperbolic spacetime there exist unique advanced and retarded Green's functions for the Klein-Gordon equation.

In the following, we shall restrict consideration to globally hyperbolic spacetimes.

## 4.2 Construction of Quantum Field Theory in a Curved Spacetime

Let (M,  $g_{ab}$ ) be a globally hyperbolic spacetime. To obtain a phase space formulation of classical dynamical evolution for the Klein-Gordon field, we first introduce a "slicing" of M by spacelike Cauchy surfaces  $\Sigma_{t}$ , labeled by the parameter t. We then introduce a "time evolution" vector field,  $t^{a}$ , on M, satisfying  $t^{a} \nabla_{a}t = 1$ . We decompose  $t^{a}$  as

$$
t ^ {a} = N n ^ {a} + N ^ {a}\tag{4.2.1}
$$

where $n^a$ is the unit normal to $\Sigma_t$ and $N^a$ is tangential to $\Sigma_t$. (We refer to $N$ as the lapse function and $N^a$ as the shift vector.) We introduce local coordinates $t, x^1, x^2, x^3$ with $t^a\nabla_a x^\alpha = 0$ for $\alpha = 1,2,3$, so that $t^a = (\partial/\partial t)^a$. The Klein-Gordon action (4.1.1) then takes the form

$$
\mathbf {S} = \int \mathfrak {X} d t\tag{4.2.2}
$$

with

$$
\mathfrak {L} = \frac {1}{2} \int_ {\Sigma_ {t}} [ (n ^ {a} \nabla_ {a} \phi) ^ {2} - h ^ {a b} \nabla_ {a} \phi \nabla_ {b} \phi - m ^ {2} \phi^ {2} ] N \sqrt {h} d ^ {3} x\tag{4.2.3}
$$

where  $h_{ab}$  is the induced (Riemannian) metric on  $\Sigma_{t}$ .

Using the relation

$$
n ^ {a} \nabla_ {a} \phi = \frac {1}{N} (t ^ {a} - N ^ {a}) \nabla_ {a} \phi = \frac {1}{N} \dot {\phi} - \frac {1}{N} N ^ {a} \nabla_ {a} \phi\tag{4.2.4}
$$

we find that the momentum density,  $\pi$ , canonically conjugate to the configuration variable  $\phi$  on  $\Sigma_{t}$  is given by

$$
\pi = \frac {\delta S}{\delta \dot {\phi}} = (n ^ {a} \nabla_ {a} \phi) \sqrt {h}\tag{4.2.5}
$$

Thus, a point in the classical phase space, $\mathfrak{M}$, of Klein-Gordon theory in curved spacetime consists of the specification of functions $\phi(x)$ and $\pi(x)$ on a Cauchy surface $\Sigma_0$. In order that all structures be mathematically well defined, we specify $\mathfrak{M}$ precisely by again requiring that $\phi$ and $\pi$ be smooth and of compact support. Again, we define $\delta$ to be the space of solutions to eq. (4.1.2) which arise from initial data in $\mathfrak{M}$. By theorem 4.1.2 above, each $[\phi, \pi] \in \mathfrak{M}$, gives rise to a unique element of $\delta$, so we may again identify $\mathfrak{M}$ and $\delta$. In addition, theorem 4.1.2 implies that $\delta$ is independent of the choice of $\Sigma_0$, since $[\phi, \pi]$ will be smooth and of compact support on the Cauchy surface $\Sigma_0$ if and only if it is smooth and of compact support on all Cauchy surfaces. Note that dynamical evolution in $\mathfrak{M}$ by "time" t corresponds to evaluation of the associated element of $\delta$ (and the canonically conjugate momentum $\pi$ of this solution) on the Cauchy surface $\Sigma_t$.

The symplectic structure, $\Omega$, on $\mathfrak{M}$ is given by

$$
\begin{array}{r l} \Omega ([ \phi_ {1}, \pi_ {1} ], [ \phi_ {2}, \pi_ {2} ]) & = \int_ {\Sigma_ {0}} (\pi_ {1} \phi_ {2} - \pi_ {2} \phi_ {1}) d ^ {3} x \\ & = \int_ {\Sigma_ {0}} [ \phi_ {2} n ^ {a} \nabla_ {a} \phi_ {1} - \phi_ {1} n ^ {a} \nabla_ {a} \phi_ {2} ] \sqrt {h} d ^ {3} x \end{array}\tag{4.2.6}
$$

Again, $\Omega$ is conserved for solutions, so we may view $\Omega$ as a bilinear map on $\mathcal{A}$, i.e., $\Omega: \mathcal{A} \times \mathcal{B} \to \mathbb{R}$.

As in Minkowski spacetime, we define the space, $\mathcal{T}$, of "test functions" on a globally hyperbolic curved spacetime, (M, $\mathsf{g}_{\mathsf{ab}}$), to be $\mathcal{T} = C_0^\infty(M)$. The existence of unique advanced and retarded Green's functions again allows us to define the map $E:\mathcal{T} \to \mathcal{S}$ by eq. (3.2.22). The proofs of the three properties of this map expressed in lemma 3.2.1 then generalize straightforwardly to curved spacetime. Thus, all of the mathematical structure used to formulate the quantum theory of a Klein-Gordon field in Minkowski spacetime carries over to globally hyperbolic curved spacetimes with one major exception: In a general, curved spacetime, there is no unique, natural analog of the space of "positive frequency solutions" used to define $\mathfrak{H}$.

Nevertheless, there is no difficulty in constructing a quantum field theory for the Klein-Gordon field as follows: Choose any bilinear map $\mu: \delta \times \delta \to \mathbb{R}$ such that for all $\psi_1 \in \delta$,

$$
\mu (\psi_ {1}, \psi_ {1}) = \frac {1}{4} \begin{array}{l l} \text {I.u.b.} & [ \Omega (\psi_ {1}, \psi_ {2}) ] ^ {2} \\ \psi_ {2} \neq 0 & \mu (\psi_ {2}, \psi_ {2}) \end{array}\tag{4.2.7}
$$

Construct the Hilbert space $\mathcal{H}$ and the projection map $K:\mathcal{S}\to\mathcal{H}$ by the algorithm given in section 3.2. Define the quantum field theory by taking the Hilbert space to be $\mathcal{F}_{s}(\mathcal{H})$ and representing the classical observables $\Omega(\psi,\cdot)$ for each $\psi\in\mathcal{S}$ by the operator

$$
\hat {\Omega} (\psi , \cdot) = \mathrm{i} a (\overline {{K \psi}}) - \mathrm{i} a ^ {\dagger} (K \psi)\tag{4.2.8}
$$

(see eq. (3.2.10)). Equivalently, for each test function $f \in \mathcal{T}$, define the "smeared Heisenberg field operator" $\hat{\phi}(f): \mathfrak{F}_s(\mathcal{H}) \to \mathfrak{F}_s(\mathcal{H})$ by

$$
\hat {\phi} (f) = i a (\overline {{K (E f)}}) - i a ^ {\dagger} (K (E f))\tag{4.2.9}
$$

The only unsatisfactory aspect of this construction is that it involves an arbitrary (i.e., unspecified) choice of the bilinear map $\mu$. Although, as discussed at the end of the next section, there never is any difficulty with the existence of $\mu$'s which satisfy eq. (4.2.7), in a general, curved spacetime there does not appear to be any "preferred" choice of $\mu$. There are two important ramifications of this fact.

First, since the choice of  $\mu$  is in one-to-one correspondence with the construction of the Hilbert space of states,  $\mathfrak{F}_{s}(\mathcal{H})$ , and since the Fock space structure of  $\mathfrak{F}_{s}(\mathcal{H})$ , in turn, allows one to define a notion of "particles", this means that there is no natural definition of "particles" in a general, curved spacetime. Indeed, although a considerable amount of effort has been expended by researchers to obtain a preferred definition of "particles", these efforts have not been successful, except in some restricted classes of spacetimes (most notably, the class of stationary spacetimes discussed in the next section) where symmetries or other structure can be used to naturally select a  $\mu$ . To put this statement in perspective, we should point out that there is no difficulty defining an approximate notion of "particles" when the spacetime is nearly flat (or, more generally, nearly stationary); more precisely, the notion of "particles" becomes highly ambiguous only for modes whose frequency is smaller than typical inverse timescales for the change of the metric. Thus, in our universe, serious difficulties would arise if we attempt to define a meaningful notion of "particles" whose wavelength is larger than the Hubble radius, but, as a practical matter, there is little difficulty employing a particle concept in most other circumstances. Nevertheless, as a matter of principle, it should be stressed that, in general, the notion of "particles" in curved spacetime is, at best, only an approximate one. While some readers familiar with standard presentations of quantum field theory in flat spacetime might be disturbed by the lack of a notion of "particles" in curved spacetime, we have taken great care to emphasize here that this should not be a cause of alarm, since the notion of "particles" plays no essential role in the formulation of quantum field theory. Indeed, I view the lack of an algorithm for defining a preferred notion of "particles" in quantum field theory in curved spacetime to be closely analogous to the lack of an algorithm for defining a preferred system of coordinates in classical general relativity. (Readers familiar only with presentations of special relativity based upon the use of global inertial coordinates might well find this fact to be alarming.) In both cases, the lack of an algorithm does not, by itself, pose any difficulty for the formulation of the theory.

However, a second, related ramification of the lack of a preferred choice of $\mu$ does pose a potentially serious difficulty with the formulation of quantum field theory in curved spacetime. If the Stone-von Neuman theorem (see theorem 2.2.1 above) were valid for a quantum theory corresponding to an infinite dimensional phase space, $\mathfrak{M}$, then the choice of $\mu$ would be of no consequence, since different choices of $\mu$ would lead to unitarily equivalent theories. In that case, the choice of $\mu$ would be exactly analogous to the choice of a coordinate system in classical general relativity in that, in both cases, the choice might affect the superficial appearance of some formulas but would not affect any physical predictions. However, in section 4.4 below, we shall see explicitly that when $\mathfrak{M}$ is infinite dimensional, different choices of $\mu$ can yield unitarily inequivalent theories. Thus, to define quantum field theory in a general curved spacetime, it might appear to be essential that we prescribe a unique unitary equivalence class of $\mu$'s. In fact, we shall see in section 4.6 that the imposition of the Hadamard condition on states does define a preferred unitary equivalence class of $\mu$'s in the case of a "closed universe" (i.e., a spacetime with compact Cauchy surface). However, it does not appear that a uniquely preferred unitary equivalence class of $\mu$'s exists for general spacetimes with a non-compact Cauchy surface. Fortunately, we shall see in section 4.5 below that this fact also does not pose a serious problem: Quantum field theory in curved spacetime can be formulated via the algebraic approach in a manner which does not require the specification of even a preferred unitary equivalence class of $\mu$'s.

Despite the lack of a completely general algorithm to define  $\mu$ , in stationary spacetimes (i.e., spacetimes possessing a time translation symmetry) there does exist a natural, unique choice of  $\mu$ . Furthermore, the notion of "particles" associated with this $\mu$ has a direct physical interpretation. We now shall describe this quantum field theory construction for stationary spacetimes.

## 4.3 Quantum Field Theory in Stationary Spacetimes

Let (M,  $g_{ab}$ ) be a globally hyperbolic spacetime which is stationary, i.e., (M,  $g_{ab}$ ) admits a one-parameter group of isometries,  $\alpha_{t}: M \rightarrow M$ , whose orbits are timelike. Let  $\xi^{a}$  denote the Killing vector field which generates these isometries. The basic idea of the quantum field construction in stationary spacetimes is to choose H to be the subspace of (complex) solutions which are "purely positive frequency" with respect to "Killing time" t (satisfying  $\xi^{a}\nabla_{a}t = 1$ ) when Fourier analyzed along the orbits of  $\xi^{a}$ . However, if one attempts to straightforwardly implement this construction in a naive manner, one encounters the difficulties that, a priori, it is not clear that solutions decay suitably rapidly for their Fourier transform along individual Killing orbits to exist, or that there are "sufficiently many" solutions that are purely positive frequency along all Killing orbits. Nevertheless, a mathematically precise implementation of this idea has been given by Ashtekar and Magnon (1975) and Kay (1978), and we now describe this construction.

First, in order to avoid possible "infra-red divergence" difficulties in the construction (see below), in general we must make the additional restrictions that the mass, m, of the Klein-Gordon field be strictly positive:

$$
m > 0\tag{4.3.1}
$$

and that there exists a Cauchy surface, $\Sigma$, such that on $\Sigma$ we have, for some $\varepsilon > 0$,

$$
- \xi^ {a} \xi_ {a} \geq - \varepsilon \xi^ {a} n _ {a} > \varepsilon^ {2}\tag{4.3.2}
$$

where  $n^{a}$  denotes the unit normal to  $\Sigma$ . Without the restrictions (4.3.1) and (4.3.2), the quantum field construction given below may still work, but it is not guaranteed to do so.

We complexify $\mathcal{S}$ and define an "energy inner product" on $\mathcal{S}^{\mathbb{C}}$ by

$$
<   \psi_ {1}, \psi_ {2} > = \int_ {\Sigma} T _ {a b} \xi^ {a} n ^ {b} \sqrt {h} d ^ {3} x\tag{4.3.3}
$$

where the classical stress-energy tensor,  $T_{ab}$ , on  $\delta^{①}$  is given by

$$
T _ {a b} (\psi_ {1}, \psi_ {2}) = \nabla_ {(a} \bar {\psi} _ {1} \nabla_ {b)} \dot {\psi} _ {2} - \frac {1}{2} g _ {a b} [ \nabla^ {c} \bar {\psi} _ {1} \nabla_ {c} \dot {\psi} _ {2} + m ^ {2} \bar {\psi} _ {1} \psi_ {2} ]\tag{4.3.4}
$$

(Note that the assumption that $m$ is positive is used here to ensure that $<, >$ is positive definite even if $\Sigma$ is compact.) Since $\psi_1$ and $\psi_2$ are solutions of the Klein-Gordon equation, we have $\nabla^a T_{ab} = 0$. Since $T_{ab} = T_{ba}$ and $\nabla_{(a\xi_b)} = 0$ by Killing's equation, it follows that $\nabla^a (T_{ab}\xi^b) = 0$. Hence, using Gauss' law, we see that $<, >$ is independent of the choice of Cauchy surface $\Sigma$. In particular, it follows that $<, >$ is invariant under the time translation map $\tau_t\colon \mathcal{B}^\mathbb{C}\to \mathcal{B}^\mathbb{C}$ defined by $\tau_t(\psi) = \psi o\alpha_{-t}$, since applying $\tau_t$ to the solutions is equivalent to applying $\alpha_{-t}$ to $\Sigma$.

Next, we complete $\mathcal{S}^{\mathfrak{C}}$ in the norm defined by $<,>$ to get a complex Hilbert space $\tilde{\mathfrak{H}}$. (It should be emphasized that $\tilde{\mathfrak{H}}$ is not the Hilbert space we seek; it is used only as an intermediate tool in the construction.) The time translation map $\tau_{t}$ extends to $\tilde{\mathfrak{H}}$ to define a strongly continuous, one-parameter, unitary group, $V_{t}$. By Stone's theorem, $V_{t}$ is of the form $V_{t} = \exp(-i\tilde{h} t)$, where $\tilde{h}: \tilde{\mathfrak{H}} \to \tilde{\mathfrak{H}}$ is self-adjoint. Note that from the definition of $\tau_{t}$, we have for all $\psi \in \mathcal{S}^{\mathfrak{C}}$,

$$
\tilde {h} \psi = i \mathfrak {S} _ {\xi} \psi\tag{4.3.5}
$$

where $\mathfrak{S}$ denotes the Lie derivative.

Now, define B: $\mathcal{B}^{\mathbb{C}} \times \mathcal{B}^{\mathbb{C}} \to \mathbb{C}$ by

$$
B (\psi_ {1}, \psi_ {2}) = \Omega (\overline {{\psi}} _ {1}, \psi_ {2})\tag{4.3.6}
$$

Using the definition of $\Omega$, eq.(4.2.6), together with eqs. (4.3.1), (4.3.2), and the Schwarz inequality, we obtain

(4.3.1)

$$
\left| B (\psi_ {1}, \psi_ {2}) \right| \leq C \left\| \psi_ {1} \right\| \left\| \psi_ {2} \right\|\tag{4.3.7}
$$

from which it follows that B extends continuously to a quadratic form on $\tilde{\mathfrak{K}}$. Furthermore, by a direct calculation using eq. (4.3.5) and the definitions of $\Omega$ and $<,>$, it may be verified that for all $\psi_1, \psi_2 \in \mathcal{S}^{\mathbb{C}}$, we have

$$
\mathrm{B} (\psi_ {1}, \widetilde {h} \psi_ {2}) = 2 i <   \psi_ {1}, \psi_ {2} >\tag{4.3.8}
$$

From eqs. (4.3.7) and (4.3.8) and the fact that $\delta^{\mathbb{C}}$ is dense in $\tilde{\mathfrak{H}}$, it follows that the spectrum of $\tilde{h}$ is bounded away from zero, so $\bar{h}^{-1}$ exists as a bounded operator on $\mathfrak{H}$.

Now, let $\tilde{\mathfrak{H}}^{+}$ be the positive spectral subspace of $\tilde{\mathsf{h}}$ in $\tilde{\mathfrak{H}}$ (defined via the spectral theorem), so that—in view of eq. (4.3.5)—$\tilde{\mathfrak{H}}^{+}$ may be interpreted as the subspace of "positive frequency solutions" in $\tilde{\mathfrak{H}}$. Let $K:\tilde{\mathfrak{H}}\to\tilde{\mathfrak{H}}^{+}$ denote the projection map onto $\tilde{\mathfrak{H}}^{+}$. For all $\psi_{1},\psi_{2}\in\mathcal{B}$, define $\mu:\mathcal{B}\times\mathcal{B}\to\mathbb{R}$ by

$$
\mu (\psi_ {1}, \psi_ {2}) = \operatorname{Im} B (K \psi_ {1}, K \psi_ {2}) = 2 \operatorname{Re} <   K \psi_ {1}, \tilde {h} ^ {- 1} K \psi_ {2} >\tag{4.3.9}
$$

Then $\mu$ satisfies eq. (4.2.7) with the least upper bound for $\psi_{2}$ in that equation attained by a sequence in $\delta$ approaching the vector $i(K\psi_{1}-K\psi_{1})$ in $\tilde{\mathfrak{H}}$. This defines the desired quantum field theory which naturally arises from the stationary symmetry. The "one-particle-Hilbert space", $\mathfrak{H}$, defined by the construction is just the completion of the space, $\tilde{\mathfrak{H}}^{+}$, of "positive frequency solutions" in the Klein-Gordon inner product (see eq. (3.2.19)). Note, however, that the construction avoided any direct attempt to take the "time Fourier transform" of solutions in $\delta$ along orbits of $\xi^{a}$. As already indicated above, significant technical difficulties would have arisen had we attempted to do so, since the time decay properties of solutions in general spacetimes—in particular, in spacetimes with a compact Cauchy surface—are such that this time Fourier transform may exist only in a distributional sense.

It is important to note that the discussion of the "particle interpretation" of states for quantum field theory in Minkowski spacetime given in section 3.3 carries over without any essential change to globally hyperbolic, stationary, curved spacetimes. Namely, a nearly "time-independent" (with respect to $\xi^{a}$) coupling of the quantum field $\phi$ to a time-independent quantum mechanical system will induce transitions of that system in exactly the same manner as discussed in section 3.3. Consequently, the states in the Hilbert space $\mathcal{F}_{s}(\mathcal{H})$ constructed above have the same type of particle interpretation as in Minkowski spacetime.

Now, consider a globally hyperbolic spacetime (M,  $g_{ab}$ ) which is "stationary in the past", i.e., suppose that for some Cauchy surface  $\Sigma$ , the past of  $\Sigma$  is isometric to the past of a Cauchy surface  $\Sigma'$  in some globally hyperbolic stationary spacetime (M',  $g'_{ab}$ ). Then the solution space,  $\delta$ , for (M,  $g_{ab}$ ) can be identified with the solution space,  $\delta'$ , for  $(M', g'_{ab})$  by identifying initial data for the solutions on corresponding Cauchy surfaces in the isometric regions. Hence, the  $\mu'$  defined on  $\delta'$  by eq. (4.3.9) gives rise to a quantum field construction on  $(M, g_{ab})$ . The one-particle Hilbert space for the quantum field on  $(M, g_{ab})$  which is obtained from  $\mu'$  is denoted as  $H_{in}$ . States in the Fock space  $\mathfrak{F}_{s}(\mathfrak{H}_{in})$  obtained from this construction will have a natural particle interpretation in the past, but not necessarily anywhere else in the spacetime. Similar considerations apply if  $(M, g_{ab})$  is merely "asymptotically stationary" in the past, i.e., if, under an appropriate identification of the given spacetime with a stationary spacetime  $(M', g'_{ab})$ , solutions in  $\delta$  suitably approach solutions in  $\delta'$  in the asymptotic past.

If (M,  $g_{ab}$ ) also is stationary (or asymptotically stationary) in the future, a similar quantum field construction yields a Fock space  $\mathfrak{F}_{s}(\mathfrak{H}_{\mathrm{out}})$ , whose states have a natural particle interpretation in the future. If this construction is unitarily equivalent to the one arising from  $H_{in}$ , the unitary map  $U:\mathfrak{F}_{s}(\mathfrak{H}_{\mathrm{in}})\to\mathfrak{F}_{s}(\mathfrak{H}_{\mathrm{out}})$  which implements this equivalence is known as the S-matrix. Thus, the S-matrix relates the particle description of states in the past with that in the future, and it thereby directly contains all information regarding "spontaneous particle creation" and scattering. We shall compute the S-matrix explicitly (in terms of operators describing classical scattering) in the next section.

Finally, we remark that the considerations of this section allow us to prove that for the Klein-Gordon field on an arbitrary globally hyperbolic spacetime, there always exists a bilinear map $\mu: \delta \times \delta \to \mathbb{R}$ satisfying eq. (4.2.7). Namely, given any globally hyperbolic spacetime (M, $g_{ab}$) with Cauchy surface $\Sigma$ we can construct a new globally hyperbolic "interpolating spacetime" ($\tilde{\mathsf{M}}$, $\tilde{\mathsf{g}}_{ab}$) with Cauchy surfaces $\tilde{\Sigma}_1, \tilde{\Sigma}_2$ such that the future of $\tilde{\Sigma}_1$ in $\tilde{\mathsf{M}}$ is isometric to the future of $\Sigma$ in M, and the past of $\tilde{\Sigma}_2$ is isometric to the past of a Cauchy surface in a stationary, globally hyperbolic spacetime, satisfying eq. (4.3.2) (see Appendix C of Fulling et al (1981)). In addition, in the case of a massless field on (M, $g_{ab}$) we may also "deform" m on ($\tilde{\mathsf{M}}, \tilde{\mathsf{g}}_{ab}$) to the past of $\tilde{\Sigma}_1$ (by treating it as an external potential) so that m is nonzero and constant in the past of $\tilde{\Sigma}_2$, in which case eq. (4.3.1) also is satisfied there. By identifying the solution space, $\delta$, for (M, $g_{ab}$) with the solution space $\tilde{\delta}$ for ($\tilde{\mathsf{M}}, \tilde{\mathsf{g}}_{ab}$) and, in turn, identifying $\tilde{\delta}$ with the solution space for the stationary spacetime, we thereby obtain the desired  $\mu$ .

Indeed, a much more direct proof of the existence of a bilinear map $\mu : \mathcal{B} \times \mathcal{B} \to \mathbb{R}$ satisfying eq. (4.2.7) can be given as follows (Chmielowski 1994). Start with any inner product, $<, >$, on $\mathcal{B}^{\mathbb{C}}$ whose associated norm satisfies the inequality

$$
\| \psi_ {1} \| \| \psi_ {2} \| \geq \frac {1}{2} | \Omega (\psi_ {1}, \psi_ {2}) |\tag{4.3.10}
$$

(An example of such an inner product is the sum of the $L^2$-norms of $\psi$ and its normal derivative on an arbitrary Cauchy surface $\Sigma$.) Complete $\mathcal{S}^\mathbb{C}$ in this inner product to get a complex Hilbert space $\mathcal{H}'$. Since the quadratic form $i\Omega(\psi_1,\psi_2)$ is bounded on $\mathcal{H}'$, it defines a bounded operator $A:\mathcal{H}'\to\mathcal{H}'$ such that $<\psi_1,A\psi_2>=i\Omega(\overline{\psi}_1,\psi_2)$. Furthermore, the antisymmetry property of $\Omega$ implies that $A$ is self-adjoint. We define $\mu:\mathcal{B}\times\mathcal{B}\to\mathbb{R}$ by

$$
\mu (\psi_ {1}, \psi_ {2}) = \frac {1}{2} <   \psi_ {1}, | A | \psi_ {2} >\tag{4.3.11}
$$

for all $\psi_1, \psi_2 \in \mathcal{S}$, where $|\mathrm{Al}:\mathfrak{H}' \to \mathfrak{H}'$ denotes the absolute value of A, i.e., the positive square root of $\mathrm{A}^\dagger\mathrm{A}$. Then, it is not difficult to verify that $\mu$ satisfies eq. (4.2.7) (see Chmielowski 1994). Indeed, the above stationary vacuum state construction is equivalent to defining $\mu$ by this algorithm, starting with the inner product (4.3.3). When $m > 0$, the $\mu$ obtained by this algorithm using the inner product (4.3.3) with $\xi^a$ replaced by $n^a$ defines a Hamiltonian diagonalization prescription for defining a vacuum state with respect to any Cauchy surface $\Sigma$ in any globally hyperbolic spacetime. However, unlike the stationary vacuum state construction, the vacuum state obtained by Hamiltonian diagonalization will, in general, depend upon the choice of Cauchy surface $\Sigma$.

The above argument establishes quantum field theory constructions of the type discussed in the previous section always exist in any globally hyperbolic spacetime. However, it is clear that the choice of  $\mu$  is highly nonunique. We turn now to an analysis of the necessary and sufficient conditions for two different choices of  $\mu$  to yield unitarily equivalent quantum field theories.

## 4.4 Unitary Equivalence; the S-matrix

Let $(\mathcal{S},\Omega)$ be an arbitrary real symplectic vector space, i.e., $\mathcal{S}$ is a vector space over $\mathbb{R}$ and the bilinear map $\Omega:\mathcal{S}\times\mathcal{S}\to\mathbb{R}$ is antisymmetric and nondegenerate. The case of interest for us, of course, is where $\mathcal{S}$ is the space of solutions to the Klein-Gordon equation in a globally hyperbolic spacetime having initial data in $C_0^\infty$, with $\Omega$ given by eq. (4.2.6); however, it is worth emphasizing that all the considerations of this section and the next require only the symplectic vector space structure of $(\mathcal{S},\Omega)$. Let $\mu_1:\mathcal{S}\times\mathcal{S}\to\mathbb{R}$ and $\mu_2:\mathcal{S}\times\mathcal{S}\to\mathbb{R}$ be two bilinear maps satisfying eq. (4.2.7). In the manner described previously, we can use these maps to construct, respectively, the Fock spaces $\mathfrak{F}_1=\mathfrak{F}_s(\mathfrak{H}_1)$ and $\mathfrak{F}_2=\mathfrak{F}_s(\mathfrak{H}_2)$ with operators $\hat{\Omega}_{1}(\psi,\cdot): \mathfrak{F}_1\to\mathfrak{F}_1$ and $\hat{\Omega}_{2}(\psi,\cdot): \mathfrak{F}_2\to\mathfrak{F}_2$ defined by eq. (4.2.8). We wish to know under what circumstances there will exist a unitary map $U:\mathfrak{F}_1\to\mathfrak{F}_2$ such that for all $\psi\in\mathcal{S}$ we have

$$
\cup \hat {\Omega} _ {1} (\psi , \cdot) \cup^ {- 1} = \hat {\Omega} _ {2} (\psi , \cdot)\tag{4.4.1}
$$

Furthermore, if such a U does exist, we wish to determine it explicitly.

There is a twofold purpose to our investigation of this question. First, it is important with regard to the formulation of quantum field theory in curved spacetime to understand the necessary and sufficient conditions for two different choices of $\mu$ to yield unitarily equivalent theories. In particular, if all choices of $\mu$ led to unitarily equivalent theories, the choice of $\mu$ would be irrelevant and the discussion of section 4.2 (together with the existence proof for $\mu$ given at the end of section 4.3) would completely specify the construction of quantum field theory in curved spacetime. However, as we shall see shortly, this is not the case. Secondly, as discussed near the end of the section 4.3, for a spacetime which is asymptotically stationary in both the past and future, we have two natural choices of $\mu$, namely $\mu_1 = \mu_{\text{in}}$ and $\mu_2 = \mu_{\text{out}}$. The S-matrix $U:\mathfrak{F}_1 \to \mathfrak{F}_2$ implementing the unitary equivalence of these constructions—if they are unitarily equivalent—yields all information regarding particle creation and scattering. Thus, it is of direct physical relevance to compute U. The basic analysis of the issue of unitary equivalence was given in Shale (1962). Our treatment below will follow closely that of Wald (1979a).

The analysis of unitary equivalence naturally divides into two cases:

case (i): There exist C,  $C' > O$  such that for all  $\psi \in \delta$  we have

$$
\mathrm{C} \mu_ {1} (\psi , \psi) \leq \mu_ {2} (\psi , \psi) \leq \mathrm{C} ^ {\prime} \mu_ {1} (\psi , \psi)\tag{4.4.2}
$$

case (ii): No such C, C' > O exist.

We claim, first, that unitary equivalence cannot hold in case (ii). Namely, if, say, there does not exist a $C > O$ such that $\mu_1(\psi, \psi) \leq \mu_2(\psi, \psi)/C$ for all $\psi \in \mathcal{S}$, then we can find a sequence $\{\psi_n\}$ in $\mathcal{S}$ such that $\mu_1(\psi_n, \psi_n) = 1$ for all $n$ but $\mu_2(\psi_n, \psi_n) \to 0$. Then, on $\mathfrak{F}_2$, the sequence of operators $\{\exp[i\hat{\Omega}_2(\psi_n, \cdot)] - I_2\}$ converges strongly to zero, i.e., when applied to any fixed vector in $\mathfrak{F}_2$, the resulting sequence of vectors converges to zero. However, on $\mathfrak{F}_1$ the sequence of vectors $\{\exp[i\hat{\Omega}_1(\psi_n, \cdot)] |0 >_1 - |0 >_1\}$ does not converge to zero. Hence if a unitary map $U$ satisfying eq. (4.4.1) existed, $U|0 >_1 \in \mathfrak{F}_2$ would contradict the strong convergence property in $\mathfrak{F}_2$.

We turn our attention, now, to case (i). Equation (4.4.2) implies that $\mu_{1}$ and $\mu_{2}$ define "equivalent norms" on $\mathcal{S}$, i.e., a sequence in $\mathcal{S}$ is Cauchy in $\mu_{1}$ if and only if it is Cauchy in $\mu_{2}$. Hence, the Cauchy completions of $\mathcal{S}$ in $\mu_{1}$ and $\mu_{2}$ may be identified and we will denote this completion as $\mathcal{S}_{\mu}$ (omitting the subscript 1 or 2). The two one-particle Hilbert spaces, $\mathcal{H}_{1}$ and $\mathcal{H}_{2}$—arising from $\mu_{1}$ and $\mu_{2}$, respectively, by the construction described in section 3.2—thus may be viewed as different subspaces of the same (complexified, completed) space $\mathcal{S}_{\mu}^{\mathcal{C}}$.

Now, define the inner product $2\mu_1(\overline{\psi}, \chi)$ on $\mathcal{S}_{\mu}^{\mathbb{C}}$ (see eq. (3.2.18)) and let $K_1: \mathcal{S}_{\mu}^{\mathbb{C}} \to \mathcal{H}_1$ denote the orthogonal projection map onto $\mathcal{H}_1$ arising from this inner product. Similarly, let $\overline{K}_1: \mathcal{S}_{\mu}^{\mathbb{C}} \to \overline{\mathcal{H}}_1$ denote the orthogonal projection map onto $\overline{\mathcal{H}}_1$ in this inner product. Since $\mathcal{H}_1$ and $\overline{\mathcal{H}}_1$ are orthogonal subspaces which span $\mathcal{S}_{\mu}^{\mathbb{C}}$, we have $K_1 + \overline{K}_1 = I$ on $\mathcal{S}_{\mu}^{\mathbb{C}}$. Let $K_2: \mathcal{S}_{\mu}^{\mathbb{C}} \to \mathcal{H}_2$ and $\overline{K}_2: \mathcal{S}_{\mu}^{\mathbb{C}} \to \overline{\mathcal{H}}_2$ denote the similar orthogonal projection maps for the inner product $2\mu_2(\overline{\psi}, \chi)$ on $\mathcal{S}_{\mu}^{\mathbb{C}}$. By eqs. (4.2.8) and (4.4.1), unitary equivalence of the two constructions holds if and only if there exists a unitary map $U: \mathfrak{F}_s(\mathcal{H}_1) \to \mathfrak{F}_s(\mathcal{H}_2)$ such that for all $\psi \in \mathcal{S}$ we have

$$
\mathrm{U} [ \mathrm{i} \mathrm{a} _ {1} (\overline {{\mathrm{K}}} _ {1} \psi) - \mathrm{i} \mathrm{a} _ {1} ^ {\dagger} (\mathrm{K} _ {1} \psi) ] \mathrm{U} ^ {- 1} = \mathrm{i} \mathrm{a} _ {2} (\overline {{\mathrm{K}}} _ {2} \psi) - \mathrm{i} \mathrm{a} _ {2} ^ {\dagger} (\mathrm{K} _ {2} \psi)\tag{4.4.3}
$$

where  $a_{1}$ ,  $a_{1}^{\dagger}$  and  $a_{2}$ ,  $a_{2}^{\dagger}$  are the annihilation and creation operators on $\mathfrak{F}_{s}(\mathcal{H}_{1})$ and $\mathfrak{F}_{s}(\mathcal{H}_{2})$, respectively. By complex linearity, eq. (4.4.3) must hold for all $\psi \in \mathcal{B}^{\mathbb{C}}$. By continuity, eq. (4.4.3) also must hold for all $\psi \in \mathcal{B}_{\mu}^{\mathbb{C}}$. Let $A: \mathcal{H}_{2} \to \mathcal{H}_{1}$ and $B: \mathcal{H}_{2} \to \overline{\mathcal{H}}_{1}$ denote the restrictions of $K_{1}$ and $\overline{K}_{1}$, respectively, to the subspace $\mathcal{H}_{2}$ of $\mathcal{B}_{\mu}^{\mathbb{C}}$. Similarly, let $C: \mathcal{H}_{1} \to \mathcal{H}_{2}$ and $D: \mathcal{H}_{1} \to \overline{\mathcal{H}}_{2}$ denote the restrictions of $K_{2}$ and $\overline{K}_{2}$, respectively, to $\mathcal{H}_{1}$. Then, choosing $\psi \in \overline{\mathcal{H}}_{1}$ and writing $\chi = \overline{\psi}$, we see that unitary equivalence implies that for all $\chi \in \mathcal{H}_{1}$, we have

$$
\mathrm{Ua} _ {1} (\overline {{\chi}}) \mathrm{U} ^ {- 1} = \mathrm{a} _ {2} (\overline {{\mathrm{C}}} \overline {{\chi}}) - \mathrm{a} _ {2} ^ {\dagger} (\overline {{\mathrm{D}}} \overline {{\chi}})\tag{4.4.4}
$$

It follows from eq. (4.4.2) that the operators A, B, C, D are bounded. In addition, these operators satisfy a number of properties arising directly from their definition. In particular, let $\chi, \psi \in \mathfrak{H}_2$. Then, we have

$$
\begin{array}{r l} (\psi , \chi) _ {\mathfrak {H} _ {2}} & = - \mathrm{i} \Omega (\overline {{\psi}}, \chi) \\ & = - \mathrm{i} \Omega (\overline {{K _ {1} \psi + \overline {{K}} _ {1} \psi}}, K _ {1} \chi + \overline {{K}} _ {1} \chi) \\ & = (A \psi , A \chi) _ {\mathfrak {H} _ {1}} - (B \psi , B \chi) _ {\overline {{\mathfrak {H}}} _ {1}} \end{array}\tag{4.4.5}
$$

(No "cross terms" arise since $\Omega(\overline{\rho},\lambda)=0$ for all $\rho\in\overline{\mathcal{K}}_{1},\lambda\in\mathcal{K}_{1}$.) Thus, we obtain

$$
\mathsf {A} ^ {\dagger} \mathsf {A} - \mathsf {B} ^ {\dagger} \mathsf {B} = \mathsf {I}\tag{4.4.6}
$$

A similar calculation starting with $\chi \in \mathcal{H}_2, \psi \in \overline{\mathcal{H}}_2$ yields

$$
\mathsf {A} ^ {\dagger} \overline {{\mathsf {B}}} = \mathsf {B} ^ {\dagger} \overline {{\mathsf {A}}}\tag{4.4.7}
$$

where the bar denotes the corresponding map between the complex conjugate spaces (see Appendix A.2). In an exactly similar manner, we obtain

$$
\mathrm{C} ^ {\dagger} \mathrm{C} - \mathrm{D} ^ {\dagger} \mathrm{D} = \mathrm{I}\tag{4.4.8}
$$

$$
\mathrm{C} \dagger \overline {\mathrm{D}} = \mathrm{D} \dagger \overline {\mathrm{C}}\tag{4.4.9}
$$

In addition, for $\psi \in \mathcal{H}_1$, $\chi \in \mathcal{H}_2$, we find

$$
\begin{array}{r l} (\psi , A \chi) _ {\mathfrak {H} _ {1}} & = - \mathrm{i} \Omega (\overline {{\psi}}, K _ {1} \chi) \\ & = - \mathrm{i} \Omega (\overline {{\psi}}, K _ {1} \chi + \overline {{K}} _ {1} \chi) \\ & = - \mathrm{i} \Omega (\overline {{\psi}}, \chi) \\ & = - \mathrm{i} \Omega (\overline {{K _ {2} \psi + \overline {{K}} _ {2} \psi}}, \chi) \\ & = - \mathrm{i} \Omega (\overline {{K _ {2} \psi}}, \chi) \\ & = (C \psi , \chi) _ {\mathfrak {H} _ {2}} \end{array}\tag{4.4.10}
$$

Thus, we have

$$
\mathsf {A} ^ {\dagger} = \mathsf {C}\tag{4.4.11}
$$

Similarly, we obtain

$$
\overline {{B}} ^ {\dagger} = - D\tag{4.4.12}
$$

Note that eqs. (4.4.6) and (4.4.8) imply that $A^{-1}$ and $C^{-1}$ exist as bounded operators.

A unitary map U satisfying eq. (4.4.4) with A, B, C, D satisfying eqs. (4.4.6)-(4.4.9) and (4.4.11)-(4.4.12) is known as a Bogoliubov transformation. We wish to determine the conditions under which a Bogoliubov transformation exists and, if it does, to obtain it explicitly. We proceed straightforwardly by supposing that U exists and attempting to solve for

$$
\Psi = \cup | 0 > _ {1}\tag{4.4.13}
$$

We expand $\Psi\in\mathcal{F}_{s}(\mathscr{K}_{2})$ in terms of its "n-particle amplitudes" as

$$
\Psi = \mathsf {c} (1, \psi^ {\mathsf {a}}, \psi^ {\mathsf {a b}}, \psi^ {\mathsf {a b c}}, \dots)\tag{4.4.14}
$$

(The index notation used here is explained in Appendix A.3. For convenience in defining $\psi^{a_1\cdots a_n}$, we have implicitly assumed in writing this equation that the "vacuum entry" of $\Psi$ is nonzero; that there is no loss of generality in this assumption can be seen easily from the analysis given below.). Let $\xi \in \mathfrak{H}_2$, choose $\chi = C^{-1}\xi$, and apply eq. (4.4.4) to $\Psi$. The left side vanishes, so we obtain, for all $\xi \in \mathfrak{H}_2$,

$$
0 = [ \mathsf {a} _ {2} (\overline {{\xi}}) - \mathsf {a} _ {2} ^ {\dagger} (\mathfrak {C} \overline {{\xi}}) ] \Psi\tag{4.4.15}
$$

where the operator $\mathcal{E}:\overline{\mathcal{H}}_{2}\to\mathcal{H}_{2}$ is defined by

$$
\hat {\mathbf {G}} = \bar {\mathbf {D}} \bar {\mathbf {C}} ^ {- 1}\tag{4.4.16}
$$

It follows from eq. (4.4.9) that $\mathcal{E}$ is symmetric, i.e., $\bar{\mathcal{E}}^{\dagger} = \mathcal{E}$.

Equation (4.4.15) yields an infinite sequence of equations for the n-particle amplitudes,  $\psi^{a}$ ,  $\psi^{ab}$ ,  $\psi^{abc}$ , ..., of  $\Psi$ . The first four of these equations are,

$$
\overline {{\xi}} _ {a} \psi^ {a} = 0\tag{4.4.17}
$$

$$
\sqrt {2} \overline {{\xi}} _ {a} \psi^ {a b} = (\mathcal {E} \overline {{\xi}}) ^ {b}\tag{4.4.18}
$$

$$
\sqrt {3} \bar {\xi} _ {a} \psi^ {a b c} = \sqrt {2} (\mathcal {E} \bar {\xi}) ^ {(b} \psi^ {c)}\tag{4.4.19}
$$

$$
\sqrt {4} \bar {\xi} _ {a} \psi^ {a b c d} = \sqrt {3} (\mathcal {E} \bar {\xi}) ^ {(b} \psi^ {c d)}\tag{4.4.20}
$$

where it is understood that these relations must hold for all $\xi \in \mathcal{H}_2$. The unique solution to eq. (4.4.17) is $\psi^a = 0$. By induction all the n-particle amplitudes vanish for odd $n$. On the other hand, eq. (4.4.18) implies that—when viewed as a map from $\overline{\mathcal{H}}_2 \to \mathcal{H}_2 - \psi^{ab}$ must equal $\mathcal{E} / \sqrt{2}$. However, $\psi^{ab}$ is not an arbitrary map: It is symmetric, $\psi^{ab} = \psi^{ba}$, and satisfies $\psi^{ab} \overline{\psi}_{ab} < \infty$ (see sections A.2 and A.3 of the Appendix). We already noted above that $\mathcal{E}$ is symmetric. Hence, a solution to eq. (4.4.18) exists if and only if $\mathcal{E}$ satisfies

$$
\operatorname{tr} (\mathcal {E} ^ {\dagger} \mathcal {E}) <   \infty .\tag{4.4.21}
$$

Since both C and  $C^{-1}$  are bounded, eq. (4.4.21) is equivalent to the condition  $\mathrm{tr}(D^{\dagger}D) < \infty$ ; by eq. (4.4.12) and the cyclic property of traces, it also is equivalent to  $\mathrm{tr}(B^{\dagger}B) < \infty$ . In terms of the original quantities  $\mu_{1}$  and  $\mu_{2}$ , these conditions, in turn, are equivalent to the condition that the linear map  $Q: S_{\mu} \rightarrow S_{\mu}$  defined by

$$
\mu_ {1} (\psi_ {1}, Q \psi_ {2}) = \mu_ {2} (\psi_ {1}, \psi_ {2}) - \mu_ {1} (\psi_ {1}, \psi_ {2})\tag{4.4.22}
$$

be of trace class.

If eq. (4.4.21) holds, by induction the solution obtained for  $\Psi$  is

$$
\Psi = c (1, 0, \sqrt {\frac {1}{2}} \varepsilon^ {a b}, 0, \sqrt {\frac {3 \cdot 1}{4 \cdot 2}} \varepsilon^ {(a b} \varepsilon^ {c d)}, 0, \dots)\tag{4.4.23}
$$

where $\varepsilon^{ab}$ denotes the "two-particle state" (i.e., the element of $\mathfrak{H}_2\otimes \mathfrak{H}_2$) corresponding to the map $\mathcal{E}$. It can be shown (Wald 1979a) that eq. (4.4.23) defines a (finite norm) state in $\mathfrak{F}_s(\mathfrak{H}_2)$. The constant $c$ is determined (up to phase) by the condition that $\| \Psi \| = 1$, as is required for $U$ to be unitary.

The above analysis has merely determined the action of U (if it exists) on the state  $|0\rangle_{1}$ , given that eq.(4.4.21) holds. However, the action of U on an arbitrary one-particle state,  $a_{1}^{\dagger}(\chi)|0\rangle_{1}$ , is determined by applying the adjoint of eq. (4.4.4) to  $\Psi = U|0\rangle_{1}$ . By induction, we similarly can calculate uniquely how U must act on an arbitrary n-particle state. Since these states span  $\mathcal{F}_{s}(\mathcal{H}_{1})$  we see that U is uniquely determined. Existence and unitarity of U (given eq. (4.4.21)) then can be established straightforwardly (see Wald (1979a)). Consequently, we obtain the following theorem, which achieves the main mathematical objective set forth at the beginning of this section:

Theorem 4.4.1 : The necessary and sufficient conditions for the quantum field theories defined by the norms $\mu_1$ and $\mu_2$ to be unitarily equivalent are that (a) eq. (4.4.2) holds and (b) the operator Q defined by eq. (4.4.22) be of trace class (or, equivalently, that eq. (4.4.21) holds, which, in turn, is equivalent to the conditions $\mathrm{tr}(D^{\dagger}D) < \infty$ or $\mathrm{tr}(B^{\dagger}B) < \infty$).

With regard to the physical applications of our results, eq. (4.4.23) gives an explicit solution to the problem of spontaneous particle creation from the vacuum in spacetimes which are asymptotically stationary in the past and future. (Note that eq. (4.4.23) also may be interpreted as yielding the most general form of a "squeezed vacuum state"; we had promised in section 2.3 that we would provide such a formula.) One immediate consequence of eq. (4.4.23), is that particles always are created in pairs. Furthermore, since $\mathcal{E} \neq 0$ if and only if $D \neq 0$, we see that there will be a nonvanishing amplitude for spontaneous particle creation if and only if, classically, some solution which oscillates with purely positive frequency in the asymptotic past picks up a nonvanishing negative frequency part in the asymptotic future.

Note that if $\mathcal{B}$ is finite dimensional, conditions (a) and (b) of theorem 4.4.1 hold automatically, so unitary equivalence always holds. Thus, our results are consistent with the Stone-von Neumann theorem. However, if $\delta$ is infinite dimensional these conditions need not hold, and unitarily inequivalent constructions exist. In particular, even if eq. (4.4.2) holds, eq. (4.4.21) is a nontrivial restriction. To show this—and, in particular, thereby demonstrate explicitly the existence of unitarily inequivalent constructions—let $\mu_1: \delta \times \delta \to \mathbb{R}$ satisfy eq. (4.2.7). (As discussed at the end of section 4.3, there is no difficulty in obtaining such a $\mu_1$ in any globally hyperbolic, curved spacetime.) We complete $\delta$ in this norm to obtain a real Hilbert space $\delta_{\mu_1}$. By a Gram-Schmidt type procedure, we may choose an orthonormal basis of $\delta_{\mu_1}$ (in the inner product $2\mu_1$) of the form $\{\psi_1, \chi_1, \psi_2, \chi_2, \ldots\}$ such that $\Omega(\psi_i, \psi_j) = \Omega(\chi_i, \chi_j) = 0$ and $\Omega(\psi_i, \chi_j) = \delta_{ij}$. We write the basis expansion of any $\psi \in \delta_{\mu_1}$ as

$$
\psi = \sum_ {i} [ \alpha_ {i} \psi_ {i} + \beta_ {i} \chi_ {i} ]\tag{4.4.24}
$$

Now, let  $\{c_{i}\}$  be any bounded sequence of real numbers such that

$$
\sum_ {i} \sinh^ {2} c _ {i} = \infty\tag{4.4.25}
$$

Define μ₂:δ×δ→R by

$$
\mu_ {2} (\psi , \psi^ {\prime}) = \sum_ {i} \left\{\alpha_ {i} \alpha_ {i} ^ {\prime} \left[ \cosh c _ {i} + \sinh c _ {i} \right] ^ {2} + \beta_ {i} \beta_ {i} ^ {\prime} \left[ \cosh c _ {i} - \sinh c _ {i} \right] ^ {2} \right\} \tag {4.4.26}\tag{4.4.26}
$$

for all $\psi, \psi' \in \mathcal{B}$. Then it is straightforward to verify that $\mu_2$ satisfies eq. (4.2.7), that eq. (4.4.2) holds, but that eq. (4.4.21) fails. Thus, both $\mu_1$ and $\mu_2$ give rise to well defined quantum field theory constructions, but these quantum field theories are unitarily inequivalent.

As discussed at the end of section 4.2, there does not appear to be any natural choice of $\mu$ in an arbitrary globally hyperbolic curved spacetime, nor does there appear to be any natural choice of unitary equivalence class of $\mu$'s in spacetimes with a noncompact Cauchy surface. It might seem that the existence of unitarily inequivalent constructions and the lack of a criterion as to which construction to choose would pose an insurmountable obstacle to the formulation of quantum field theory in curved spacetime. However, in the next section, we shall see how the algebraic formulation quantum field theory provides a completely satisfactory means of overcoming this apparent difficulty.

## 4.5 The Algebraic Approach

In the approach usually taken to the formulation of a quantum theory, one first constructs states as vectors in a Hilbert space $\mathfrak{F}$ (or, more generally, as density matrices on $\mathfrak{F}$). One then defines observables as operators on $\mathfrak{F}$ which "act upon" the states. The basic strategy of the algebraic approach is, in essence, to reverse the roles played by states and observables in the following sense: One begins by constructing observables as elements of an abstract algebra. One then defines states as objects which "act upon" observables by associating a real number to each observable. This action corresponds to "taking expectation values" in the usual approach. The crucial advantage of the algebraic approach is that it thereby allows one to treat all states—in particular, states arising in unitarily inequivalent quantum field theory constructions—on an equal footing, thereby enabling one to define the theory without the need to select a preferred construction.

The key observation which makes the algebraic approach viable for quantum field theory in curved spacetime is that—although unitarily inequivalent field theory constructions exist—the algebraic structure of the field operators in the unitarily inequivalent constructions are still "the same". In other words, even when $\{\mathfrak{F}_{s}(\mathcal{H}_{1}),\hat{\Omega}_{1}(\psi ,\cdot)\}$ and $\{\mathfrak{F}_s(\mathcal{H}_2),\hat{\Omega}_2(\psi ,\cdot)\}$ are unitarily inequivalent, the algebraic relations satisfied by the collection of operators $\{\hat{\Omega}_1(\psi ,\cdot)\}$ on $\mathfrak{F}_s(\mathcal{H}_1)$ are the same as those satisfied by the operators $\{\hat{\Omega}_2(\psi ,\cdot)\}$ on $\mathfrak{F}_s(\mathcal{H}_2)$. This assertion can be made mathematically precise as follows:

Let $(\mathcal{S},\Omega)$ be a symplectic vector space with inner product $\mu : \mathcal{S} \times \mathcal{S} \to \mathbb{R}$ satisfying eq. (4.2.7). Perform the quantum field construction described in section 4.2 to obtain the Hilbert space $\mathfrak{F} = \mathfrak{F}_{s}(\mathfrak{K})$ and self-adjoint operators $\hat{\Omega} (\psi ,\cdot)$. Define the unitary operators $\hat{W} (\psi)$ by

$$
\hat {W} (\psi) = \exp [ i \hat {\Omega} (\psi , \cdot) ]\tag{4.5.1}
$$

Then the $\hat{W} (\psi)$ satisfy the Weyl relations:

$$
\hat {W} (\psi_ {1}) \hat {W} (\psi_ {2}) = \exp [ i \Omega (\psi_ {1}, \psi_ {2}) / 2 ] \hat {W} (\psi_ {1} + \psi_ {2})\tag{4.5.2}
$$

$$
\hat {\mathsf {W}} ^ {\dagger} (\psi) = \hat {\mathsf {W}} (- \psi)\tag{4.5.3}
$$

(see eqs. (2.2.6) and (2.2.7)). Now, the collection, $\mathfrak{L}(\mathfrak{F})$, of all bounded linear maps on $\mathfrak{F}$ has the natural structure of a $C^*$-algebra (defined in Appendix A.1), with the "\*-operation" corresponding to taking adjoints. The linear maps which can be expressed as finite, complex linear combinations of $\hat{W}(\psi)$'s comprise a subalgebra of $\mathfrak{L}(\mathfrak{F})$. By taking the closure of this subalgebra in the norm provided by $\mathfrak{L}(\mathfrak{F})$, we obtain a $C^*$-subalgebra, $\mathcal{A}$, of $\mathfrak{L}(\mathfrak{F})$, known as the Weyl algebra. The key fact (Slawny 1972) about this construction is that $\mathcal{A}$—viewed as an abstract $C^*$-algebra—does not depend upon the choice of $\mu$. In other words, although two inner products $\mu_1$ and $\mu_2$ satisfying eq. (4.2.7) may define unitarily inequivalent quantum field theory constructions, the $C^*$-algebras, $\mathcal{A}_1$ and $\mathcal{A}_2$, to which they give rise are isomorphic.

This fact allows us to define the fundamental observables for quantum field theory in a curved spacetime to be elements of the Weyl algebra, $\mathcal{A}$, constructed from the symplectic vector space of classical solutions in the manner described above (choosing any $\mu$ which satisfies eq. (4.2.7)). We then define a state, $\omega$, of the quantum field to be a linear map $\omega: \mathcal{A} \to \mathbb{C}$ satisfying the positivity condition

$$
\omega \left(\mathrm{A} ^ {*} \mathrm{A}\right) \geq 0\tag{4.5.4}
$$

for all $A \in \mathcal{A}$, as well as the normalization condition

$$
\omega (I) = 1\tag{4.5.5}
$$

where I denotes the identity element of A.

Several points concerning these definitions should be noted. First, although the properties of the Weyl algebra, $\mathcal{A}$, related to its C\*-algebra norm are useful for some purposes, for most applications only the \*-algebra structure is needed. Natural alternative choices for a \*-algebra of fundamental observables can be made (such as the algebra $\mathcal{A}'$ described in Kay and Wald (1991)). Such alternative choices give rise to technically inequivalent notions of states.

Second, the two-point function of the quantum field in state  $\omega$  may be defined in terms of its action on Weyl algebra elements  $W(\psi)$  by

$$
\left. <   \hat {\Omega} (\psi_ {1}, \cdot) \hat {\Omega} (\psi_ {2}, \cdot) > _ {\omega} = - \frac {\partial^ {2}}{\partial s \partial t} \left\{\omega [ W (s \psi_ {1} + t \psi_ {2}) ] \exp (\mathrm{i} s t \Omega (\psi_ {1}, \psi_ {2}) / 2) \right\} \right| _ {s = t = 0}\tag{4.5.6}
$$

provided that the derivatives appearing on the right side of eq. (4.5.6) exist. (The two-point function is undefined if these derivatives do not exist.) Using the correspondence between solutions and test functions given by lemma 3.2.1, we may view the two-point function as a bi-distribution on spacetime, which we shall denote as $<\phi(x_1)\phi(x_2)>_\omega$. The higher n-point functions of the quantum field are defined similarly. The specification of a state, $\omega$, on $\mathcal{A}$ corresponds, in essence, to the specification of all the smeared n-point functions of the quantum field.

Third, although $\mathcal{A}$ thus encompasses a wide class of observables, it should be noted that there are other physically relevant observables in the theory besides these. In particular, the stress-energy tensor of the quantum field is not in any sense represented as an element of $\mathcal{A}$. Thus, one should not view $\mathcal{A}$ as encompassing all observables of the theory; rather, one should view $\mathcal{A}$ as encompassing a "minimal" collection of observables, which is sufficiently large to enable the theory to be formulated. One may later wish to enlarge $\mathcal{A}$ and/or further restrict the notion of "state" in order to accommodate the existence of additional observables. Indeed, as we shall see in section 4.6, the restriction to states which satisfy the "Hadamard condition" appears necessary in order to define the expected stress-energy tensor.

Finally, it is worth commenting that the simple form of the positivity condition (4.5.4) on states is quite deceptive. Typically, it is highly nontrivial to check that a plausible candidate for a state actually satisfies eq. (4.5.4). In particular, since eq. (4.5.4) is nonlinear in A, it does not suffice to check that eq. (4.5.4) holds for a basis of $\mathcal{A}$.

What is the relationship between the algebraic notion of states defined above and the notion of states arising from the quantum field theory constructions of section 4.2? A quantum field theory construction gives rise to the Hilbert space $\mathfrak{F}_{\mathrm{s}}(\mathcal{K})$ and a representation of the Weyl algebra, $\mathcal{A}$, on $\mathcal{F}$. However, given any density matrix, $\rho:\mathcal{F}\to\mathcal{F}$ on any Hilbert space, $\mathcal{F}$, which carries a representation, $\pi:\mathcal{A}\to\mathcal{L}(\mathcal{F})$, of $\mathcal{A}$, we obtain an algebraic state $\omega:\mathcal{A}\to\mathbb{C}$ via

$$
\omega (\mathsf {A}) = \operatorname{tr} [ \rho \pi (\mathsf {A}) ]\tag{4.5.7}
$$

Thus, in particular, all states arising in all quantum field theory constructions of section 4.2 give rise to algebraic states. A converse of this result is contained in the following theorem:

Theorem 4.5.1 (GNS construction): Let $\mathcal{A}$ be a $C^*$-algebra with identity element and let $\omega:\mathcal{A}\to\mathbb{C}$ be a state. Then there exists a Hilbert space $\mathcal{F}$, a representation $\pi:\mathcal{A}\to\mathcal{L}(\mathcal{F})$, and a vector $|\Psi\rangle\in\mathcal{F}$ such that

$$
\omega (\mathsf {A}) = \langle \Psi | \pi (\mathsf {A}) | \Psi \rangle\tag{4.5.8}
$$

satisfying the additional property that $|\Psi\rangle$ is cyclic, i.e., the vectors $\{\pi(A)|\Psi\rangle\}$ for all $A \in \mathcal{A}$ comprise a dense subspace of $\mathfrak{F}$. Furthermore, the triple $(\mathfrak{F}, \pi, |\Psi\rangle)$ is uniquely determined (up to unitary equivalence) by these properties.

Sketch of the Construction of  $(\mathcal{F}, \pi, |\Psi\rangle)$ : We use the state  $\omega$  to define the bilinear map,

$$
\langle \mathrm{A}, \mathrm{B} \rangle_ {\mathcal {A}} \equiv \omega (\mathrm{A} ^ {*} \mathrm{B})\tag{4.5.9}
$$

taking $\overline{\mathcal{A}}\times \mathcal{A}\to \mathbb{C}$. This map is non-negative by eq. (4.5.4), so eq. (4.5.9) will define an inner product on $\mathcal{A}$ unless it happens that $\omega (\mathrm{A}^{*}\mathrm{A}) = 0$ for some $\mathsf{A}\neq 0$. However, if that occurs, we can "factor out" by such A's, in which case eq. (4.5.9) defines a positive-definite inner product on the factor space. We then complete $\mathcal{A}$ (or the factor space) in the norm defined by (4.5.9) to get a Hilbert space $\mathfrak{F}$. We then get a representation, $\pi :\mathcal{A}\rightarrow \mathfrak{B}(\mathfrak{F})$, by having $\mathcal{A}$ act upon itself (or its factor space) by multiplication and extending this action to $\mathfrak{F}$ by continuity. Finally, the desired cyclic vector $|\Psi \rangle \in \mathfrak{F}$ simply corresponds to the identity element of $\mathcal{A}$. Further details of the proof of theorem 4.5.1 can be found, e.g., in Simon (1972).

Given an algebraic state,  $\omega$ , we refer to the collection of all density matrices on its GNS Hilbert space as the folium of  $\omega$ .

To illustrate further the algebraic viewpoint on states and the nature of the GNS construction, let $(\mathcal{S},\Omega)$ denote the symplectic vector space of solutions to the Klein-Gordon equation on a globally hyperbolic spacetime, and let $\mu : \mathcal{S} \times \mathcal{S} \to \mathbb{R}$ be an arbitrary (real) inner product on $\mathcal{A}$. Define $\omega:\mathcal{A}\to\mathbb{C}$ by the condition that

$$
\omega [ \mathsf {W} (\psi) ] = \exp (- \mu (\psi , \psi) / 2)\tag{4.5.10}
$$

for all $\psi \in \mathcal{S}$; $\omega$ then uniquely extends to $\mathcal{A}$ by linearity and continuity. Although $\omega$ clearly satisfies the positivity condition (4.5.4) for the elements of the form $W(\psi)$, it does not automatically satisfy this condition for (complex) linear combinations of these elements. However, it turns out that the condition

$$
\mu (\psi_ {1}, \psi_ {1}) \mu (\psi_ {2}, \psi_ {2}) \stackrel {{\geq}} {{=}} \frac {1}{4} [ \Omega (\psi_ {1}, \psi_ {2}) ] ^ {2}\tag{4.5.11}
$$

is necessary and sufficient for the positivity of $\omega$ on $\mathcal{A}$. In particular, when $\mu$ satisfies eq. (4.2.7), $\omega$ is a state. The GNS construction for $\omega$ in this case is equivalent to the construction given in section 4.2 of the Fock space, $\mathfrak{F}_{s}(\mathfrak{H})$, with the field operators represented by eq. (4.2.8), and with $|\Psi\rangle = |0\rangle$ serving as the cyclic vector. Thus, all states in all quantum field theory constructions of the type described in section 4.2 are encompassed by the folia of states of the form (4.5.10) with $\mu$ satisfying (4.2.7).

The map $\omega: \mathcal{A} \to \mathbb{C}$ determined by eq. (4.5.10) also defines a state when $\mu$ merely satisfies eq. (4.5.11) without "saturating" this inequality, i.e., when eq. (4.2.7) fails to hold. Any state $\omega$ of the form (4.5.10) with $\mu$ satisfying (4.5.11) is referred to as a quasi-free state. The GNS construction for an arbitrary quasi-free state again possesses a natural Fock space structure (see, e.g., Kay and Wald (1991) for details). However, if $\mu$ fails to satisfy eq. (4.2.7), then the quasi-free state fails to be a pure state (see below) and the representation of $\mathcal{A}$ provided by the GNS construction is reducible. In stationary spacetimes, thermal equilibrium states at finite temperature are represented by quasi-free states which fail to satisfy eq. (4.2.7). In a spacetime with a noncompact Cauchy surface, states in the folium of a thermal equilibrium state do not, in general, lie in the folium of any quasi-free state with $\mu$ satisfying eq. (4.2.7).

Even the folia of all quasi-free states do not by any means encompass all algebraic states. Thus, the algebraic notion of states corresponds to an enlargement of the notion of states that goes significantly beyond that obtained by all possible quantum field theory constructions of the type considered in section 4.2. However, in my view, little, if any, harm is done by this enlargement. In particular, one can always restrict attention to any particular subclass of states which one wishes to consider. The key point is that the algebraic approach gives a (mathematically precise and elegant) means of formulating quantum field theory in curved spacetime without forcing one to make arbitrary choices, such as the specification of a particular  $\mu$  satisfying eq. (4.2.7). In particular, the algebraic approach allows one to treat states arising in unitarily inequivalent constructions in a unified manner.

The above discussion has laid out the basic mathematical framework of the algebraic formulation of quantum field theory in curved spacetime. However, an issue concerning how to make physical predictions from the theory for the outcomes of measurements remains to be addressed. In the usual Hilbert space approach, an observable is represented by a self-adjoint operator, A, which, by the spectral theorem, possesses an associated family of projection operators. If the system is in the (normalized) state $\Psi$, the probability that a measurement of A will yield a value in the interval $I \subset \mathbb{R}$ is given by $\|P\Psi\|^{2}$, where P denotes the projection operator of A for the interval I. The information about this measurement can then be taken into account by "state vector reduction", i.e., by replacing $\Psi$ with $P\Psi/\|P\Psi\|$ in subsequent evolution when a "yes-no" measurement of whether A has its value in I yields a "yes" result. This prescription leads to the following more general rule: In the Heisenberg representation, for a state represented by the density matrix $\rho$ (normalized so that $\mathrm{tr}_{\mathsf{p}} = 1$), the probability, p, that a measurement of the self-adjoint observables $A_{1},\ldots,A_{n}$ made at the sequence of times $t_{1}<...< t_{n}$ will yield results lying in the intervals $I_{1},\ldots,I_{n}$ of $\mathbb{R}$, respectively, is given by

$$
\mathsf {p} = \operatorname{tr} \{\mathsf {P} _ {\mathsf {n}} \dots \mathsf {P} _ {1 \rho} \mathsf {P} _ {1} \dots \mathsf {P} _ {\mathsf {n}} \}\tag{4.5.12}
$$

where $P_1, \ldots, P_n$ denote, respectively, the projection operators of $A_1(t_1), \ldots, A_n(t_n)$ for the intervals $I_1, \ldots, I_n$. Equation (4.5.12) contains all the information available in standard quantum mechanical measurement theory. Whether or not one endorses the language of the Copenhagen interpretation used above, eq. (4.5.12) is an essential feature of standard quantum theory, and a formulation of quantum theory which fails to provide some analog of eq. (4.5.12) would be incomplete.

In the algebraic approach, the expectation value of any self-adjoint observable, $A \in \mathcal{A}$, in any state, $\omega$, is, of course, well defined; it is given simply by $\omega(A)$. Equation (4.5.12) has precisely the form of an expectation value in the state $\rho$. However, this equation cannot be taken over to the algebraic approach as it stands because the projection operators, $P_1, \ldots, P_n$, need not correspond to elements of the algebra, $\mathcal{A}$. We can, of course, consider a representation, $\pi$, of $\mathcal{A}$, and obtain the projection operator, $P$, for the interval $I$ of the operator representative, $\pi(A)$, of any self-adjoint element $A \in \mathcal{A}$. However, $P$ need not be expressible as the norm limit of any sequence of operator representatives of elements of $\mathcal{A}$. (Note, however, that, as we shall discuss further below, $P$ always can be expressed as the strong limit of a sequence of representatives of elements of $\mathcal{A}$.) Since a $C^*$-algebra need only be closed under norm limits, there is no reason why $P$ need be the representative of any element of $\mathcal{A}$.

One possible route toward taking over measurement theory to the algebraic approach via eq.(4.5.12) would be to impose additional conditions on $\mathcal{A}$ which would ensure that it contains elements corresponding to the projection operators associated with all of its self-adjoint elements. In particular, one could require that $\mathcal{A}$ have the structure of a von Neumann algebra. (A von Neumann algebra may be defined as a C\*-subalgebra of the bounded linear operators on a Hilbert space which contains the identity and is closed in the weak topology on operators; see, e.g., Lansford (1971) for considerable further discussion.) However, for quantum field theory in curved spacetime, such an additional requirement on $\mathcal{A}$ would constitute a significant step backwards towards the Hilbert space approach, since it would raise the issue of which von Neumann (or other) algebra to choose, which would be similar in nature to the issue within the Hilbert space approach of which representation of the Weyl algebra to choose.

In fact, however, measurement theory can be formulated without difficulty in the algebraic approach assuming only C\*-algebra structure for A. For an arbitrary state ω (normalized so that ω(I) = 1), the probability, p, that a measurement of the self-adjoint observables A₁,...,Aₙ made at the sequence of times t₁<...< tₙ will yield results lying in the intervals I₁,...,Iₙ of R can be defined by the following formula:

$$
p = \lim _ {i _ {1} \dots i _ {n} \to \infty} \omega [ (Q _ {1}) _ {i _ {1}} \dots (Q _ {n}) _ {i _ {n}} (Q _ {n}) _ {i _ {n}} \dots (Q _ {1}) _ {i _ {1}} ].\tag{4.5.13}
$$

Here, for each fixed $k = 1, \dots, n$, $\{(Q_k)_{i_k}\}$ (with $i_k = 1, 2, \dots$) is any sequence of polynomials in $A_k$ such that the polynomial functions $\{(Q_k)_{i_k}(x)\}$ are uniformly bounded on the spectrum of $A_k$ and converge pointwise on the spectrum of $A_k$ to the characteristic function of the interval $I_k$. To show that eq. (4.5.13) is a sensible expression, we must show that the limit on the right side of this equation exists, is independent of the choice of $\{(Q_k)_{i_k}\}$, and that the resulting probabilities, $p$, satisfy the necessary positivity and sum rule properties. To do so, we evaluate the right side of eq. (4.5.13) in the GNS representation. We have

$$
\begin{array}{r l} & {\omega [ (Q _ {1}) _ {i _ {1}} \dots (Q _ {n}) _ {i _ {n}} (Q _ {n}) _ {i _ {n}} \dots (Q _ {1}) _ {i _ {1}} ]} \\ & {\qquad = <   \Psi | \pi [ (Q _ {1}) _ {i _ {1}} ] \dots \pi [ (Q _ {n}) _ {i _ {n}} ] \pi [ (Q _ {n}) _ {i _ {n}} \dots \pi [ (Q _ {1}) _ {i _ {1}} ] | \Psi >} \\ & {\qquad = <   \Psi | (Q _ {1}) _ {i _ {1}} [ \pi (\mathsf {A} _ {1}) ] \dots (Q _ {n}) _ {i _ {n}} [ \pi (\mathsf {A} _ {n}) ] (Q _ {n}) _ {i _ {n}} [ \pi (\mathsf {A} _ {n}) ] \dots (Q _ {1}) _ {i _ {1}} [ \pi (\mathsf {A} _ {1}) ] | \Psi >} \\ & {\qquad = t r \{(Q _ {n}) _ {i _ {n}} [ \pi (\mathsf {A} _ {n}) ] \dots (Q _ {1}) _ {i _ {1}} [ \pi (\mathsf {A} _ {1}) ] \rho (Q _ {1}) _ {i _ {1}} [ \pi (\mathsf {A} _ {1}) ] \dots (Q _ {n}) _ {i _ {n}} [ \pi (\mathsf {A} _ {n}) ] \}} \end{array}\tag{4.5.14}
$$

where $|\Psi\rangle$ is the GNS representative of $\omega$, $(Q_k)_{ik}[\pi(A_k)]$ denotes the polynomial function of $\pi(A_k)$ corresponding to $(Q_k)_{ik}$, and, in the last line, $\rho = |\Psi\rangle < \Psi|$. It follows directly from the functional calculus form of the spectral theorem (see theorem VII.2 of Reed and Simon (1980)) that each $(Q_k)_{ik}[\pi(A_k)]$ converges strongly to the projection operator $P_k$ for $\pi(A_k)$ associated with the interval $I_k$. This ensures that the limit of the right side of eq. (4.5.13) exists and equals what would be obtained from eq.(4.5.12) in the GNS representation—or, indeed any other representation of $\mathcal{A}$ in which the state $\omega$ can be realized by a density matrix $\rho$. In other words, eq. (4.5.13) is equivalent to the rule that probabilities, $p$, be computed by passing to the GNS (or any other) representation and using the standard Hilbert space rules. (The representation-independent form of eq.(4.5.13) ensures that the value of $p$ is independent of the choice of representation.) Thus, the probabilities for outcomes of any sequence of measurements of observables in $\mathcal{A}$ are well defined in the algebraic approach, assuming only C\*-algebra structure for $\mathcal{A}$.

Note that eq. (4.5.13) can be viewed as providing a rule for how to "reduce" an algebraic state $\omega$ following a measurement. If "yes" answers are obtained for the measurement of whether the observable A lies in the interval I, the new algebraic state $\omega'$ which encodes this information is given by,

$$
\omega^ {\prime} (B) = \lim _ {i \to \infty} \omega [ Q _ {i} (A) B Q _ {i} (A) ] / p\tag{4.5.15}
$$

for all $B \in \mathcal{A}$, where $Q_i(A)$ is any "polynomial approximate" of the projection for the interval I (i.e., $\{Q_i(x)\}$ is uniformly bounded on the spectrum of A and converges pointwise on the spectrum of A to the characteristic function of the interval I), and p is given by eq. (4.5.13) (which, in this case, reduces simply to the limit of $\omega[Q_i(A)]$).

As noted above, the algebraic framework presented above gives rise to a significant enlargement of the class of states admitted by the theory. It might be thought that this enlargement could yield to states with very different physical properties with respect to observables in $\mathcal{A}$ than any of the states arising from the quantum field theory constructions of section 4.2. Indeed, it might even be thought that two unitarily inequivalent quantum field theory constructions of section 4.2 (arising from different choices of $\mu$) could give rise to states with very different properties from each other with respect to observables in $\mathcal{A}$. However, it turns out that this is not the case. This conclusion is expressed by the following theorem, which follows from results in Fell (1960) together with the fact that the Weyl algebra is simple (see, e.g. Simon (1972)) and hence all of its representations are faithful.

Theorem 4.5.2: Let $(\mathcal{F}_1, \pi_1)$ and $(\mathcal{F}_2, \pi_2)$ be (possibly unitarily inequivalent) representations of the Weyl algebra $\mathcal{A}$. Let $A_1, \ldots, A_n \in \mathcal{A}$ and let $\varepsilon_1, \ldots, \varepsilon_n > 0$. Let $\omega_1$ be an algebraic state corresponding to a density matrix on $\mathcal{F}_1$. Then there exists a state $\omega_2$ corresponding to a density matrix on $\mathcal{F}_2$ such that for all $i = 1, \ldots, n$, we have

$$
\left| \omega_ {1} \left(\mathrm{A} _ {\mathrm{i}}\right) - \omega_ {2} \left(\mathrm{A} _ {\mathrm{i}}\right) \right| <   \varepsilon_ {\mathrm{i}}\tag{4.5.16}
$$

Theorem 4.5.2 directly shows that, although two representations of $\mathcal{A}$ may be unitarily inequivalent, the determination of a finite number of expectation values of observables in $\mathcal{A}$—each made with finite accuracy—cannot distinguish between different representations. Now, as discussed above, $\mathcal{A}$ need not contain elements corresponding to projection operators associated with $A_1, \ldots, A_n$, so theorem 4.5.2 does not imply that a state $\omega_2$ corresponding to a density matrix on $\mathfrak{F}_2$ can be found such that the probabilities for a given, finite sequence of measurements in state $\omega_2$ (see eq. (4.5.13)) are arbitrarily close to the corresponding probabilities for $\omega_1$. However, the notion of measurement implicit in eq. (4.5.13) is highly idealized in that it assumes that one can distinguish with infinite precision whether or not the observable A lies in the interval I. A much more realistic model of a physically achievable measurement in the usual Hilbert space formulation would correspond to replacing each projection operator, $P_k$, in eq. (4.5.12) with some continuous function, $f_k(A_k)$, of the observable $A_k$, where $f_k: \mathbb{R} \to \mathbb{R}$ agrees with the characteristic function of the interval $I_k$ except in an (arbitrarily small) neighborhood of the endpoints of $I_k$. However, if $f_k$ is continuous, then $f_k(A_k)$ can be expressed as the norm limit of polynomials in $A_k$ (see, e.g., theorem VII.1 of Reed and Simon (1980)). This implies that in the algebraic framework, $f_k(A_k)$ will be represented as an element of $\mathcal{A}$, and hence formula (4.5.12) with $P_k$ replaced by $f_k(A_k)$ can be taken over to the algebraic framework without modification. Theorem 4.5.2 then implies that if these measurements are made to any finite accuracy, it is impossible to determine the representation to which the state belongs.

Thus, if observables in $\mathcal{A}$ were the only measurable quantities in quantum field theory, theorem 4.5.2 could be interpreted as saying that—given the limitation of finitely many physically realistic measurements with finite accuracy—the different representations of $\mathcal{A}$ are "physically equivalent" (Haag and Kastler 1964), and the choice of representation of $\mathcal{A}$ is physically irrelevant. In that case, it could be argued that we might as well choose any $\mu$ (arbitrarily) and define quantum field theory in curved spacetime via the construction of section 4.2 using that $\mu$, since no realistic experiment can ever tell us that the quantum field is not in a density matrix state arising from that particular construction. However, in addition to the mathematical inelegance of proceeding in this manner, this viewpoint is not viable because there are additional observables which one wishes to define in the theory—such as the stress-energy tensor—which are not represented in $\mathcal{A}$, and two representations need not be "physically equivalent" with respect to these additional observables. Indeed, states which fail to satisfy the Hadamard condition and thus are "too pathological" to allow their expected stress-energy to be defined (see section 4.6 below) can be found arbitrarily close in the sense of theorem 4.5.2 to states which satisfy the Hadamard condition. However, if these additional observables could be incorporated into an enlarged algebra in such a way that theorem 4.5.2 continued to hold, then the choice of representation (of this enlarged algebra) would be, in essence, physically irrelevant.

In the light of theorem 4.5.2, we now may give a sensible interpretation of the situation where the S-matrix, U, relating two quantum field constructions, fails to exist. If eqs. (4.4.2) and (4.4.21) hold—and, hence, the S-matrix exists—then $U|0\rangle_1$ is given explicitly by eq. (4.4.23), and the action of U on the other vectors in $\mathfrak{F}_1$ is given by similar expressions. However, when the S-matrix fails to exist, the right side of eq. (4.4.23) does not define a normalizable state in $\mathfrak{F}_2$. Nevertheless, suitable "truncated versions" of this expression yield normalizable states in $\mathfrak{F}_2$ which approximate the state $|0\rangle_1$ (viewed as an algebraic state) to arbitrarily good accuracy in the sense of theorem 4.5.2. (To obtain such a "truncated version" of eq. (4.4.23), we first find a finite dimensional subspace, $\mathcal{S}'$, of $\mathcal{S}$ such that $A_1, \ldots, A_n$ are well approximated by sums of elements of the form (4.5.1) with $\psi \in \mathcal{S}'$. Then, on the right side of eq. (4.4.23), we replace $\varepsilon^{ab}$ by $\varepsilon'^{ab}$, where $\varepsilon'^{ab}$ denotes the projection of $\varepsilon^{ab}$ onto $K_2\mathcal{S}'\otimes K_2\mathcal{S}'$.) Thus, the formal computation of U in situations where eq. (4.4.2) and/or eq. (4.4.21) do not hold is far from a fruitless exercise: It can be used to determine states in $\mathfrak{F}_2$ which approximate a given state in $\mathfrak{F}_1$. A similar "truncation" in quantum electrodynamics of the formal expression for the S-matrix can be used to sensibly interpret the "infra-red catastrophe."

We conclude this section by introducing the notions of "pure" and "mixed" states in the algebraic framework, the notion of a sub-algebra associated with a spacetime region, and the notion of the restriction of a state to such a region. An algebraic state, $\omega$, is said to be mixed if it can be expressed in the form

$$
\omega = C _ {1} \omega_ {1} + C _ {2} \omega_ {2}\tag{4.5.17}
$$

where $c_1, c_2 > 0$ and $\omega_1$ and $\omega_2$ are states (with $\omega_1 \neq \omega_2$); otherwise $\omega$ is said to be pure. Note that the GNS construction always expresses any state (pure or mixed) as a vector state (as opposed to density matrix) in a Hilbert space carrying a representation of $\mathcal{A}$. However, the distinction between pure and mixed states does enter the GNS construction in that the representation of $\mathcal{A}$ will be irreducible if and only if the state is pure (see, e.g., Simon (1972)). A quasifree state (defined above by eq. (4.5.10) with  $\mu$  satisfying eq. (4.5.11)) will be pure if and only if  $\mu$  satisfies eq. (4.2.7) (see Kay and Wald (1991)). Thus, in the algebraic language, our original quantum field constructions of section 4.2 correspond precisely to considering states which lie in the folia of pure, quasi-free states.

Let (M,  $g_{ab}$ ) be a globally hyperbolic spacetime and let  $O \subset M$  be any open subset. The space,  $T_{O}$ , of test functions with support contained in O then is naturally a subspace of the space, T, of all test functions in M. Using the relation between test functions and solutions given by lemma 3.2.1, we thereby can associate with O a subspace,  $S_{O}$ , of S. By taking the norm closure of the span of the elements of the form (4.5.1) with  $\psi$  in  $S_{O}$ , we obtain, in turn, a C\*-subalgebra,  $A_{O} \subset A$ , associated with O. Note that if  $(\mathcal{O}, g_{ab})$ —viewed as a spacetime in its own right—is globally hyperbolic with a Cauchy surface of the form  $\mathcal{O} \cap \Sigma$ , where  $\Sigma$  is a Cauchy surface for M, then  $A_{O}$  is just the Weyl algebra of the spacetime  $(\mathcal{O}, g_{ab})$ .

The above construction yields a net of $C^*$-algebras, $\{\mathcal{A}_{\odot}\}$, indexed by the spacetime regions $\mathcal{O}$ (Dimock 1980). It is easily seen that if $\mathcal{O} \subset \mathcal{O}'$, then $\mathcal{A}_{\odot}$ can be viewed as a subalgebra of $\mathcal{A}_{\odot'}$ in a natural manner. On the other hand, if no point of $\mathcal{O}$ can be connected to a point of $\mathcal{O}'$ by a causal curve, then by the generalization of eq. (3.2.30) to curved spacetime (see section 4.2), we find that $\mathcal{A}_{\odot}$ commutes with $\mathcal{A}_{\odot'}$. This basic structure of $\mathcal{A}$ as a net, $\{\mathcal{A}_{\odot}\}$, of local $C^*$-subalgebras plays an important role in the general algebraic formulation of quantum field theory; see Haag (1992) for considerable further discussion.

Let $\omega$ be a state on the Weyl algebra, $\mathcal{A}$, of (M, g$_{ab}$), and let $\mathfrak{O} \subset M$ be open. Then the restriction of $\omega$ to $\mathcal{A}_{\mathfrak{O}}$ gives rise to a state $\omega_{\mathfrak{O}}$ on the algebra $\mathcal{A}_{\mathfrak{O}}$. We define the domain of determinacy, $\mathfrak{O}(\mathfrak{O})$, of $\mathfrak{O}$ by

$$
\mathfrak {D} (\mathfrak {O}) = \left\{x \in M \mid \psi (x) = 0 \text {for all} \psi \in \mathscr {A} \text {such that} \psi = 0 \text {in} \mathfrak {O} \right\} \tag {4.5.18}\tag{4.5.18}
$$

Then, clearly, if $\mathfrak{D}(\mathfrak{O}) \neq M$, we have $\mathfrak{S}_{\mathfrak{O}} \neq \mathfrak{A}$; indeed, even when $\mathfrak{D}(\mathfrak{O}) = M$, we may have $\mathfrak{S}_{\mathfrak{O}} \neq \mathfrak{A}$. If $\mathfrak{S}_{\mathfrak{O}} \neq \mathfrak{A}$, it does not automatically follow that $\mathfrak{A}_{\mathfrak{O}} \neq \mathfrak{A}$, since the construction of these algebras involves the taking of a norm closure. However, it is easily seen that $\mathfrak{A}_{\mathfrak{O}} \neq \mathfrak{A}$ whenever there exists an nonempty open set $\mathfrak{O}'$ such that no point of $\mathfrak{O}$ can be connected to a point of $\mathfrak{O}'$ by a causal curve.

If  $A_{0} \neq A$ , then, in general,  $\omega_{0}$  will be a mixed state even if  $\omega$ was pure. Indeed, in the case of Minkowski spacetime, suppose that $\mathfrak{O}$ is any open region for which there exists a nonempty open region, $\mathfrak{O}' \subset \mathfrak{O}$, all of whose events are spacelike related to the events $\mathfrak{O}$. Then the Reeh-Schlieder theorem (see, e.g., Streater and Wightman (1964)) implies that the restriction of the ordinary vacuum state, $10>$, to $\mathfrak{O}$ defines a mixed state. The Unruh effect—to be considered in the next chapter—provides an excellent illustration of this phenomenon.

## 4.6 The Stress-Energy Tensor

In the previous section, we saw how the algebraic approach allows one to formulate the quantum theory of a scalar field, despite the existence of unitarily inequivalent representations and the nonexistence of any clear criteria for picking out a preferred representation. The theory thereby obtained directly describes the expectation values of all observables appearing in the Weyl algebra, $\mathcal{A}$. (These expectation values are, in essence, equivalent to the specification of n-point correlation functions of the quantum field [see eq. (4.5.6)].) As we saw in the previous section, the rules of measurement theory for observables in $\mathcal{A}$ also can be formulated without difficulty. In addition, the Hamiltonian (up to a multiple of the identity) also is automatically represented in the theory in the following manner: Classical time evolution (generated by the classical Hamiltonian) gives rise to a linear mapping $\tau_{t}: \mathcal{A} \to \mathcal{A}$, which preserves the symplectic structure $\Omega$. This symplectic map on $\mathcal{A}$ gives rise, in turn, to an automorphism $\alpha_{t}: \mathcal{A} \to \mathcal{A}$ of the Weyl algebra. This automorphism corresponds to the transformation of operator observables on a Hilbert space in the Heisenberg picture, and thus may be viewed as defining the Hamiltonian in the quantum theory up to a multiple of the identity, in the same manner as previously described in section 2.3.

However, there are many additional field observables in the classical theory which one may wish to represent in the quantum theory. Primary among these is the stress-energy tensor, which, for the classical Klein-Gordon field, is given by

$$
T _ {a b} = \nabla_ {a} \phi \nabla_ {b} \phi - \frac {1}{2} g _ {a b} (\nabla_ {c} \phi \nabla^ {c} \phi + m ^ {2} \phi^ {2})\tag{4.6.1}
$$

This quantity is of interest in its own right since it describes the local energy, momentum, and stress properties of the field. However, it also is of direct relevance for describing the back-reaction of the quantum field on the spacetime geometry. Classically, matter influences gravity via its stress-energy tensor (appearing as a source term in Einstein's equation) and, as discussed further at the end of this section, one would expect that, semiclassically, back-reaction would be described by the "semiclassical Einstein equation",

$$
G _ {a b} = 8 \pi <   T _ {a b} >\tag{4.6.2}
$$

Thus, it is of considerable interest to determine the expectation value,  $<T_{ab}>$ , of the stress-energy tensor in physically relevant states.

Equation (4.6.1) expresses $T_{ab}$ as a simple, quadratic expression in the field $\phi$. If the quantum field $\hat{\phi}$ were well defined as an operator at each $x \in M$ (or, equivalently, if the Weyl algebra contained representatives of $\hat{\phi}(x)$ rather than smeared field operators) it would be entirely straightforward to define $\hat{T}_{ab}$ in the quantum theory. However, since $\hat{\phi}$ is well defined only as a distribution on spacetime, eq. (4.6.1) involves taking the product of two distributions at the same spacetime point, which is intrinsically ill-defined mathematically. Consequently, some sort of "regularization procedure" is needed to define the stress-energy tensor in the quantum theory.

One approach toward doing this would be to attempt to enlarge the algebra of observables to include representatives of (suitably "smeared") stress-energy tensors. Indeed, it probably would be necessary to proceed in this manner in order to extend the rules of measurement theory described in the previous section to the stress-energy observables. However, I am not aware of any significant progress in this direction. Alternatively, one could simply seek to define the expected stress-energy tensor for a suitable class of states, $\omega$, on the original Weyl algebra, $\mathcal{A}$, without attempting to put any algebraic structure on the stress-energy observables. Although this approach need not yield any well defined rules for determining the probabilities for the results of measurements of the stress-energy tensor, it automatically provides a rule for calculating the quantity which appears on the right side of the semiclassical back-reaction equation (4.6.2). We shall follow this route below and shall denote the expected stress-energy in (algebraic) state $\omega$ as $<T_{ab}>_{\omega}$ or, more simply, as $<T_{ab}>$. Some restrictions should be expected on the class of states for which $<T_{ab}>$ can be defined, since one would expect $<T_{ab}>$ to be singular in any state with bad "ultraviolet behavior". We shall see that the Hadamard condition (defined below) provides a restriction of exactly this sort on states.

The difficulties with defining $<T_{ab}>$ are present already in the standard quantum field theory construction in Minkowski spacetime. One could attempt to calculate $<T_{ab}>$ by substituting the formal mode sum expression (3.1.19) for $\hat{\phi}(x)$ into eq. (4.6.1). When one does so, one gets an infinite contribution arising from the sum of terms of the form $a_i a_i^\dagger$. When integrated over space, this contribution corresponds to the sum of the zero-point energies of the infinite collection of harmonic oscillators which comprise the field. This suggests a simple cure for this difficulty: normal ordering. One simply puts ("by hand") all annihilation operators to the right of creation operators in the formal expression for $<T_{ab}>$. This normal ordering prescription is designed to make $<0|T_{ab}|0> = 0$. Indeed, the prescription may be viewed as "subtraction of the vacuum stress-energy" from the formal expression for $<T_{ab}>$.

An alternative formulation of the normal ordering prescription can be given which makes more clear the sense in which it corresponds to "subtraction of the vacuum stress-energy". To keep the formulas simple, we first consider this prescription for the calculation of $<\phi^2>$ rather than $<T_{ab}>$. Like the stress energy tensor, the calculation of $<[\phi(x)]^2>$ involves taking the product of two distributions at the same spacetime point, and the formal mode-sum expression for it diverges. However, $<\phi(x)\phi(x')>$ makes perfectly good mathematical sense as a bi-distribution. Now, for physically reasonable states in the standard Fock space—in particular, states with finitely many particles, each of which is in a state corresponding to a smooth mode function—the singular behavior of this bi-distribution as $x' \to x$ is the same as for $<0|\phi(x)\phi(x')|0>$. More precisely, for such states, the difference,

$$
F (x, x ^ {\prime}) \equiv <   \phi (x) \phi (x ^ {\prime}) > - <   0! \phi (x) \phi (x ^ {\prime}) | 0 >\tag{4.6.3}
$$

is a smooth function of x and x'. Hence, after performing this "vacuum subtraction", the coincidence limit may be taken. We then define

$$
<   \phi^ {2} (x) > = \lim _ {x ^ {\prime} \to x} F (x, x ^ {\prime})\tag{4.6.4}
$$

A similar "point-splitting" prescription can be given for defining $<T_{ab}>$, wherein one takes appropriate derivatives of $F(x,x')$ with respect to $x$ and $x'$ prior to taking the coincidence limit. More precisely, we define

$$
<   T _ {a b} (x) > = \lim _ {x ^ {\prime} \to x} \left\{\nabla_ {a} \nabla_ {b ^ {\prime}} ^ {\prime} F (x, x ^ {\prime}) - \frac {1}{2} g _ {a b} [ (\nabla_ {c} \nabla^ {\prime c ^ {\prime}} + m ^ {2}) F (x, x ^ {\prime}) ] \right\}\tag{4.6.5}
$$

Here the unprimed indices refer to tensors over the tangent space at x, while the primed indices refer to tensors over the tangent space at  $x'$ . These two tangent spaces can be identified via parallel transport along the unique geodesic connecting  $x'$  and x, and this identification is understood in eq. (4.6.5) prior to taking the coincidence limit, so that the term inside the braces can be viewed as a tensor in the tangent space at x. (A similar identification of the tangent spaces also will be understood in curved spacetime when  $x'$  is sufficiently close to x that it lies within a normal neighborhood of x.) It can be readily verified that the "point-splitting" prescription in Minkowski spacetime defined by eq. (4.6.5) is equivalent to normal ordering.

Although normal ordering gives an entirely satisfactory prescription for defining $<T_{ab}>$ on a suitable class of states lying in the standard Fock representation, there is no satisfactory straightforward generalization of it to curved spacetime. Namely, as already emphasized several times in this chapter, in a general curved spacetime there is no "preferred vacuum state". Furthermore, even in cases (such as stationary spacetimes) where a natural vacuum state can be picked out, one would not expect $<T_{ab}>$ to vanish for this state, i.e., "vacuum polarization" effects would be expected to make $<T_{ab}>\neq 0$. Thus, a normal ordering prescription involving "subtracting off the vacuum energy" for some globally defined vacuum state cannot be expected to be valid in a general, globally hyperbolic curved spacetime. However, note that the above "point-splitting" prescription sensibly defines the differences in the expected stress energy between two states, i.e., $<T_{ab}>_1 - <T_{ab}>_2$ is well defined for any two algebraic states $\omega_1, \omega_2$ which possess a two-point function (see eq. (4.5.6)) and are such that $<\phi(x)\phi(x')>_1 - <\phi(x)\phi(x')>_2$ is a smooth function.

How is $<T_{ab}>$ to be defined? In the absence of an obvious prescription it is useful to take an axiomatic approach and seek to determine $<T_{ab}>$ by the properties one would expect it to satisfy. The following is a list of such properties:

1) The natural, well defined expression for the difference in expected stress energy between two states should be valid, i.e., whenever $<\phi(x)\phi(x')>_1 - <\phi(x)\phi(x')>_2$ is a smooth function, $<T_{ab}>_1 - <T_{ab}>_2$ should be given by the above "point splitting" prescription.

2) The expected stress-energy should be local with respect to the state of the field in the following sense: Let $(M, g_{ab})$ and $(M', g'_{ab})$ be globally hyperbolic spacetimes and suppose a globally hyperbolic, open neighborhood, $\mathfrak{O}$, of $p \in M$—with Cauchy surface of the form $\mathfrak{O} n \Sigma$, where $\Sigma$ is a Cauchy surface for $M$—is isometric to a globally hyperbolic open neighborhood $\mathfrak{O}' \subset M'$ with Cauchy surface of the form $\mathfrak{O}' n \Sigma'$, where $\Sigma'$ is a Cauchy surface for $M'$. Let $i: \mathfrak{O} \to \mathfrak{O}'$ denote this isometry and let $p' = i(p)$. Using this isometry, $i$, we may identify the Weyl subalgebra $\mathcal{A}_{\mathfrak{O}} \subset \mathcal{A}$ for $M$ with the Weyl subalgebra $\mathcal{A}'_{\mathfrak{O}} \subset \mathcal{A}'$ for $M'$. Now, suppose the states $\omega$ on $\mathcal{A}$ and $\omega'$ on $\mathcal{A}'$ are such that under this identification their restrictions to $\mathcal{A}_{\mathfrak{O}}$ and $\mathcal{A}'_{\mathfrak{O}}$, respectively, are equal. Then we require that under the identification of $\mathfrak{O}$ and $\mathfrak{O}'$ given by $i$, $<T_{ab}>_{\omega}$ at $p$ should equal $<T_{ab}>_{\omega'}$ at $p'$.

3) For all states, we have  $\nabla^{a}<T_{ab}>=0$ .

4) In Minkowski spacetime, we have  $<0|T_{ab}|0> = 0$ .

These four properties correspond to the first four axioms of Wald (1977). (The fifth axiom of that reference cannot be satisfied, as was shown in Wald (1978a).) The only notable change is that the "causality axiom" of Wald (1977) has been reformulated as the above "locality property". This reformulation is much more in keeping with the spirit of the algebraic approach adopted here.

The first two of the above properties are the key ones, since they uniquely determine the expected stress-energy tensor up to the addition of local curvature terms. To see this, let $<T_{ab}>$ and $<\tilde{T}_{ab}>$ denote two prescriptions for the expected stress-energy tensor which satisfy properties (1) and (2). Then, for any two states $\omega_1, \omega_2$ in a given fixed curved spacetime, by property (1), we have

$$
<   T _ {a b} > _ {1} - <   T _ {a b} > _ {2} = <   \tilde {T} _ {a b} > _ {1} - <   \tilde {T} _ {a b} > _ {2}\tag{4.6.6}
$$

However, eq.(4.6.6) implies that in any fixed spacetime, $(M, g_{ab})$, the quantity

$$
t _ {a b} \equiv <   T _ {a b} > _ {\omega} - <   \tilde {T} _ {a b} > _ {\omega}\tag{4.6.7}
$$

actually is independent of the state of the field $\omega$. Property (1) does not restrict the manner in which $t_{ab}$ may depend upon the spacetime (M, $g_{ab}$). However, since $t_{ab}$ is independent of state, property (2) immediately implies that $t_{ab}$ at $p \in M$ depends only on the spacetime geometry in an arbitrarily small open neighborhood of $p$. Thus, $t_{ab}$ is a "local curvature term", and, hence, eq. (4.6.7) shows that any two prescriptions satisfying properties (1) and (2) can differ at most by a local curvature term. Property (3) then further implies that $\nabla^{a} t_{ab} = 0$, and property (4) implies that $t_{ab} = 0$ in Minkowski spacetime. Thus, we obtain the following uniqueness theorem:

Theorem 4.6.1: Let $<T_{ab}>$ and $<\tilde{T}_{ab}>$ denote two prescriptions for the expected stress-energy tensor which satisfy properties (1)-(4) above. Then $t_{ab} \equiv <T_{ab}>_{\omega} - <\tilde{T}_{ab}>_{\omega}$ is a conserved local curvature term, i.e., $t_{ab}$ is independent of the state $\omega$, satisfies $\nabla^{a}t_{ab} = 0$, and its value at any event p depends only upon the spacetime geometry in an arbitrarily small neighborhood of p—with $t_{ab}(p) = 0$ if the geometry in a neighborhood of p is flat.

If we assume, in addition, that $t_{ab}$ has dimension (length)$^{-4}$, that the mass, $m$, of the Klein-Gordon field is the only dimensionful parameter upon which $t_{ab}$ can depend, and that the limit $m \to 0$ is continuous, then $t_{ab}$ must be constructed out of terms which either are linear or quadratic in the curvature. Conservation of $t_{ab}$ then implies that the only candidate terms are $m^2 G_{ab}$ and the two independent, conserved, local curvature terms which can be obtained by functionally differentiating the quadratic curvature Lagrangians, $R^2$ and $R_{ab}R^{ab}$, with respect to the metric. The ambiguity in $<T_{ab}>$ resulting from the term $m^2 G_{ab}$ can be "absorbed" in the semiclassical back-reaction equation (4.6.2) by a redefinition of Newton's constant $G$. However, the ambiguity resulting from the quadratic curvature terms nontrivially affects this equation (see below). Note that this ambiguity is the same as that arising at one-loop order from the nonrenormalizability of quantum gravity. As discussed further at the end of this section, this ambiguity presumably will not be resolved until a complete quantum theory of gravity is available.

Theorem 4.6.1 establishes uniqueness of $<T_{ab}>$ (up to addition of a conserved local curvature term) but says nothing concerning existence of an acceptable prescription. A "point-splitting" prescription wherein, in each spacetime, one subtracts from $<\phi(x)\phi(x')>$ its expectation value in some fixed state will automatically satisfy property (1), but will not satisfy property (2). However, a "point-splitting" prescription wherein, in each spacetime, one subtracts from $<\phi(x)\phi(x')>$ a locally constructed bi-distribution, $H(x,x')$, with suitable singularity structure in the coincidence limit will automatically satisfy both properties (1) and (2). In addition, if $H(x,x')$ satisfies the wave equation in both x and x' and if it equals $<0|\phi(x)\phi(x')|0>$ in Minkowski spacetime, then properties (3) and (4) also will be satisfied. Thus, existence of a suitable prescription for defining $<T_{ab}>$ will be established if a suitable bi-distribution $H(x,x')$ can be constructed. As we shall see, there is a difficulty in obtaining a locally constructed $H(x,x')$ which satisfies the wave equation in both x and x', but existence of a suitable prescription for defining $<T_{ab}>$ can be established nevertheless.

A prescription for constructing local bi-distributional solutions to elliptic and hyperbolic equations was given by Hadamard (1923) for the purpose of proving existence and uniqueness results for such equations. Hadamard's algorithm was motivated by the attempt to construct bi-distributions analogous to the standard Green's function for Laplace's equation in a n-dimensional, flat Euclidean space, which takes the form $1/\sigma^{s}(x,x')$, where $\sigma$ denotes the squared geodesic distance between $x$ and $x'$ and $s = (n-2)/2$. Thus, the basic idea is to seek bi-solutions with "leading order singularity" of this form in the coincidence limit, $x \to x'$. Note that in a curved (Riemannian or Lorentzian) space, $\sigma(x,x')$ is not, in general, well defined, since it can happen that a given pair of points $(x,x')$ may be connected by many geodesics or no geodesics at all. However, the manifold always may be covered by convex normal neighborhoods (see, e.g., Hawking and Ellis (1973)), and within each of these neighborhoods $\sigma(x,x')$ is well defined. Since, ultimately, our algorithm for defining $<T_{ab}>$ will involve taking the coincidence limit, $x \to x'$, the lack of a global definition of $\sigma$ does not cause any problem.

In the case of interest to us—namely the Klein-Gordon equation in a four-dimensional, globally hyperbolic, Lorentz signature space-time (M,  $g_{ab}$ )—we must specify "1/σ" more carefully in order to define it as a distribution, since $\sigma$ is singular whenever $x$ and $x'$ are connected by a null geodesic, not merely when they are coincident. The choice we make of $1/[\sigma + 2i\varepsilon(t - t') + \varepsilon^2]$ is motivated by the form of the vacuum two-point function, $<0|\phi(x)\phi(x')|0>$, of the Klein-Gordon field in Minkowski spacetime. (Here $t$ is any global time function, and it is understood that the limit as $\varepsilon \downarrow 0$ should be taken after applying this quantity to test functions.) Thus, we choose the precise form of the Hadamard anzatz in our case to be

$$
H (x, x ^ {\prime}) = \frac {U (x , x ^ {\prime})}{(2 \pi) ^ {2} [ \sigma + 2 i \varepsilon (t - t ^ {\prime}) + \varepsilon^ {2} ]} + V (x, x ^ {\prime}) \ln [ \sigma + 2 i \varepsilon (t - t ^ {\prime}) + \varepsilon^ {2} ] + W (x, x ^ {\prime})\tag{4.6.8}
$$

with

$$
\mathsf {V} (\mathsf {x}, \mathsf {x} ^ {\prime}) = \sum_ {\mathrm{j} = 0} ^ {\infty} \mathsf {v} _ {\mathrm{j}} (\mathsf {x}, \mathsf {x} ^ {\prime}) \sigma^ {\mathrm{j}}\tag{4.6.9}
$$

$$
W (x, x ^ {\prime}) = \sum_ {j = 0} ^ {\infty} w _ {j} (x, x ^ {\prime}) \sigma^ {j}\tag{4.6.10}
$$

where $U, v_i, w_k$ are smooth functions of $(x,x')$, with $U(x,x) = 1$. As we shall see below, the possibility that the series in eqs. (4.6.9) and (4.6.10) need not, in general, converge is not of concern here, since only the first few terms in these series will be relevant to our algorithm for defining $<T_{ab}>$.

To proceed, one formally substitutes H into the Klein-Gordon equation in x (at fixed  $x'$ ) and equates the coefficients of the explicitly appearing powers of  $\sigma$  and  $\ln\sigma$  to zero. One thereby obtains a sequence of ordinary differential equations for U,  $v_{i}$ , and  $w_{k}$  along the geodesic connecting x and  $x'$ . The equations for U and  $v_{i}$  can be solved recursively and have a unique regular solution which can be expressed in terms of integrals along the geodesic connecting x and  $x'$ . (The square of the solution for U is known as the "van Vleck-Morette determinant".) Further details concerning this construction can be found in Garabedian (1964). It can be shown (Garabedian 1964) that U and V are automatically symmetric in x and  $x'$ . The function  $w_{0}$  is undetermined by the system of equations, although all  $w_{k}$  for k>0 are uniquely determined in a local manner once  $w_{0}$  has been specified. However, as explicitly seen in Wald (1978a), the  $w_{k}$ need not be symmetric in x and  $x'$  even if  $w_{0}$  is chosen to be symmetric. This is relevant because if W fails to be symmetric, H need not satisfy the Klein-Gordon equation in  $x'$  at fixed x. In the massive case, the "DeWitt-Schwinger" algorithm (see, e.g., DeWitt (1975) or Birrell and Davies (1982)) for constructing a short-distance asymptotic expansion for a Green's function—which is based upon an asymptotic expansion for the "heat kernel" of an elliptic operator—in effect provides a local choice of  $w_{0}$  which produces  $w_{k}$  which are symmetric in x and  $x'$  for all k. However, this DeWitt-Schwinger algorithm has a singular limit as  $m\to0$  (on account of "infra-red divergences" occurring in the integration of the heat kernel needed to obtain the Green's function), and, hence, without further modification, it does not provide a suitable bi-distribution  $H(x,x')$  for defining  $<T_{ab}>$ .

Nevertheless, we may construct a local bi-distribution $H(x,x')$ via the Hadamard algorithm by simply setting $w_0 = 0$. A suitable "point-splitting" prescription for defining $<T_{ab}>$ in state $\omega$ then may be obtained as follows. Start with the two-point distribution $<\phi(x)\phi(x')>$ in state $\omega$. Define

$$
F (\mathsf {x}, \mathsf {x} ^ {\prime}) = <   \phi (\mathsf {x}) \phi (\mathsf {x} ^ {\prime}) > - H (\mathsf {x}, \mathsf {x} ^ {\prime})\tag{4.6.11}
$$

where $H(x,x')$ is the Hadamard bi-distribution constructed by the above algorithm with $w_0 = 0$. If we attempted to simply define $<T_{ab}>$ via eq. (4.6.5), we would find that, in a general spacetime, $<T_{ab}>$ would fail to be conserved on account of the failure of $F(x,x')$ to satisfy the Klein-Gordon equation in $x'$ at fixed $x$. Furthermore, if $<0|\phi(x)\phi(x')|0>$ in Minkowski spacetime does not correspond to a Hadamard distribution with $w_0 = 0$ (as occurs for massive fields), then this proposed prescription would yield $<T_{ab} > \neq 0$ for the Minkowski vacuum state, although it follows from Poincaré invariance that $<T_{ab}>$ for the Minkowski vacuum always would be of the form $\lambda\eta_{ab}$ where $\lambda$ is a constant. However, the failure of the $<T_{ab}>$ defined via eqs. (4.6.11) and (4.6.5) to be conserved can be explicitly computed and seen to be of the form $\nabla^a <T_{ab} > = \nabla_b Q$, where $Q$ is a local curvature term. Hence, we may modify our prescription by simply subtracting ("by hand") the local "correction term" $Qg_{ab}$ from the formula (4.6.5) for $<T_{ab}>$, thereby producing a prescription which yields a conserved $<T_{ab}>$. Furthermore, the arbitrary constant in $Q$ (undetermined from $\nabla_b Q$) can be chosen so as to make $<T_{ab} > = 0$ for the Minkowski vacuum state in Minkowski spacetime. (An explicit calculation of Q for the case of a conformally invariant scalar field can be found in Wald (1978a); note that the presence of this "correction term" in the prescription for $<T_{ab}>$ gives rise to the existence of a "trace anomaly" for the conformally invariant field, i.e., we have $<T_{a}^{a}> = -4Q \neq 0$ even though, classically, $T_{a}^{a}$ vanishes identically for any conformally invariant field.) Thus, by modifying the naive point-splitting prescription by inclusion of the above "correction term", we obtain a prescription for defining $<T_{ab}>$ which satisfies properties (3) and (4). This prescription also manifestly satisfies property (1), and, as already indicated above, the local nature of this prescription guarantees that property (2) holds. Thus, we have established the existence of a prescription satisfying all of the desired properties. Note that since only two derivatives of F are taken prior to the coincidence limit, only the j = 0, 1 terms in the series for V and W survive, so in the prescription, one can truncate these series after the first two terms, thereby avoiding the necessity of confronting any issues of convergence of the series.

However, clearly this prescription does not define $<T_{ab}>$ for all states $\omega$, but just those states for which F, eq. (4.6.11), is a smooth (or sufficiently differentiable) function. This restriction appears to be entirely reasonable from a physical point of view. Namely, as already noted above, in Minkowski spacetime the singular part of H(x,x') is the same as that of $<0|\phi(x)\phi(x')|0>$. Thus, in curved space-time, one may view the short-distance-singularity-structure of H(x,x') as being "as close as possible" to that of the two-point distribution of the Minkowski vacuum. Now, the short-distance-singularity-structure of $<\phi(x)\phi(x')>$ measures the "ultraviolet behavior" of the state of the field; roughly speaking, it is governed by the state of the "high-frequency" oscillators in the infinite collection of harmonic oscillators which comprise the field. Thus, if the short-distance-singularity-structure of $<\phi(x)\phi(x')>$ is "close" to that of the Minkowski vacuum, this corresponds to having the high-frequency oscillators of the quantum field being "close" to lying in their ground state. It is only in this circumstance that one would expect to have a well defined, finite, expected stress-energy tensor of the quantum field.

On these grounds, it seems reasonable to impose as an additional requirement for the physical acceptability of a state, $\omega$, that its two-point function, $<\phi(x)\phi(x')>$, exist and have short-distancesingularity-structure of the Hadamard form (4.6.8). (It also is would be reasonable to require $<\phi(x)\phi(x')>$ to have no "additional singularities" at "large spacelike separation" of $x$ and $x'$, as defined precisely in Kay and Wald (1991). However, it turns out that the positivity condition (4.5.4) actually implies the absence of "additional singularities" for a state with Hadamard short-distance-singularity-structure (Radzikowski 1992).) A state satisfying this condition is called a Hadamard state. Our results above may be summarized by saying that $<T_{ab}>$ is well defined—up to the above conserved local curvature term ambiguity—and nonsingular for all Hadamard states. Conversely, $<T_{ab}>$ should be singular in any non-Hadamard state. Note that if a representation of the Weyl algebra on a Hilbert space, $\mathfrak{F}$, contains a dense subspace of Hadamard states, then $T_{ab}$ is well defined as a symmetric, quadratic form on $\mathfrak{F}$. However, even in this case, the above considerations do not guarantee that this quadratic form arises from a self-adjoint operator on $\mathfrak{F}$.

Thus, we propose that a necessary condition for a state, $\omega$. to be physically acceptable is that it be a Hadamard state. It is essential for the viability of this proposal that every globally hyperbolic spacetime admit a wide class of Hadamard states. That this is indeed the case is a consequence of the following two results:

First, for a massive Klein-Gordon field in any static, globally hyperbolic spacetime satisfying condition (4.3.2) (so that the construction of section 4.3 is applicable) the static vacuum state is a Hadamard state (Fulling et al. 1981). It then follows immediately that in the Fock space associated with this static vacuum state, a dense set of vector states (namely, all states having only finitely many particles with associated "mode functions" which are smooth) satisfy the Hadamard condition. Thus, there exist a wide class of Hadamard states in static spacetimes. Second, it can be shown that the Hadamard condition is preserved under dynamical evolution. More precisely, if a state, $\omega$, satisfies the Hadamard condition in a causal normal neighborhood (defined in Kay and Wald (1991)) of any Cauchy surface $\Sigma$, then it satisfies the Hadamard condition throughout the spacetime (Fulling, et al. 1978; Kay and Wald 1991).

To prove existence of a wide class of Hadamard states in an arbitrary globally hyperbolic spacetime (M,  $g_{ab}$ ), we note first that we may deform (M,  $g_{ab}$ ) in the manner described at the end of section 4.3 to make it static in the past, and such that eq. (4.3.2) holds. (If necessary, we also "deform" m to make it nonzero in the past.) On this deformed spacetime, we may use the static construction to define a wide class of states which satisfy the Hadamard condition in the past of (and, hence, throughout) the deformed spacetime. Then, by identifying states in the deformed spacetime with states in the original spacetime via their behavior in the future, we obtain, in turn, a wide class of Hadamard states on  $(M, g_{ab})$ . Thus, every globally hyperbolic spacetime admits a wide class of Hadamard states.

Interestingly, the myriad of unitarily inequivalent representations of the quantum field algebra obtained by the constructions of section 4.2 is greatly reduced if one restricts consideration to constructions associated with vacuum states which satisfy the Hadamard condition. In particular, for a "closed universe" (i.e., in a spacetime with a compact Cauchy surface) all Hadamard vacuum states define unitarily equivalent representations. To prove this, we appeal to the result of Fulling, et al (1981) that for a closed universe which is static in the past and in the future, the S-matrix exists, i.e., the "in" and "out" quantum field theory constructions are unitarily equivalent. The same argument establishes that for a closed universe which is static in the past, the quantum field theory construction resulting from any Hadamard vacuum state is unitarily equivalent to that arising from the "in" vacuum state. Now, suppose we are given an arbitrary (globally hyperbolic) closed universe, (M, $g_{ab}$), and two Hadamard vacuum states, $\omega_1$ and $\omega_2$. As in the previous paragraph, we may deform (M, $g_{ab}$) to make a globally hyperbolic spacetime ($M'$, $g'_{ab}$) which is static in the past. Again, we may define corresponding Hadamard vacuum states $\omega_1'$ and $\omega_2'$ in the deformed spacetime. However, by the above result, the quantum field theory constructions associated with $\omega_1'$ and $\omega_2'$ are each unitarily equivalent to that associated with the "in" vacuum state, and, hence, are unitarily equivalent to each other. This, in turn, implies that the quantum field theory constructions associated with $\omega_1$ and $\omega_2$ on the original spacetime are unitarily equivalent, as we desired to show.

Thus, in the case of a closed universe, it does not appear to be essential to adopt the algebraic approach: Although there does not appear to exist any preferred "vacuum state" or preferred notion of "particle" there does exist a natural unitary equivalence class of quantum field theory constructions, namely, the ones associated with all Hadamard vacuum states. It seems plausible that all physically relevant states can be realized as density matrices on the Fock space of any Hadamard vacuum state. There does not appear to be any necessity ever to consider states lying outside of this single Hilbert space.

The fact that the quantum field theory constructions associated with Hadamard vacuum states in a closed universe are all unitarily equivalent can be understood in more intuitive terms in the following manner. The Stone-von Neumann theorem shows that the phenomenon of unitary inequivalence of representations is associated with the presence of infinitely many degrees of freedom. Now, all but finitely many degrees of freedom of a quantum field can be viewed as corresponding to "far-infrared" and "far-ultraviolet" modes. The Hadamard condition may be viewed as putting a tight restriction on the quantum state of the "far-ultraviolet" modes. On the other hand, for a closed universe, there do not exist any "far-infrared" modes. Hence, it should not be surprising that for Hadamard vacuum states in a closed universe, the situation with regard to quantum field theory constructions should be much like the case of finitely many degrees of freedom.

In the case of a spacetime with a noncompact Cauchy surface, the above considerations strongly suggest that all quantum field constructions arising from Hadamard vacuum states should be "locally indistinguishable", since the unitary inequivalence of different constructions should manifest itself only with respect to the "far-infrared" modes. This is indeed true in the following sense: Let $\omega_{1}$ and $\omega_{2}$ be Hadamard vacuum states, and let $\mathfrak{O}$ be an open region with compact closure. Then Verch (1994) has shown that the restriction to $\mathcal{A}_{\mathfrak{O}}$ of any density matrix state in the quantum field theory construction associated with $\omega_{1}$ coincides with the restriction to $\mathcal{A}_{\mathfrak{O}}$ of some density matrix state in the quantum field theory construction associated with $\omega_{2}$. Consequently, the states in unitarily inequivalent quantum field theory constructions arising from different Hadamard vacuum states can be distinguished only by making measurements of observables over unbounded regions of spacetime. Note that—in contrast to the discussion following theorem 4.5.2—here we cannot distinguish between the states arising in the different constructions even if we make perfect measurements to perfect accuracy, provided only that we consider only observables associated with a bounded (i.e., compact closure) spacetime region. Note also that this holds not only for observables lying in the algebra $\mathcal{A}$ but also for all other observables (like the stress energy tensor) which depend locally on the state in the manner of property (2) in the above list of axioms for $<T_{ab}>$.

We turn, now, to a discussion of the "back-reaction" of the quantum field upon the spacetime geometry. Until this point, we have treated the spacetime geometry as given, and we have developed and analyzed the theory of a quantum field propagating in a fixed background spacetime. However, it is clear on physical grounds that the quantum field must have a "back-reaction" effect upon the spacetime geometry. One would expect the quantum field to be coupled to gravity via its stress-energy tensor, $T_{ab}$. In appropriate circumstances—in particular, if the fluctuations in $T_{ab}$ are sufficiently small compared with $T_{ab}$ and curvatures are small compared with the Planck scale—it seems plausible that one could continue to treat the spacetime geometry classically, and that the "back-reaction" effects would be governed by the semiclassical Einstein equation,

$$
G _ {a b} = 8 \pi <   T _ {a b} >\tag{4.6.12}
$$

In other words, semiclassically, the spacetimes, (M,  $g_{ab}$ ), and quantum field states,  $\omega$ , on (M,  $g_{ab}$ ) which are dynamically possible should be the ones satisfying eq. (4.6.12). Indeed, eq. (4.6.12) can be formally derived from a full quantum theory of gravity in the "1/N" approximation, wherein one assumes the presence of N scalar fields (each coupled to gravity with coupling proportional to 1/N) and then takes the limit as  $N\to\infty$ . Equation (4.6.12) (with an additional "graviton contribution" to  $<T_{ab}>$ ) also can be formally derived as the lowest order ("one-loop") perturbative correction to the expectation value of the metric in an expansion about a background classical solution. It seems highly plausible that eq. (4.6.12) will yield an adequate approximation in circumstances where the back-reaction effects are locally small—even if they lead to large, long-term, cumulative effects as occurs in black hole evaporation (see section 7.3). However, a determination and justification of the precise range of validity of eq. (4.6.12) (or even the analogous semiclassical Maxwell equation  $\nabla^{a}F_{ab} = -4\pi<j_{b}>$  in quantum electrodynamics) has not yet been given.

Unfortunately, there are three serious difficulties which confront any attempt to calculate semiclassical back-reaction effects. First, as noted above, there is a two-parameter ambiguity in the definition of  $<T_{ab}>$  corresponding to the addition of the two conserved local curvature terms which are quadratic in the curvature. At least one of these parameters is fundamentally undeterminable from quantum field theory in curved spacetime—i.e., it can be determined only from a more complete quantum theory of gravity or from experiment—as can be seen from the following argument (Wald 1978a): The "point-splitting" prescription given above is not scale-invariant: If one replaces $g_{ab}$ by $\lambda^2 g_{ab}$, the stress-energy tensor does not scale homogeneously; rather, an additional term of the form $\ln \lambda$ times a conserved local curvature term quadratic in curvature also appears. (This arises on account of the presence of the non-scale-invariant "Inσ" term in H, eq. (4.6.8). The precise linear combination of the two independent conserved, quadratic, local curvature terms which appear in this scaling law depends upon the quantum field under consideration.) Conversely, if one were presented with the correct formula for $<T_{ab}>$, one could compare it to what one obtains from the above "point-splitting" prescription to determine a fundamental length scale in the theory. However, for the case of a massless field, no fundamental length scale is present in the formulation of quantum field theory in curved spacetime. Therefore, any argument restricted to the context of quantum field theory in curved spacetime cannot possibly uniquely determine $<T_{ab}>$. Of course, one could simply postulate that fundamental length scale has a particular value—say, the Planck length, $\ell_p$. However, any dispute concerning, say, whether the correct value is $\ell_p$ or $l2\pi^2 \ell_p$ would be resolvable only by appeal to a more complete theory or to experiment.

The second difficulty arising in the calculation of semiclassical back-reaction effects is that eq. (4.6.12) is of a "higher derivative" character than the classical Einstein equation. Namely, the classical Einstein equation is of second order in derivatives of the metric, but $<T_{ab}>$ contains terms of fourth order in derivatives of the metric. (In addition, except in some simple, special cases, $<T_{ab}>$ is a highly nonlocal functional of the metric.) This aspect of the semiclassical Einstein equation is analogous to the nature of the equations of motion of a point charge in classical electrodynamics when the radiation reaction term is included. As in the latter case, the semiclassical Einstein equation will admit new (presumably spurious) solutions, many of which have a "runaway" character, wherein—starting from seemingly reasonable initial conditions—the curvature blows up on scales of the Planck time. Thus, some additional criterion which distinguishes between the physically relevant and spurious solutions is required. A proposal in this regard has been given recently by Simon (1990).

The third difficulty is a practical one rather than one of principle: It is very difficult to compute $<T_{ab}>$. Even for spacetimes with a great deal of symmetry (such as Schwarzschild spacetime) and even for particularly simple states of the quantum field which share this symmetry (such as the "Hartle-Hawking vacuum state" in Schwarzschild spacetime—see section 5.3 below) it is a formidable task to obtain $<T_{ab}>$ even by numerical approximation. It would be far more difficult to calculate $<T_{ab}>$ in the much more interesting case of a dynamically evolving spacetime.

On account of these difficulties, it does not appear likely that much progress will be made in the foreseeable future toward computing detailed back-reaction effects in spacetimes of physical interest, such as spacetimes describing an evaporating black hole (see section 7.3). Interestingly, however, the above difficulties related to the properties of $<T_{ab}>$ are greatly alleviated in two spacetime dimensions, although some problems related to difficulty (2) remain. As will be discussed briefly at the end of section 7.3, it is possible that meaningful semiclassical back-reaction calculations can be performed in some two-dimensional "toy models" of gravitational theory involving a classical metric and dilaton field together with quantum scalar fields.

## 4.7 Other Linear Fields

In this section we briefly describe the generalization to other linear fields of our formulation of the quantum field theory of a real Klein-Gordon scalar field.

It should be clear from our discussion that the only essential structure of the classical theory used in the formulation of the quantum theory of a Klein-Gordon field was the real, symplectic vector space structure, (8, Ω), of the classical solutions. Consequently, our formulation generalizes without essential change to any real, linear, bosonic field whose classical field equations (a) have a well posed initial value formulation and (b) are derivable from a Lagrangian. (The latter condition ensures the presence of a symplectic structure; see Lee and Wald (1990).) However, it should be borne in mind that the requirement that the classical field equations have a well posed initial value formulation in curved space-time is a highly nontrivial restriction: The straightforward generalization to curved spacetime of the standard spin-s field equations in flat spacetime do not admit a well posed initial value formulation for $s > 1$ (see, e.g., Wald (1984a)).

As a concrete illustration of how quantum field theory in curved spacetime can be formulated for other real, linear bosonic fields, consider a Maxwell field in a curved, globally hyperbolic spacetime (see also Dimock, 1992). A classical Maxwell field is a connection on a U(1) bundle over spacetime, M; equivalently, a classical Maxwell field is an equivalence class of vector potentials, $A_a$, on spacetime, where $A_a$ and $A'_a$ are equivalent if they differ by a gauge transformation, i.e., $A_a - A'_a = \nabla_a\chi$ for some function $\chi$ on M. It should be noted that by working only with "gauge equivalence classes" of vector potentials, we, in effect, eliminate the constraints which occur in the usual manner in which the Hamiltonian formulation of Maxwell theory is presented.

Maxwell's equations are simply $\nabla^{a}F_{ab}=0$, where $F_{ab}\equiv\nabla_{a}A_{b}-\nabla_{b}A_{a}$. These equations have a well posed initial value formulation (in the sense described in problem 2 of chapter 10 of Wald (1984a)). We define $\delta$ to be the vector space of solutions to Maxwell's equations such that $F_{ab}$ has compact support on a Cauchy surface $\Sigma$. (This latter condition is both gauge-independent and independent of the choice of $\Sigma$.) The symplectic structure on $\delta$ naturally arising from the Lagrangian formulation of Maxwell theory is

$$
\Omega (\mathsf {A} _ {1 \mathrm{a}}, \mathsf {A} _ {2 \mathrm{a}}) = \int_ {\Sigma} \left[ \mathsf {F} _ {1} ^ {\mathrm{ab}} \mathsf {A} _ {2 \mathrm{a}} - \mathsf {F} _ {2} ^ {\mathrm{ab}} \mathsf {A} _ {1 \mathrm{a}} \right] n _ {\mathrm{b}} \sqrt {h} d ^ {3} x\tag{4.7.1}
$$

(see, e.g., Lee and Wald (1990)). It may then be verified that—by virtue of Maxwell's equations—Ω is both gauge independent and independent of the choice of Cauchy surface Σ. Thus, Ω is well defined (and nondegenerate) on δ. The remainder of our construction of the quantum theory of a scalar field may now be taken over directly, except for the following small modification: In lemma 3.2.1 and its generalization to curved spacetime, the scalar "test function" f is replaced by a "test vector field" fa which, in addition, must satisfy $\nabla_{\mathrm{a}}\mathrm{f}^{\mathrm{a}} = 0$, since solutions to Maxwell's equations with "source" fa will exist only when $\nabla_{\mathrm{a}}\mathrm{f}^{\mathrm{a}} = 0$. This has the consequence that the field operator, $\hat{\mathsf{A}}_{\mathrm{a}}$, analogous to eq. (4.2.9) can be "smeared" only with divergence-free test vector fields.

We now consider the generalization of our construction of quantum field theory in curved spacetime to complex, linear bosonic fields. In many cases (such as that of a complex Klein-Gordon scalar field), the field equations in curved spacetime will be invariant under a complex conjugation. In that case, the real and imaginary parts of the field can be treated as decoupled real fields and the quantum field theory then can be formulated by straightforward application of the prescription for real fields. However, in more general cases—such as a charged Klein-Gordon scalar field with an external electromagnetic field also present—the equations are complex, and the real and imaginary parts of the field are coupled. The quantum field construction analogous to that of section 4.2 can be formulated in the general case as follows: First, the classical symplectic structure (which arises from a Lagrangian formulation of the theory) now is most naturally viewed as a complex bilinear map $\Omega:\bar{\delta}\times\hat{\delta}\to\mathbb{C}$. Let $\mu:\bar{\delta}\times\hat{\delta}\to\mathbb{C}$ denote a (complex) inner product on $\hat{\delta}$ satisfying the analog of eq. (4.2.7), i.e.,

$$
\mu (\overline {{\psi}} _ {1}, \psi_ {1}) = \frac {1}{4} \begin{array}{l l} \text {I.u.b.} & [ \Omega (\overline {{\psi}} _ {1}, \psi_ {2}) ] ^ {2} \\ \psi_ {2} \neq 0 & \mu (\overline {{\psi}} _ {2}, \psi_ {2}) \end{array}\tag{4.7.2}
$$

We complete $\mathcal{S}$ in the inner product $\mu$ to obtain a complex Hilbert space, $\mathcal{S}_{\mu}$, and we construct the Hilbert subspace $\mathcal{H} \subset \mathcal{S}_{\mu}$ exactly as in section 3.2 above. Similarly, the inner product $\bar{\mu}$ on the vector space $\bar{\mathcal{S}}$ with symplectic structure $\bar{\Omega}: \mathcal{S} \times \bar{\mathcal{S}} \to \mathbb{C}$ defines a Hilbert subspace $\mathcal{H}' \subset \bar{\mathcal{S}}_{\mu}$. ($\mathcal{H}'$ is the orthogonal complement to $\bar{\mathcal{H}}$ in $\bar{\mathcal{S}}_{\mu}$.) Elements of $\mathcal{H}$ are called "particle states", and elements of $\mathcal{H}'$ are called "antiparticle states". We take the Hilbert space of the theory to be

$$
\mathfrak {F} _ {\mathrm{s}} (\mathfrak {K} \oplus \mathfrak {K} ^ {\prime}) \cong \mathfrak {F} _ {\mathrm{s}} (\mathfrak {K}) \otimes \mathfrak {F} _ {\mathrm{s}} (\mathfrak {K} ^ {\prime})\tag{4.7.3}
$$

As before, let $K: \delta \to \mathcal{H}$ denote the projection map (in the inner product $2\mu$) from $\delta$ to $\mathcal{H}$. Let $K': \overline{\delta} \to \mathcal{H}'$ denote the similar projection map to $\mathcal{H}'$. The construction of the theory is completed by defining, for each $\psi \in \delta$, the Schrodinger operator corresponding to the classical observable $\Omega(\overline{\psi}, \cdot)$ by

$$
\hat {\Omega} (\overline {{\psi}}, \cdot) = \mathrm{i} a (\overline {{K \psi}}) - \mathrm{i} a ^ {\dagger} (K ^ {\prime} \overline {{\psi}})\tag{4.7.4}
$$

(Note that $\hat{\Omega} (\overline{\psi},\cdot)$ now is not self-adjoint, corresponding to the fact that the classical observable $\Omega (\overline{\psi},\cdot)$ now is not real.) The (very minor) differences occurring in the analysis of the unitary equivalence of different constructions can be found in Wald (1979a). Again, the algebraic structure given by the commutation relations of the fundamental observables (4.7.4) is the same for all constructions, and the theory can be formulated via the algebraic approach in the same manner as for the real field.

Unlike bosonic fields, there is no "classical limit" of a fermion field, and the formulation of the quantum theory of a fermion field does not correspond simply to the quantum theory of a collection of ordinary harmonic oscillators. Nevertheless, the mathematical structure of the quantum theory of a fermion field is very closely analogous to that of the bosonic case. Consider, first, the construction of the quantum theory of a real, linear fermion field—such as a Majorana neutrino—in curved spacetime. For such a theory, there is one crucial difference occurring at the classical level from the case of a real, linear boson field: The vector space, $\mathcal{S}$, of classical solutions to the fermion field equations (say, with smooth, compact support initial data) has defined on it a natural symmetric, positive definite inner product, $\Lambda : \mathcal{S} \times \mathcal{S} \to \mathbb{R}$, rather than an antisymmetric, symplectic form, $\Omega$. As in the bosonic case, we proceed by complexifying $\mathcal{S}$ to obtain a space denoted $\mathcal{S}^{\mathfrak{C}}$. We may extend the action of the real inner product $\Lambda$ from $\mathcal{S}$ to $\mathcal{S}^{\mathfrak{C}}$ so that it defines a complex inner product on $\mathcal{S}^{\mathfrak{C}}$. We then complete $\mathcal{S}^{\mathfrak{C}}$ in this inner product to obtain a complex Hilbert space, $\mathcal{S}_{\Lambda^{\mathfrak{C}}}$. Note that, unlike the bosonic case, there is no need to choose an analog of $\mu$ for this step. Nevertheless, a choice analogous to the choice of $\mu$ must be made to define the "one-particle Hilbert space", $\mathcal{H}$, of the quantum field theory construction. We choose $\mathcal{H}$ to be any complex subspace of $\mathcal{S}_{\Lambda^{\mathfrak{C}}}$ which satisfies the analog of properties (ii) and (iii) of section 2.3. More precisely, the choice of $\mathcal{H}$ is restricted only by the requirement that it and its complex conjugate space, $\overline{\mathcal{H}}$, span $\mathcal{S}_{\Lambda^{\mathfrak{C}}}$ and be orthogonal to each other in the inner product $\Lambda$. We define the inner product on $\mathcal{H}$ to be simply the restriction of $\Lambda$ to $\mathcal{H}$. The Hilbert space of the quantum field theory then is taken to be the antisymmetric Fock space, $\mathcal{F}_a(\mathcal{H})$, constructed from $\mathcal{H}$ (see Appendix A.2). For each $\psi \in \mathcal{S}$, the operator $\hat{\Lambda}(\psi, \cdot)$ on $\mathcal{F}_a(\mathcal{H})$ corresponding to the classical quantity $\Lambda(\psi, \cdot)$ is then taken to be

$$
\hat {\Lambda} (\psi , \cdot) = a (\overline {{K}} \psi) + a ^ {\dagger} (K \psi)\tag{4.7.5}
$$

where $K: \mathcal{S}_{\Lambda}^{\mathbb{C}} \to \mathfrak{H}$ and $K: \mathcal{S}_{\Lambda}^{\mathbb{C}} \to \overline{\mathfrak{H}}$ are the projection maps from $\mathcal{S}_{\Lambda}^{\mathbb{C}}$ onto $\mathfrak{H}$ and $\overline{\mathfrak{H}}$, respectively, and a and a† denote the annihilation and creation operators on $\mathfrak{F}_a(\mathfrak{H})$ (defined by the analogs of eqs. (A.3.4) and (A.3.5), with antisymmetrization replacing symmetrization). The analysis of the unitary equivalence of different constructions then proceeds in close parallel with the bosonic case (see Wald (1979a) for details). It is noteworthy here that the sign changes in this analysis resulting from basing the construction upon a real inner product space, $(\mathcal{S}, \Lambda)$, rather than a real, symplectic vector space, $(\mathcal{S}, \Omega)$, are precisely compensated by the choice of antisymmetric rather than symmetric Fock space.

Equation (4.7.5) gives rise to "canonical anticommutation relations" for the fermion field operator, which have the same algebraic structure for all constructions. Consequently, the theory may be formulated via the algebraic approach using the "canonical anticommutation algebra" in parallel with the "canonical commutation algebra" used in the bosonic case. The one notable difference occurring here is that a and $a^{\dagger}$ are bounded operators on $\mathfrak{F}_a(\mathfrak{K})$, so the operators $\hat{\Lambda} (\psi ,\cdot)$ also are bounded. Hence, one can work directly with the algebra of the operators (4.7.5), i.e., there is no need to exponentiate these operators in the manner done to construct the Weyl algebra in the bosonic case.

Finally, the further modifications needed to treat a complex fermion field parallel the bosonic case discussed above; see Dimock (1982) for the case of a Dirac field.