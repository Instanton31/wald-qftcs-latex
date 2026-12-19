## 3 Quantum Fields in Flat Spacetime

This chapter constructs the quantum theory of a free (i.e., linear) Klein-Gordon field in Minkowski spacetime. Section 3.1 presents the construction in a manner that corresponds closely to what is found in standard textbook treatments. This approach relies heavily upon a "plane wave expansion", in which the field assumes the explicit form of an infinite system of decoupled, time-independent, harmonic oscillators. Section 3.2 reformulates this construction without using a plane wave expansion, thereby enabling us to distinguish clearly between the essential input in the construction (namely, the choice of the subspace of "positive frequency solutions" to the Klein-Gordon equation) and inessential input (namely, the choice of a particular basis for these positive frequency solutions). A generalization of this construction which allows one to make more general choices of a subspace of (complex) solutions to the Klein-Gordon equation then will be presented. Since no analog of either a plane wave basis or a choice of "positive frequency subspace" is available in a general curved spacetime, this reformulation is of crucial importance for the construction of quantum field theory in curved spacetime given in the next chapter. Indeed, the reformulation given in section 3.2 comprises most of the "hard work" related to the construction of quantum field theory in curved spacetime. The chapter concludes in section 3.3 with an analysis showing how a particle interpretation can be given to the states of the Klein-Gordon field in Minkowski spacetime. This analysis generalizes straightforwardly to stationary, curved spacetimes (see section 4.3), but in a general, nonstationary spacetime, the states of the quantum field typically will not possess a physically meaningful particle interpretation, except in an approximate or asymptotic sense.

## 3.1 Basic Construction

In this section, we shall construct the quantum theory of a real, linear (i.e., non-self-interacting) Klein-Gordon field in Minkowski spacetime. We shall do so by "putting the field in a box", noting that its normal modes comprise an infinite system of decoupled harmonic oscillators, and then applying an appropriate version of the construction of the previous chapter.

The action of the Klein-Gordon field in Minkowski spacetime is

$$
S = - \frac {1}{2} \int (\partial_ {a} \phi \partial^ {a} \phi + m ^ {2} \phi^ {2}) d ^ {4} x\tag{3.1.1}
$$

The classical equations of motion arising from S are

$$
\partial^ {a} \partial_ {a} \phi - m ^ {2} \phi = 0\tag{3.1.2}
$$

By introducing a global inertial coordinate system, we can re-write eq. (3.1.1) as

$$
\mathbf {S} = \int \boldsymbol {\mathfrak {X}} d t\tag{3.1.3}
$$

with

$$
\mathfrak {X} = \frac {1}{2} \int [ \dot {\phi} ^ {2} - (\vec {\nabla} \phi) ^ {2} - m ^ {2} \phi^ {2} ] d ^ {3} x\tag{3.1.4}
$$

where the dot denotes a time derivative.

In order to simplify the technical details of the initial discussion, we now (provisionally) replace the infinite Euclidean space, $\mathbb{R}^3$, by a flat 3-torus, $T^3$, of side L, i.e., we "put the field in a box with periodic boundary conditions." A reformulation of this construction without using this artifice will be given in the next section. We then expand $\phi$ in a Fourier series,

$$
\phi (t, \mathbf {x}) = L ^ {- 3 / 2} \sum_ {\mathbf {k}} \phi_ {\mathbf {k}} (t) \exp (\mathrm{i} \mathbf {k} \cdot \mathbf {x})\tag{3.1.5}
$$

where the vector k is of the form

$$
\mathbf {k} = \frac {2 \pi}{L} (n _ {1}, n _ {2}, n _ {3})\tag{3.1.6}
$$

with  $n_{1}$ ,  $n_{2}$ ,  $n_{3}$  integers, and where, in this section, boldface letters will indicate (three-dimensional) spatial vectors. The coefficients  $\phi_{\mathbf{k}}(t)$  are given in terms of  $\phi$  by

$$
\phi_ {\mathbf {k}} (t) = L ^ {- 3 / 2} \int \phi (t, \mathbf {x}) \exp (- i \mathbf {k} \cdot \mathbf {x}) d ^ {3} x\tag{3.1.7}
$$

The reality of $\phi$ implies that

$$
\overline {{\phi}} _ {\mathbf {k}} = \phi_ {- \mathbf {k}}\tag{3.1.8}
$$

The Lagrangian, $\mathfrak{X}$, then can be expressed as

$$
\mathfrak {X} = \sum_ {\mathbf {k}} \left\{\frac {1}{2} | \dot {\phi} _ {\mathbf {k}} | ^ {2} - \frac {1}{2} \omega_ {\mathbf {k}} ^ {2} | \phi_ {\mathbf {k}} | ^ {2} \right\}\tag{3.1.9}
$$

where

$$
\omega_ {\mathbf {k}} ^ {2} = \mathbf {k} ^ {2} + m ^ {2}\tag{3.1.10}
$$

Comparing eq. (3.1.9) with eq. (2.3.1), we see that the Klein-Gordon field may be viewed as an infinite collection of decoupled, time-independent, harmonic oscillators. More precisely, $\sqrt{2}$ Re ($\phi_{\mathbf{k}}$) and $\sqrt{2}$ Im ($\phi_{\mathbf{k}}$) are the "position observables" for a countably infinite set of independent, real harmonic oscillators. (Here the factor of $\sqrt{2}$ arises from the fact that the oscillator labeled by $\mathbf{k}$ is the same oscillator as the one labeled by $-\mathbf{k}$ on account of eq. (3.1.8), so the sum over all $\mathbf{k}$ in eq. (3.1.9) double-counts the oscillators.) Thus, in order to construct the quantum field theory of the free Klein-Gordon scalar field, we simply need to generalize the construction of the previous chapter for finitely many decoupled, time independent oscillators to the case of a countably infinite number of oscillators.

In the previous chapter, we gave two equivalent prescriptions for constructing the Hilbert space for the quantum theory of finitely many oscillators: (1) Take the tensor product space of the Hilbert spaces for the individual oscillators. (2) Construct a Fock space based upon a Hilbert space of (complex) classical solutions. In the present case of infinitely many oscillators, this first prescription is no longer available. Although the tensor product of infinitely many Hilbert spaces can be defined (von Neumann 1938), it is "too large" to be suitable for use in a (normal type of) quantum theory in that it is not separable and the representation it provides of the canonical commutation relations is reducible.

On the other hand, the second prescription generalizes straightforwardly to the present case. We define $\mathfrak{H}$ to be the Hilbert space of positive frequency solutions to the Klein-Gordon equation (3.1.2), with inner product defined by eq. (2.3.16). In the next section, we shall state more precisely and generally how $\mathfrak{H}$ is constructed, but in the present context (where "space" is $T^3$), it suffices to say that an orthonormal basis of $\mathfrak{H}$ is provided by "plane-

wave" solutions of the form

$$
\psi_ {\mathbf {k}} = \frac {\exp (\mathrm{i} \mathbf {k} \cdot \mathbf {x} - \mathrm{i} \omega_ {\mathbf {k}} t)}{(2 \omega_ {\mathbf {k}}) ^ {1 / 2} L ^ {3 / 2}}\tag{3.1.11}
$$

with k given by eq. (3.1.6) and  $\omega_{k} > 0$  given by eq. (3.1.10).

We choose the Hilbert space, $\mathcal{F}$, to be $\mathcal{F}_s(\mathcal{K})$. (The fact that $\mathcal{K}$ is now infinite dimensional poses no problem for the definition of $\mathcal{F}_s(\mathcal{K})$; see Appendix A.2 for further discussion of the Fock space construction.) Let $b_k$ and $c_k$ denote, respectively, the annihilation operators associated with the normalized positive frequency solutions corresponding to excitations of the oscillators $\sqrt{2} \operatorname{Re}(\phi_k)$ and $\sqrt{2} \operatorname{Im}(\phi_k)$, respectively. (By the reality condition (3.1.8), $b_k$ and $c_k$ are not independent of $b_{-k}$ and $c_{-k}$; indeed, we have $b_{-k} = b_k$, $c_{-k} = -c_k$.) The "position observables" of the theory are then represented in the Schrodinger picture by the operators

$$
\sqrt {2} \operatorname{Re} \phi_ {\mathbf {k}} = \frac {1}{\sqrt {2 \omega_ {\mathbf {k}}}} \left(b _ {\mathbf {k}} + b _ {\mathbf {k}} ^ {\dagger}\right)\tag{3.1.12}
$$

$$
\sqrt {2} \operatorname{Im} \phi_ {\mathbf {k}} = \frac {1}{\sqrt {2 \omega_ {\mathbf {k}}}} \left(c _ {\mathbf {k}} + c _ {\mathbf {k}} ^ {\dagger}\right)\tag{3.1.13}
$$

Analogs of eqs. (2.3.18) and (2.3.19) then hold for the Heisenberg position and momentum operators. This specifies the key observables—namely, "position", "momentum", and the Hamiltonian up to a multiple of the identity operator—of the quantum field theory. It should be emphasized that there are no mathematical difficulties whatsoever at this stage of the construction.

It is convenient to define the operator  $a_{k}$  by

$$
a _ {k} = \frac {1}{\sqrt {2}} (b _ {k} + i c _ {k})\tag{3.1.14}
$$

Then $a_k$ and $a_{-k}$ can be viewed as independent, and we have (for all $k$ of the form (3.1.6))

$$
[ a _ {k}, a _ {k ^ {\prime}} ] = 0, [ a _ {k}, a _ {k ^ {\prime}} ^ {\dagger} ] = \delta_ {k k ^ {\prime}} I\tag{3.1.15}
$$

It follows directly from eqs. (3.1.12)-(3.1.14) that the Schrodinger picture observable $\hat{\phi}_{\mathbf{k}}$ corresponding to the classical complex observable  $\phi_{k}$  defined by eq. (3.1.7) is given by

$$
\hat {\phi} _ {k} = \frac {1}{\sqrt {2 \omega_ {k}}} (a _ {k} + a _ {- k ^ {\dagger}})\tag{3.1.16}
$$

Equations (3.1.5) and (3.1.16) now yield the following formal expression for a (Schrodinger picture) operator $\hat{\phi}(\mathbf{x})$ representing the value of the field at spatial point $\mathbf{x}$:

$$
\begin{array}{l} \hat {\phi} (\mathbf {x}) = L ^ {- 3 / 2} \sum_ {\mathbf {k}} \exp (i \mathbf {k} \cdot \mathbf {x}) \hat {\phi} _ {\mathbf {k}} \\ = \sum_ {\mathbf {k}} \left\{\frac {\exp (i \mathbf {k} \cdot \mathbf {x})}{(2 \omega_ {\mathbf {k}}) ^ {1 / 2} L ^ {3 / 2}} a _ {\mathbf {k}} + \frac {\exp (- i \mathbf {k} \cdot \mathbf {x})}{(2 \omega_ {\mathbf {k}}) ^ {1 / 2} L ^ {3 / 2}} a _ {\mathbf {k}} + \right\} \end{array}\tag{3.1.17}
$$

The corresponding Heisenberg operator  $\hat{\phi}(t; x)$  is given by

$$
\widehat {\phi} (t; \mathbf {x}) = \sum_ {\mathbf {k}} \left\{\frac {\exp (i \mathbf {k} \cdot \mathbf {x} - i \omega_ {\mathbf {k}} t)}{(2 \omega_ {\mathbf {k}}) ^ {1 / 2} L ^ {3 / 2}} a _ {\mathbf {k}} + h. c. \right\}\tag{3.1.18}
$$

where "h.c." denotes "hermitian conjugate", i.e., the adjoint of the preceding operator. Note that eq. (3.1.18) has the form

$$
\hat {\phi} (t; \mathbf {x}) = \sum_ {i} \left\{\psi_ {i} (t, \mathbf {x}) a _ {i} + \overline {{\psi}} _ {i} (t, \mathbf {x}) a _ {i} ^ {\dagger} \right\}\tag{3.1.19}
$$

where $\{\psi_{i}\}$ is the orthonormal basis (3.1.11) of $\mathfrak{K}$, and $a_{i}$ is the annihilation operator associated with $\psi_{i}$. However, although all of the steps preceding eq. (3.1.17) are mathematically well defined, the infinite sums appearing in eqs. (3.1.17)-(3.1.19) do not converge, and the theory actually does not admit an observable corresponding to the value of the field at spacetime point $(t, x)$. Nevertheless, as we shall see at the end of the next section, a well defined expression can be given for the quantum field as an operator-valued distribution, which formally corresponds to eq. (3.1.19).

## 3.2 Reformulation

In the previous section, we constructed a quantum theory of a real Klein-Gordon scalar field by using a plane wave basis of solutions to explicitly express the field as a collection of decoupled, time-independent harmonic oscillators. In this section we shall reformulate this construction in a manner that does not rely upon having such a plane wave basis. As already mentioned above, this reformulation is essential for generalizing the construction to curved spacetime, where no analog of such a plane wave basis is available in general. (Indeed, such a reformulation also is needed to make the construction rigorous in flat spacetime when we do not "put the field in a box", since plane waves in  $R^{3}$  are not normalizable.) We then shall define (distributional) field observables in the theory corresponding to eq. (3.1.19).

To begin, we must define more precisely the classical phase space, $\mathfrak{M}$, and solution space, $\delta$, of the Klein-Gordon field. From the Lagrangian density (3.1.4), we see that the momentum density, $\pi$, of the Klein-Gordon field on the three-dimensional hypersurface, $\Sigma_0$, corresponding to global inertial time $t = 0$ is given by

$$
\pi = \frac {\delta S}{\delta \dot {\phi}} = \dot {\phi}\tag{3.2.1}
$$

Thus, a point in phase space corresponds to a specification of the pair of functions $\phi(x)$ and $\pi(x)$ on $\Sigma_0$. However, in order to define $\mathfrak{M}$ precisely, we must specify precisely what class of functions are permitted. This is largely at our discretion, limited only by the following considerations: We need a sufficiently "nice" class of functions in order that mathematical structures such as the symplectic form (see below) are well defined. However, the choice of functions cannot be so restrictive that the local degrees of freedom of the system are inhibited. The class of functions comprised by "Schwartz space" (see, e.g., Reed and Simon (1980)) meets these criteria and is most commonly chosen for quantum field theory in Minkowski spacetime. However, the notion of Schwartz space does not generalize to a general, curved spacetime. Hence, we shall define $\mathfrak{M}$ to consist of initial data which are smooth and of compact support on $\Sigma_0$, i.e.,

$$
\mathfrak {M} \equiv \{[ \phi , \pi ] \mid \phi : \Sigma_ {0} \to \mathbb {R}, \pi : \Sigma_ {0} \to \mathbb {R}; \phi , \pi \in C _ {0} ^ {\infty} (\Sigma_ {0}) \}\tag{3.2.2}
$$

By the well posedness of the initial value formulation for eq. (3.1.2) (see section 4.1 below), it follows that every point of $\mathfrak{M}$ uniquely determines a solution to the Klein-Gordon equation. We define $\delta$ to be the space of solutions which arise from initial data in $\mathfrak{M}$.

The Lagrangian (3.1.4) gives rise to a symplectic structure $\Omega: \mathfrak{M} \times \mathfrak{M} \to \mathbb{R}$ via

$$
\Omega \{[ \phi_ {1}, \pi_ {1} ], [ \phi_ {2}, \pi_ {2} ] \} = \int_ {\Sigma_ {0}} \mathrm{d} ^ {3} x (\pi_ {1} \phi_ {2} - \pi_ {2} \phi_ {1})\tag{3.2.3}
$$

Again, the "symplectic product" is conserved for solutions, thus giving rise to a natural symplectic structure (also denoted $\Omega$) on $\delta$.

The fundamental Poisson brackets on $\mathfrak{M}$ can be expressed as (see eq. (2.1.10) above)

$$
\left\{\Omega \big ([ \phi_ {1}, \pi_ {1} ], \cdot \big), \Omega \big ([ \phi_ {2}, \pi_ {2} ], \cdot \big) \right\} = - \Omega \big ([ \phi_ {1}, \pi_ {1} ], [ \phi_ {2}, \pi_ {2} ])\tag{3.2.4}
$$

Note that the significant advantage of eq. (2.1.10) over eqs. (2.1.7)-(2.1.8) now can be seen, since no natural choice of basis of $\mathfrak{M}$ exists; in particular, the (real and imaginary parts of) plane wave solutions do not lie in $\mathfrak{M}$. Note also that if we choose $[\phi_1, \pi_1] = [0, f_1]$ and $[\phi_2, \pi_2] = [f_2, 0]$, eq. (3.2.4) takes the form

$$
\left\{\int f _ {1} \phi , \int f _ {2} \pi \right\} = \int f _ {1} f _ {2}\tag{3.2.5}
$$

(Here " $\int f_{1}\phi$ means the function on M whose value at point $[\phi,\pi]$ is $\int f_{1}\phi$.) Equation (3.2.5) can be re-expressed more loosely in the familiar form

$$
\{\phi (\mathsf {x} _ {1}), \pi (\mathsf {x} _ {2}) \} = \delta (\mathsf {x} _ {1} - \mathsf {x} _ {2})\tag{3.2.6}
$$

We wish to construct a quantum theory in which the functions $\Omega([\phi,\pi],\cdot)$ on the classical phase space $\mathfrak{M}$ are represented (irreducibly) by operators $\hat{\Omega}([\phi,\pi],\cdot)$ satisfying the commutation relations corresponding to (3.2.4), namely,

$$
\left[ \hat {\Omega} ([ \phi_ {1}, \pi_ {1} ], \cdot), \hat {\Omega} ([ \phi_ {2}, \pi_ {2} ], \cdot) \right] = - \mathrm{i} \Omega ([ \phi_ {1}, \pi_ {1} ], [ \phi_ {2}, \pi_ {2} ]) \mathrm{I}\tag{3.2.7}
$$

As in the finite dimensional case, we will freely make use of the correspondence between $\mathfrak{M}$ and $\delta$. Thus, equivalently, we seek to obtain operators $\hat{\Omega}(\psi,\cdot)$ satisfying the analog of eq. (3.2.7) for all $\psi\in\delta$. Motivated by the ideas and results of the previous subsection (as well as those for the finite degree of freedom case), we construct the quantum theory as follows: Given any $\psi \in \mathcal{S}$, we decompose it into its parts which oscillate with positive and negative frequency with respect to time:

$$
\psi = \psi^ {+} + \psi^ {-}\tag{3.2.8}
$$

(A mathematically precise prescription for this decomposition will be given in section 4.3 in the more general context of a Klein-Gordon field in a curved, stationary spacetime.) Let $\mathcal{S}^{\mathbb{C}+}$ denote the subspace spanned by the positive frequency parts of solutions in $\mathcal{S}$. (Note, however, that since a positive frequency solution can be extended to a holomorphic function in the lower-half complex-t plane, it follows from the "edge of the wedge" theorem (see Streater and Wightman (1964)) that any nonzero element of $\mathcal{S}^{\mathbb{C}+}$ cannot have initial data of compact support, and hence cannot lie in the complexification, $\mathcal{S}^{\mathbb{C}}$, of $\mathcal{S}$. The awkwardness caused by this would have been alleviated if we had chosen $\mathcal{S}$ to be the space of solutions with initial data in Schwartz space.) On $\mathcal{S}^{\mathbb{C}+}$, we define the Klein-Gordon inner product by

$$
(\psi^ {+}, \chi^ {+}) = - i \Omega (\overline {{\psi}} ^ {+}, \chi^ {+})\tag{3.2.9}
$$

Here the definition of $\Omega$ has been extended to $\mathcal{S}^{\mathbb{C}+}$ using eq. (3.2.3), and it can be shown that this extension is well defined and that the right side of eq. (3.2.9) is positive-definite, provided that, in the case of a massless Klein-Gordon field, the Minkowski spacetime dimension is greater than two. ("Infra-red divergences" occur for the massless Klein-Gordon field in two spacetime dimensions, i.e., in general, $\psi^{+}$ will fall off too slowly at infinity to allow $\Omega$ to be defined.) We then Cauchy-complete $\mathcal{S}^{\mathbb{C}+}$ in the norm defined by this inner product to obtain a complex Hilbert space $\mathfrak{H}$ (see Appendix A.1). This provides a mathematically precise definition of $\mathfrak{H}$ without the need to "put the field in a box". Note that the association $\psi\to\psi^{+}$ yields a (real) linear one-to-one map $K:\mathcal{S}\to\mathfrak{H}$ which takes $\mathcal{S}$ into a dense subspace of $\mathfrak{H}$.

The quantum theory is specified as follows: We take the Hilbert space to be $\mathcal{F}_{s}(\mathcal{H})$. For each $\psi \in \mathcal{S}$, we define the operator $\hat{\Omega}(\psi, \cdot)$ on $\mathcal{F}_{s}(\mathcal{H})$ by

$$
\hat {\Omega} (\psi , \cdot) = \mathrm{i} a (\overline {{K \psi}}) - \mathrm{i} a ^ {\dagger} (K \psi)\tag{3.2.10}
$$

(see eq. (2.3.20) above). We take the Heisenberg representative of this observable to be

$$
\hat {\Omega} _ {H} (\psi , \cdot) = i a (\overline {{K \psi_ {t}}}) - i a ^ {\dagger} (K \psi_ {t})\tag{3.2.11}
$$

(see eq. (2.3.21)) where  $\psi_{t}$  is the solution whose initial data at time t equals the initial data for  $\psi$  at t = 0. As before, eq. (3.2.11) determines the Hamiltonian up to a multiple of the identity operator.

To compare this construction with that of the previous section, suppose again that "space" is a 3-torus of side L. Let $\psi$ be the solution whose initial data at $t = 0$ is $[0, L^{-3/2} \cos k \cdot x]$. Then by eqs. (3.2.3) and (3.1.7), the value of function $\Omega(\psi, \cdot)$ at a point $[\phi, \pi]$ of $\mathfrak{M}$ is just $\operatorname{Re}(\phi_k)$. Now, the positive and negative frequency parts of the solution $\psi$ are

$$
\psi^ {+} = \mathrm{i} (2 \omega_ {\mathbf {k}}) ^ {- 1} L ^ {- 3 / 2} \cos (\mathbf {k} \cdot \mathbf {x}) \exp (- \mathrm{i} \omega_ {\mathbf {k}} t)\tag{3.2.12}
$$

$$
\psi^ {-} = - i (2 \omega_ {\mathbf {k}}) ^ {- 1} L ^ {- 3 / 2} \cos (\mathbf {k} \cdot \mathbf {x}) \exp (+ i \omega_ {\mathbf {k}} t)\tag{3.2.13}
$$

Hence, we have

$$
a (\overline {{K \psi}}) = - \frac {\mathrm{i}}{2} (2 \omega_ {k}) ^ {- 1 / 2} (a _ {k} + a _ {- k})\tag{3.2.14}
$$

where $a_{k}$ denotes the annihilation operator associated with the normalized solution $(2\omega_{k})^{-1/2} L^{-3/2} \exp (ik \cdot x - i\omega_{k}t)$. Thus, eq. (3.2.10) reduces to

$$
\hat {\Omega} (\psi , \cdot) = \frac {1}{2} (2 \omega_ {k}) ^ {- 1 / 2} (a _ {k} + a _ {- k}) + h. c.\tag{3.2.15}
$$

This agrees precisely with the expression for Re ( $\phi_{k}$ ) obtained from eq. (3.1.16). Similar results hold for Im ( $\phi_{k}$ ). Thus, our reformulation reproduces the quantum theory constructed in the previous section. However, the necessity of choosing a preferred, plane wave basis now has been completely eliminated, and we also have dispensed with the artifice of "putting the field in a box".

Although we have eliminated the need to choose a plane wave basis, it should be emphasized that there does remain one important choice in our reformulation of the quantum theory: the specification of an appropriate subspace of (complex) solutions which is to serve as the Hilbert space, $\mathfrak{H}$. As discussed in section 2.3, in the case of finitely many oscillators, the choice of $\mathfrak{H}$ actually is irrelevant in that different choices of $\mathfrak{H}$ (satisfying properties (i)-(iii)) give rise to unitarily equivalent theories. Indeed, our choice of $\mathfrak{H}$ as the subspace of positive frequency solutions for finitely many, time-independent oscillators is "preferred" only in that it has the convenient feature of making the state $10 > \in \mathfrak{F}_s(\mathfrak{H})$ a ground state of the Hamiltonian. However, as we shall see explicitly in section 4.4 below, the choice of $\mathfrak{H}$ is not irrelevant in field theory. If our interest was solely to define quantum field theory in Minkowski spacetime, we could justify our selection of $\mathfrak{H}$ as the subspace of positive frequency solutions as being the natural one arising from the time translation invariance of the classical theory, which, in turn, is a consequence of the Poincaré invariance of the theory. However, in a general, nonstationary, curved spacetime, we will not have any criterion available (like Poincaré invariance) to select a unique, preferred choice of $\mathfrak{H}$, and we will have to deal with the large class of unitarily inequivalent constructions arising from our freedom to choose $\mathfrak{H}$.

Therefore, it is important to understand exactly what freedom is available in the choice of $\mathfrak{H}$, i.e., to state precisely what conditions on $\mathfrak{H}$ are necessary and sufficient for the above construction of a quantum field theory to be mathematically well defined. In the case of finitely many oscillators, the freedom involved in choosing $\mathfrak{H}$ was characterized in a very direct and simple fashion as the freedom of choosing a subspace of $\mathcal{S}^{\mathbb{C}}$ satisfying properties (i)-(iii) of section 2.3. However, when $\mathcal{S}$ is infinite dimensional, there is considerable awkwardness in attempting to characterize $\mathfrak{H}$ in this manner. The main reason for this awkwardness is that, unlike the finite-dimensional case, $\mathcal{S}$ must first be suitably "enlarged" (by Cauchy-completion) before $\mathfrak{H}$ can be viewed as a subspace of $\mathcal{S}^{\mathbb{C}}$. Indeed, we have already encountered this phenomenon in our construction above: No (nonzero) element of the Hilbert space, $\mathfrak{H}$, of the standard Minkowski spacetime quantum field theory actually lies in $\mathcal{S}^{\mathbb{C}}$, since all the solutions in $\mathcal{S}^{\mathbb{C}}$ have initial data of compact support, whereas no positive frequency solution can have this property. However, the required choice of "enlargement" of $\mathcal{S}$ makes use of the inner product of $\mathfrak{H}$, and thus is really part of the specification of $\mathfrak{H}$. Consequently, there is considerable potential for "circularity" in attempting to define $\mathfrak{H}$ as a subspace of an enlarged $\delta^{\mathfrak{C}}$, and there is considerable advantage to a construction which, in effect, simultaneously specifies both the enlargement of $\delta$ and the choice of $\mathfrak{H}$.

A much more satisfactory way of specifying the freedom involved in the choice of $\mathfrak{H}$ is obtained by proceeding in the manner described at the end of chapter 2: We specify a real inner product $\mu: \mathcal{B} \times \mathcal{B} \to \mathbb{R}$ satisfying, for all $\psi_1 \in \mathcal{B}$,

$$
\mu (\psi_ {1}, \psi_ {1}) = \frac {1}{4} \begin{array}{l l} \text {I.u.b.} & [ \Omega (\psi_ {1}, \psi_ {2}) ] ^ {2} \\ \psi_ {2} \neq 0 & \mu (\psi_ {2}, \psi_ {2}) \end{array}\tag{3.2.16}
$$

Note that eq. (3.2.16) differs from eq. (2.3.28) only in that we have replaced "max" by "least upper bound" (l.u.b.), since, in infinite dimensions, a maximum over all $\psi_{2} \neq 0$ need not be attained. Given such a $\mu$, we can enlarge $\delta$ to a real Hilbert space, $\delta_{\mu}$, with inner product $(\psi_{1}, \psi_{2}) = 2\mu(\psi_{1}, \psi_{2})$, by taking its Hilbert space completion (see Appendix A.1) in the norm $2\mu$. By eq. (3.2.16), the bilinear map, $\Omega: \delta \times \delta \to \mathbb{R}$, is bounded in the norm $2\mu$, so we may extend its action to $\delta_{\mu} \times \delta_{\mu}$ by continuity. We then define the operator $J: \delta_{\mu} \to \delta_{\mu}$ by

$$
\Omega (\psi_ {1}, \psi_ {2}) = 2 \mu (\psi_ {1}, J \psi_ {2}) = (\psi_ {1}, J \psi_ {2})\tag{3.2.17}
$$

(Since $\Omega$ is bounded, existence of a bounded linear map, $J$, on $\mathcal{S}_{\mu}$ satisfying eq. (3.2.17) follows from the Riesz lemma (see Appendix A.2) applied to a real Hilbert space.) From the antisymmetry of $\Omega$, it follows immediately that $J^{\dagger} = -J$. However, eq. (3.2.16) is equivalent to the statement that $J$ is norm preserving in the inner product $2\mu$, i.e., $J^{\dagger}J = I$. Hence, in particular, we have $J^{2} = -I$, and, consequently, $J$ endows $\mathcal{S}_{\mu}$ with a complex structure. Thus, we have shown that a specification of an inner product, $\mu$, satisfying eq. (3.2.16) gives rise to a complex structure, $J$, on $\mathcal{S}_{\mu}$. Note that, conversely, the specification of a complex structure, $J$, on $\mathcal{S}$ for which $-\Omega(\psi_{1}, J\psi_{2})$ is a positive definite inner product would give rise, via eq. (3.2.17), to a $\mu$ satisfying eq. (3.2.16), so one can view the specification of an inner product, $\mu$, on $\mathcal{S}$ satisfying eq. (3.2.16) as being roughly equivalent to the specification of a complex structure, $J$, on $\mathcal{S}$ satisfying the condition that $-\Omega(\psi_{1}, J\psi_{2})$ is positive definite. However, this equivalence is only rough because only a small class of complex structures obtained from the collection of $\mu$'s which satisfy eq.

(3.2.16) would actually map $\mathcal{S}$ into itself (rather than into $\mathcal{S}_{\mu}$).

We now complexify $\mathcal{S}_{\mu}$ and extend the actions of $\Omega, \mu$, and $J$ from $\mathcal{S}_{\mu}$ to $\mathcal{S}_{\mu}^{\mathbb{C}}$ by complex linearity. We define a (complex) inner product on $\mathcal{S}_{\mu}^{\mathbb{C}}$ by

$$
(\psi_ {1}, \psi_ {2}) = 2 \mu (\overline {{\psi}} _ {1}, \psi_ {2})\tag{3.2.18}
$$

for all $\psi_1, \psi_2 \in \mathcal{S}_{\mu}^{\mathbb{C}}$, thus making $\mathcal{S}_{\mu}^{\mathbb{C}}$ into a (complex) Hilbert space. To obtain the desired complex Hilbert subspace $\mathcal{H} \subset \mathcal{S}_{\mu}^{\mathbb{C}}$, we note that iJ: $\mathcal{S}_{\mu}^{\mathbb{C}} \to \mathcal{S}_{\mu}^{\mathbb{C}}$ is self-adjoint. From the spectral theorem, it then follows that $\mathcal{S}_{\mu}^{\mathbb{C}}$ decomposes into two orthogonal eigensubspaces of J (with eigenvalues $\pm i$), which are easily seen to be complex conjugates of each other. We define $\mathcal{H} \subset \mathcal{S}_{\mu}^{\mathbb{C}}$ to be the eigensubspace with $J = +i$. It then follows directly that $\mathcal{H}$ satisfies properties (i)-(iii) of section 2.3, with $\mathcal{S}^{\mathbb{C}}$ replaced by $\mathcal{S}_{\mu}^{\mathbb{C}}$ in property (ii). Thus, this construction generalizes to infinite dimensions the prescription for the finite dimensional case given in the last paragraph of section 2.3.

This construction shows that a choice of $\mathfrak{H}$ can be specified in a mathematically precise manner by a choice of $\mu$ satisfying eq. (3.2.16). Furthermore, note that the construction allows us to define the map $K:\mathcal{S}_{\mu}^{\mathbb{C}}\to\mathfrak{H}$ to be the orthogonal projection (in the inner product (3.2.18)) onto the subspace, $\mathfrak{H}$, of $\mathcal{S}_{\mu}^{\mathbb{C}}$. The restriction of $K$ to $\mathcal{S}$ defines a real-linear map $K:\mathcal{S}\to\mathfrak{H}$ with dense range in $\mathfrak{H}$ such that for all $\psi_{1},\psi_{2}\in\mathcal{S}$,

$$
\begin{array}{r l} (K \psi_ {1}, K \psi_ {2}) _ {\mathfrak {X}} & = - i \Omega (\overline {{K \psi_ {1}}}, K \psi_ {2}) \\ & = \mu (\psi_ {1}, \psi_ {2}) - \frac {i}{2} \Omega (\psi_ {1}, \psi_ {2}) \end{array}\tag{3.2.19}
$$

In particular, we have,

$$
\mathrm{Im} (K \psi_ {1}, K \psi_ {2}) _ {\mathfrak {X}} = - \frac {1}{2} \Omega (\psi_ {1}, \psi_ {2})\tag{3.2.20}
$$

Conversely, a specification of a Hilbert space $\mathfrak{H}$ together with a real-linear map $K:\mathcal{S}\to\mathfrak{H}$ which satisfies eq. (3.2.20) and whose range is dense in $\mathfrak{H}$ gives rise, via eq. (3.2.19), to a $\mu$ which satisfies eq. (3.2.16). This shows that the freedom involved in choosing $\mathfrak{H}$ is completely characterized by a choice of $\mu$ which satisfies eq. (3.2.16).

Actually, it is possible to consider even more general constructions in which $\mu$ merely satisfies the inequality (2.3.27) and, correspondingly, only the complexification of the range of $K$ restricted to $\mathcal{S}$ is dense in $\mathcal{H}$ (so that the span of $\mathcal{H}$ and its complex conjugate space, $\overline{\mathcal{H}}$, is "larger" than $\mathcal{S}_{\mu^{\mathbb{C}}}$). (Details of this more general construction can be found in Appendix A of Kay and Wald (1991).) Indeed, in the algebraic formulation (see section 4.5 below), it is natural to consider a far wider class of quantum field theory constructions. However, the class of constructions arising from a $\mu$ satisfying eq. (3.2.16) comprises the class most closely analogous to the quantum theory of finitely many oscillators, and—until we discuss the algebraic formulation—we shall restrict attention to this class.

Once we have chosen $\mathfrak{H}$ via a choice of $\mu$ satisfying eq. (3.2.16), the remainder of specification of the quantum field theory construction is straightforward: We take the Hilbert space of the quantum field theory to be $\mathfrak{F}_{\mathrm{s}}(\mathfrak{H})$. The fundamental observables $\hat{\Omega} (\psi ,\cdot)$ on $\mathfrak{F}_s(\mathfrak{H})$ then are defined by eq. (3.2.10), where $K$ is determined by $\mu$ as described above.

We conclude this section by showing that—in any of these constructions (including, of course, the original, standard construction)—the operator (3.2.10) actually can be re-interpreted as a spacetime average of the (Heisenberg) operator representing the value of the field. This will enable us to give a rigorous meaning to eq. (3.1.19), with $\hat{\phi}$ viewed as an "operator-valued distribution".

This re-interpretation arises from a relationship between classical solutions to eq. (3.1.2) and the vector space, $\mathfrak{T} = \mathrm{C}_{0}^{\infty}(\mathbb{R}^{4})$, of test functions on Minkowski spacetime, i.e., $\mathfrak{T}$ is comprised by functions on Minkowski spacetime which are smooth and of compact support. Recall that $(\mathcal{A},\Omega)$ was defined to be the symplectic vector space of solutions to eq. (3.1.2) with initial data, $[\phi ,\pi ]$, lying in $\mathbb{C}_0^\infty (\Sigma_0)$. Let $f\in \mathfrak{T}$ and let Af and Rf denote, respectively, the advanced and retarded solutions to the Klein-Gordon equation with source f, so that

$$
(\partial^ {a} \partial_ {a} - m ^ {2}) (A f) = f, (\partial^ {a} \partial_ {a} - m ^ {2}) (R f) = f\tag{3.2.21}
$$

with Af = 0 outside the causal past of the support of f, and Rf = 0 outside the causal future of the support of f. Then

$$
E f \equiv A f - R f\tag{3.2.22}
$$

is a solution to the homogeneous equation (3.1.2). Furthermore the initial data for this solution lies in $C_0^\infty(\Sigma_0)$. Hence, we obtain a linear map $E: \mathcal{T} \to \mathcal{B}$. The key properties of this map are stated in the following lemma:

Lemma 3.2.1 : The map $E: \mathcal{T} \to \delta$ satisfies the following three properties. (1) $E$ is onto, i.e., every $\psi \in \delta$ can be expressed as $\psi = Ef$ for some $f \in \mathcal{T}$. (2) $Ef = 0$ if and only if $f = (\partial^{a} \partial_{a} - m^{2})g$ for some $g \in \mathcal{T}$. (3) For all $\psi \in \delta$ and all $f \in \mathcal{T}$, we have

$$
\int \psi f d ^ {4} x = \Omega (E f, \psi)\tag{3.2.23}
$$

Proof : To prove property (1), let $\psi \in \mathcal{B}$. Let $\chi$ be any smooth function on spacetime such that $\chi = 0$ for $t \leq 0$ and $\chi = 1$ for $t \geq 1$, and define

$$
f = - (\partial^ {a} \partial_ {a} - m ^ {2}) (\chi \psi)\tag{3.2.24}
$$

Then $f \in \mathcal{T}$. Furthermore, $Af = (1 - \chi)\psi$ and $Rf = -\chi \psi$, since these quantities solve the inhomogeneous Klein-Gordon equation with the correct boundary conditions. Hence, we obtain $Ef = \psi$, as we desired to show.

To prove property (2), we note that if $f = (\partial^{a} \partial_{a} - m^{2})g$, then $Af = Rf = g$, so $Ef = 0$. Conversely, if $Ef = 0$, then $Af = Rf$, so both $Af$ and $Rf$ lie in $\mathfrak{T}$. But we have

$$
\mathsf {f} = (\partial^ {\mathsf {a}} \partial_ {\mathsf {a}} - \mathsf {m} ^ {2}) \mathsf {A f}\tag{3.2.25}
$$

and thus $f = (\partial^a \partial_a - m^2)g$ with $g = Af \in \mathcal{T}$.

Finally, to prove property (3), let $\psi \in \mathcal{B}$, $f \in \mathcal{T}$, and choose $t_1$, $t_2 \in \mathbb{R}$ so that $f = 0$ for all $t \in [t_1, t_2]$. Then, integrating by parts twice and using the fact that $\psi$ satisfies (3.1.2) we obtain the following version of Green's identity:

$$
\begin{array}{r l} \int d ^ {4} x \psi (\partial^ {a} \partial_ {a} - m ^ {2}) A f & = \int_ {t \in [ t _ {1}, t _ {2} ]} d ^ {4} x \psi (\partial^ {a} \partial_ {a} - m ^ {2}) A f \\ & = \int_ {t _ {1}} d ^ {3} x \left[ \psi \frac {\partial (A f)}{\partial t} - (A f) \frac {\partial \psi}{\partial t} \right] \end{array}\tag{3.2.26}
$$

However, on the hypersurface $t = t_1$, we have $Rf = 0$. Hence, taking account of eq. (3.2.25) and the definition of $\Omega$ (see eq. (3.2.3)), we obtain

$$
\int \mathrm{d} ^ {4} x \psi f = \Omega (E f, \psi)\tag{3.2.27}
$$

as we desired to show. □

The third property, eq. (3.2.27), of lemma 3.2.1 shows that for each $f \in \mathcal{T}$, the function $\Omega(Ef, \cdot)$ on $\delta$ is equal to what one would obtain by averaging the solution over spacetime, weighted by $f$. This suggests that in the quantum theory, we should identify the (Schrodinger) operator $\hat{\Omega}(Ef, \cdot)$—defined by eq. (3.2.10)—with the spacetime average of the (Heisenberg) quantum field operator, weighted by $f$. More precisely, define the operator $\hat{\phi}(f)$ by

$$
\hat {\phi} (f) = \hat {\Omega} (E f, \cdot) = i a (\overline {{K (E f)}}) - i a ^ {\dagger} (K (E f))\tag{3.2.28}
$$

Then $\hat{\phi}(f)$ has the interpretation of being the spacetime average (weighted by $f$) of the Heisenberg operator representing the value of the field at point $x$ at time $t$. Indeed, eq. (3.2.28) corresponds to what one would obtain by multiplying the formal expression (3.1.19) by $f$ and integrating over spacetime. Thus, although eq. (3.1.19) is mathematically ill-defined, eq. (3.2.28) provides a mathematically rigorous definition of the Heisenberg field operator $\hat{\phi}$ as an "operator-valued distribution" on spacetime, i.e. as a map from test functions into operators on $\mathfrak{F}_s(\mathcal{H})$.

Note that we may view the collection of all "smeared field operators", defined by eq. (3.2.28), as comprising the fundamental observables of the quantum field theory, since by property (1) of lemma 3.2.1, the specification of these observables for all $f \in \mathfrak{T}$ is equivalent to the specification of the observables $\hat{\Omega}(\psi, \cdot)$ for all $\psi \in \mathcal{B}$. Note also that the field operator $\hat{\phi}$ satisfies the distributional version of the Klein-Gordon equation, eq. (3.1.2), in the sense that for all $g \in \mathfrak{T}$ we have

$$
\hat {\phi} ([ \partial^ {a} \partial_ {a} - m ^ {2} ] g) = \hat {\Omega} (E [ \partial^ {a} \partial_ {a} - m ^ {2} ] g, \cdot) = 0\tag{3.2.29}
$$

where property (2) of lemma 3.2.1 was used. In addition, note that in terms of the "smeared field operators", the fundamental commutation relations are

$$
\begin{array}{r l} [ \hat {\phi} (f), \hat {\phi} (g) ] & = [ \hat {\Omega} (E f, \cdot), \hat {\Omega} (E g, \cdot) ] \\ & = - i \Omega (E f, E g) \\ & = - i E (f, g) \end{array}\tag{3.2.30}
$$

where property (3) of lemma 3.2.1 was used and where we have written $E(f,g) \equiv \int fEg \, d^4x$. Equation (3.2.30) frequently is expressed more loosely as

$$
[ \widehat {\phi} (\mathbf {x}), \widehat {\phi} (\mathbf {x} ^ {\prime}) ] = - \mathrm{i} E (\mathbf {x}, \mathbf {x} ^ {\prime})\tag{3.2.31}
$$

Finally, note that it follows immediately from eq. (3.2.28) that

$$
\begin{array}{l l} <   0 | \widehat {\phi} (f) \widehat {\phi} (g) | 0 > & = (K E f, K E g) _ {\mathfrak {H}} \\ & = \mu (E f, E g) - \frac {i}{2} E (f, g) \end{array}\tag{3.2.32}
$$

where eq. (3.2.19) was used in the second line. Thus, the bilinear map $\mu: \delta \times \delta \to \mathbb{R}$ used to construct the quantum field theory is directly and simply related to the real part of the "two-point function", $<0|\hat{\phi}(x)\hat{\phi}(x')|0>$, of the quantum field in the vacuum state defined by the construction.

## 3.3 Particle Interpretation

In the previous two sections, we presented the quantum theory of a Klein-Gordon field $\phi$ in Minkowski spacetime without ever mentioning the word "particle". This contrasts sharply with most presentations of quantum field theory, wherein one attempts at the outset to obtain a quantum theory of a relativistic particle, and ends up constructing a quantum field theory only because the theory of a relativistic particle runs into some mathematical difficulties. In such presentations, a particle interpretation of the states of the quantum field usually is taken for granted, since the Hilbert space, $\mathfrak{H}$, makes its first appearance in the attempt to define a Hilbert space for a single relativistic particle, and the Fock space, $\mathfrak{F}_{\mathrm{s}}(\mathfrak{H})$, initially appears in the attempt to allow multiparticle states. However, irrespective of the manner in which the formulation of quantum field theory is introduced, the interpretation of the states of a quantum field in terms of "particles" requires justification.

As our presentation makes manifest, quantum field theory is the quantum theory of a field, not a theory of "particles". However, when we consider the manner in which a quantum field interacts with other systems to which it is coupled, an interpretation of the states in $\mathfrak{F}_{\mathrm{s}}(\mathcal{H})$ in terms of "particles" naturally arises. It is, of course, essential that this be the case if quantum field theory is to describe observed phenomena, since "particle-like" behavior is commonly observed. Indeed, experiments designed to explore quantum field phenomena are usually referred to as "particle physics" experiments.

In this section, we shall illustrate how a particle interpretation of states in the standard quantum field theory in Minkowski spacetime arises by analyzing a simple model coupling of a quantum field to a two-level quantum mechanical system (Unruh and Wald 1984). This analysis provides a good illustration of the nature—and limitations—of the notion of "particles" in quantum field theory in flat spacetime. The limitations of this notion are considerably greater in curved spacetime, where a useful particle interpretation of states does not, in general, exist.

Consider a two level quantum mechanical system which is linearly coupled to a Klein-Gordon quantum field, $\phi$, in Minkowski spacetime. More precisely, we consider a combined system whose total Hamiltonian is time-independent and is of the form

$$
H = H _ {\phi} + H _ {q} + H _ {\text {int}}\tag{3.3.1}
$$

Here, $H_{\phi}$ denotes the Hamiltonian of the free Klein-Gordon field theory constructed in the previous section. The unperturbed two-level quantum system is taken to have energy eigenstates $|\mathfrak{X}_0\rangle$ and $|\mathfrak{X}_1\rangle$, with energies 0 and $\sigma$ respectively, so its (unperturbed) Hamiltonian is taken to have the form

$$
H _ {q} = \sigma A ^ {\dagger} A\tag{3.3.2}
$$

where the operator A is defined by

$$
\mathrm{A} | \mathfrak {X} _ {0} > = 0, \quad \mathrm{A} | \mathfrak {X} _ {1} > = | \mathfrak {X} _ {0} >\tag{3.3.3}
$$

We choose the interaction Hamiltonian,  $H_{int}$ , of this model to be

$$
\mathrm{H} _ {\text {int}} = \varepsilon (\mathrm{t}) \int \mathrm{d} ^ {3} \mathrm{x} \hat {\phi} (\mathrm{x}) [ \mathrm{F} (\mathrm{x}) \mathrm{A} + \mathrm{h.c.} ]\tag{3.3.4}
$$

where the spatial function $F(\mathbf{x})$ is in $C_0^\infty (\mathbb{R}^3)$, and the coupling constant $\varepsilon(t)$ is smoothly "turned on" and "turned off" at finite times, so that $\varepsilon \in C_0^\infty(\mathbb{R})$.

We wish to calculate—to lowest order in $\varepsilon$—the transitions of the two-level system induced by its coupling to the field, as well as the resulting changes in the state of the field. As in most calculations in time-dependent perturbation theory, it is convenient to work in the "interaction picture". From the definition, (3.3.3), of A, it follows immediately that in the interaction picture, we have

$$
\mathsf {A} _ {I} (t) = \mathrm{e} ^ {- \mathrm{i} \sigma t} \mathsf {A} _ {s}\tag{3.3.5}
$$

where  $A_{s}$  denotes the (time-independent) Schrodinger picture operator. Hence, in the interaction representation, the interaction Hamiltonian can be expressed as

$$
(H _ {\text {int}}) _ {I} = \int d ^ {3} x [ \varepsilon (t) e ^ {- i \sigma t} F (\mathbf {x}) \phi_ {I} (t, \mathbf {x}) A _ {s} + h. c. ]\tag{3.3.6}
$$

We consider the case where initially (i.e., before the interaction is "turned on"), the two-level system is in an arbitrary state $|\mathfrak{X}>$ and the field is in the state

$$
\mathrm{In} _ {\psi} > \equiv (0,.., 0, \psi^ {a _ {1}} \dots \psi^ {a _ {n}}, 0, \dots)\tag{3.3.7}
$$

for some $\psi \in \mathcal{H}$ with unit norm, where the Fock space index notation used here is explained in Appendix A.3. (In standard terminology, the state (3.3.7) normally would be called an "n-particle state", with all the individual particles in state $\psi$. However, I shall refrain from using such terminology at this stage, since the goal of the analysis here is precisely to investigate to what extent this terminology is justified.) Thus, we assume that the initial state of the full system is

$$
| \Psi_ {i} > = | \mathfrak {X} > | n _ {\psi} >\tag{3.3.8}
$$

Then, from the standard formulas of time-dependent perturbation theory, we find that to first order in  $\varepsilon$ , the final joint state of the two-level and field system is

$$
\left| \Psi_ {i} > = \left[ I - i \int_ {- \infty} ^ {\infty} d t (H _ {i n t}) _ {I} \right] \right| \Psi_ {i} >\tag{3.3.9}
$$

From eq. (3.3.6), we may write

$$
\int_ {- \infty} ^ {\infty} \mathrm{d} t (H _ {\text {int}}) _ {I} = \phi_ {I} (f) A _ {s} + h. c.\tag{3.3.10}
$$

where

$$
\mathsf {f} (t, \mathbf {x}) = \varepsilon (t) \mathrm{e} ^ {- \mathrm{i} \sigma t} F (\mathbf {x})\tag{3.3.11}
$$

so that f is a (complex) test function, and by  $\phi_{1}(f)$  we mean,

$$
\phi_ {\mathrm{I}} (\mathsf {f}) = \phi_ {\mathrm{I}} (\mathsf {R e f}) + \mathrm{i} \phi_ {\mathrm{I}} (\operatorname{Im} \mathsf {f}).\tag{3.3.12}
$$

Since the interaction representation coincides with the Heisenberg representation for the noninteracting theory, from eq. (3.2.28) we obtain

$$
\phi_ {I} (f) = i a (\overline {{K E f}}) - i a ^ {\dagger} (K E f)\tag{3.3.13}
$$

where we have extended the action of K from $\mathcal{S}$ to $\mathcal{S}^{\mathbb{C}}$ by complex linearity. Now, if the interaction is "turned on" and "turned off" very slowly—i.e., if $\varepsilon$ is a very slowly varying function of time compared with the frequency $\sigma$—then $f$ will very nearly be purely positive frequency (see eq. (3.3.11)). In that case, $Ef$ also will be very nearly purely positive frequency, and we obtain

$$
K E f \approx E f, K E \bar {f} \approx 0\tag{3.3.14}
$$

Hence, writing

$$
\lambda = - K E f\tag{3.3.15}
$$

we find that in the case where the interaction is turned on and off sufficiently slowly, we have

$$
\phi_ {1} (f) \approx i a ^ {\dagger} (\lambda)\tag{3.3.16}
$$

(Note that our definition of $\lambda$ is such that $\| \lambda \|$ is proportional to $\varepsilon$.) Thus, combining eqs. (3.3.9), (3.3.10), and (3.3.16), we find that the final state is

$$
\begin{array}{r l} \left| \Psi_ {f} \right\rangle & = (I + a ^ {\dagger} (\lambda) A - a (\bar {\lambda}) A ^ {\dagger}) \left| \Psi_ {i} \right\rangle \\ & = \left| n _ {\psi} \right\rangle \left| x \right\rangle + \sqrt {n + 1} \left| | \lambda | | (A | x \rangle) \right| (n + 1) ^ {\prime} > \\ & \quad - \sqrt {n} (\lambda , \psi) (A ^ {\dagger} | x \rangle) (n - 1) _ {\psi} > \end{array}\tag{3.3.17}
$$

where

$$
| (n + 1) ^ {\prime} > \equiv (0, \dots , 0, \psi^ {(a _ {1}} \dots \psi^ {a _ {n}} \lambda^ {a _ {n + 1})} / | | \lambda | |, 0, \dots)\tag{3.3.18}
$$

Now consider the case where the quantum mechanical system initially is in its ground state, i.e. $|\mathfrak{X} > = |\mathfrak{X}_0 >$, so that $A|\mathfrak{X} > = 0$. Equation (3.3.17) shows that as a result of its interaction with the field, the two-level system may make a transition to its excited state. Furthermore, eq. (3.3.17) shows that—to lowest order in perturbation theory—this transition always is accompanied by a transition of the field from state $\ln_{\psi} >$ to state $I(n - 1)_{\psi} >$. The probability that this joint transition occurs is proportional to $n$.

Similarly, we find that if the quantum mechanical system initially is in its excited state $|\mathfrak{X}_1\rangle$, a transition to its ground state can occur. To lowest order, this transition always is accompanied by a transition of the field to the state $|(n + 1)'\rangle$, and, in the simple case in which $\lambda$ is proportional to $\psi$, the probability of making such a transition is proportional to $(n + 1)$.

A "particle language" can be usefully employed to describe the results summarized in the previous two paragraphs. We interpret any Fock space state with a nonzero component only in $\otimes_{s}^{\mathfrak{n}}\mathfrak{H}$ as corresponding to the presence of precisely n "particles" (or "quanta") of the field $\phi$. In particular, the initial state $\ln_{\psi}>$ we have chosen for the field is interpreted as describing n particles, each in state $\psi$. The transition $\ln_{\psi}>\left|\mathfrak{X}_{0}\right\rangle\rightarrow\left|(n-1)_{\psi}\right>\left|\mathfrak{X}_{1}\right\rangle$ then can be interpreted as corresponding to the "absorption of a particle". This fits in well with the fact that this transition probability is proportional to n. In a similar manner, the transition $\ln_{\psi}>\left|\mathfrak{X}_{1}\right\rangle\rightarrow\left|(n+1)\right'\left>\left|\mathfrak{X}_{0}\right\rangle$ can be interpreted as describing the emission of a particle in mode $\lambda/\| \lambda\|$.

Thus, the behavior of the quantum field interacting with the quantum mechanical system is modeled quite well by the following simple picture: One views the quantum field theory as actually being a theory of "particles", with the states of the field given the particle interpretation described above. One views the interactions of the field with the quantum mechanical system as enabling the quantum mechanical system to absorb or emit these particles—making appropriate energy conserving transitions of its state when it does so.

This naive particle interpretation of the theory does a remarkably good job of modeling the main features of the interactions of the quantum field with other systems. Note, however, that even in the context of the above model, there are some features which are not well described by the naive particle picture. In particular, as already noted, the probability of making a downward transition is proportional to  $(n+1)$ . The fact that this probability is nonvanishing even when n=0 is normally described in the particle interpretation by saying that the quantum mechanical system has the ability to "spontaneously" emit a particle. To explain the enhanced probability of making a downward transition when particles are initially present, one invents some new "intuition" and language; the term "stimulated emission" is used to describe this particular effect.

Probably the most misleading aspect of the particle viewpoint is the promotion of a naive view of the vacuum state as an entirely inert entity. The statement that "no particles are present" strongly suggests that the quantum field exerts no influence on other systems when it is in the vacuum state. The fact that it does is then further hidden by the use of terminology like the above-mentioned "spontaneous" emission. In fact, as our calculation explicitly demonstrates, it is the interaction of the quantum mechanical system with the quantum field occurring when the field initially is in its vacuum state which is entirely responsible for the phenomenon of "spontaneous" emission by the quantum mechanical system. The misleading picture of the vacuum state promoted by the particle interpretation is probably the greatest barrier which must be overcome in order to understand the Unruh effect (see chapter 5).

Nevertheless, the particle interpretation is quite useful for describing many phenomena in quantum field theory in flat space-time, and I shall freely make use of this language below. In particular, henceforth I shall refer to the Hilbert space $\mathfrak{H}$ occurring in the construction of the quantum field theory as the "one-particle Hilbert space". However, it always should be borne in mind that the notion of "particles"—while quite useful in certain contexts—plays no fundamental role in the formulation of quantum field theory. As we shall see in section 4.3 below, in a curved stationary spacetime, a similar particle interpretation of quantum field theory also can be given. In a curved spacetime which is asymptotically stationary in the past or future, a natural particle interpretation of states can be given in these asymptotic regions. However, in a general, curved spacetime, it does not appear that any natural notion of particles exists. Nevertheless, as we shall see explicitly in the next chapter, the lack of a useful particle interpretation of quantum field theory in a general curved spacetime does not prevent one from giving a completely satisfactory formulation of the theory.