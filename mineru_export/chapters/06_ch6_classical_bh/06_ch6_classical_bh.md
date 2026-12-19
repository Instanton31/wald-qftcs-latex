# 6 Classical Black Hole Thermodynamics

One of the most remarkable developments to take place in theoretical physics in the past few decades was the discovery of a close—and, undoubtedly, deep—relationship between laws of black hole physics and the ordinary laws of thermodynamics. In this chapter, we shall review the key aspects of this relationship within the context of classical general relativity. This will lay the foundation for our discussion, given in the next chapter, of the Hawking effect and its ramifications.

## 6.1 Classical Black Holes and the Area Theorem

In physical terms, a black hole is a region of spacetime where gravity is so strong that nothing—not even light—can escape. To define this notion more precisely, we must specify the region of spacetime to which possible "escape" is contemplated. We do so by restricting attention to spacetimes, (M,  $g_{ab}$ ), which are asymptotically flat—i.e., (M,  $g_{ab}$ ) becomes nearly Minkowskian "for all time" at "large distances" from some "central region"—and consider whether escape to this asymptotic region is possible. The precise notion of asymptotic flatness which is most useful for for formulating a definition of a black hole is that of "asymptotic flatness at null infinity": A spacetime, (M,  $g_{ab}$ ), is said to be asymptotically flat at null infinity if we can conformally map it into another spacetime ( $\tilde{M}$ ,  $\tilde{g}_{ab}$ ) such that the image of M has null boundaries,  $j^{+}$ and  $j^{-}$ , satisfying certain properties. The details of this definition can be found, e.g., in Wald (1984a). However, these details do not play a critical role in the discussion below, so the reader who is unfamiliar with this notion may substitute the vague phrase "asymptotically large distances at asymptotically late times" for " $j^{+}$ ."

Consider, now, the family of all observers in the physical spacetime (M,  $g_{ab}$ ) which escape to arbitrarily large distances at late times, i.e., more precisely, consider the collection of all time-like curves in M which have endpoints on  $1^{+}$ in  $\tilde{M}$ . If the past of these observers is not the entire spacetime, then a black hole is said to be present. This black hole, 13, is comprised by all events in M which do not lie in the chronological past of of these observers; equivalently, we have

$$
\mathfrak {B} = \mathrm{M} - \mathrm{I} ^ {- (\mathfrak {J} ^ {+})}\tag{6.1.1}
$$

i.e., $\mathfrak{B}$ is the complement (in M) of the past (in $\tilde{\mathsf{M}}$) of $\mathfrak{J}^{+}$. The boundary of $\mathfrak{B}$ in M is called the (future) event horizon of the black hole. Equivalently, the event horizon is the boundary (within M) of the past (in $\tilde{\mathsf{M}}$) of $\mathfrak{J}^{+}$.

The notion of the event horizon of a black hole may be viewed as a specialization of the notion of the horizon associated with any observer or family of observers. Let  $(M, g_{ab})$  be an arbitrary space-time which is time oriented, i.e., a continuous choice of "future" vs. "past" on each lightcone can be (and has been) made. Let  $\gamma$  be an inex-tendible timelike curve, i.e.,  $\gamma$  represents the world line of an observer in  $(M, g_{ab})$ . We define the future horizon,  $h^{+}$ , of  $\gamma$  to be the boundary,  $I^{-}(\gamma)$ , of the chronological past,  $I^{-}(\gamma)$ , of  $\gamma$ . The past horizon,  $h^{-}$ , of  $\gamma$  is defined similarly. The definitions of  $h^{+}$ and  $h^{-}$ can be straightforwardly extended to families of observers: For a family of timelike curves  $\{\gamma_{\alpha}\}$ ,  $h^{+}$ is defined to be the boundary of the past of the union of the  $\gamma_{\alpha}$ .

Note that the notion of the future or past horizon of an observer or family of observers is entirely independent of the notion of a Killing horizon introduced in section 5.2 above. However, there are some important relationships between these logically distinct notions: First, in any spacetime with a bifurcate Killing horizon, let $\{\gamma_{\alpha}\}$ denote the family of Killing orbits in region I (see eq. (5.3.1a)) which are timelike. Then the future horizon, $h^{+}$, of these observers includes (and possibly coincides with) $h_{A}$, and the past horizon, $h^{-}$, includes $h_{B}$. In particular, in Minkowski spacetime, the family $\{\gamma_{\alpha}\}$ is comprised by uniformly accelerating observers. In this case, the future and past horizons, $h^{+}$ and $h^{-}$, of any one of these observers coincide with the portions, $h_{A}$ and $h_{B}$, respectively, of the bifurcate Killing horizon shown in fig. 5.1 above. A second important relationship between the notions of future and past horizons and Killing horizons was already mentioned in section 5.2 and will be discussed further in the next section: The event horizon of a stationary black hole must be a Killing horizon.

Some crucial properties of  $h^{+}$  follow directly from its defini-

tion. We summarize them in the following theorem:

Theorem 6.1.1 : The future horizon, $h^{+}$, of any observer or family of observers, is a $(C^{0})$ three-dimensional, achronal submanifold. Each $p \in h^{+}$ lies on a future inextendible null geodesic segment, $\alpha$, which is contained entirely in $h^{+}$. Furthermore, the convergence (defined below) of these null geodesics generating $h^{+}$ cannot become infinite at any point on $h^{+}$.

The first two of these properties of $h^+$ are direct consequences of standard theorems on causal structure (see, e.g., theorems 8.1.3 and 8.1.6 of Wald (1984a)). The possibility—left open by these theorems—that $\alpha$ could have a future endpoint on $\gamma$ rather than be inex-tendible, is ruled out by the fact that $\gamma \subset I^{-}(\gamma)$. The last property of theorem 6.1.1 follows from the fact that the existence of a point $q \in h^+$ at which the convergence of the null generators is infinite would violate the achronality of $h^+$ (see theorem 9.3.10 of Wald (1984a) and the related discussion).

The definition we have just given of a black hole permits the occurrence of "naked singularities", i.e., singularities which form outside of the event horizon and thereby could be visible to—and have influence upon—observers at large distances from the black hole. If naked singularities could be present, very little could be said about the event horizon of a black hole beyond the general results contained in theorem 6.1.1. However, it is widely believed that no such naked singularities will occur in a physically realistic gravitational collapse. As we shall see shortly, if this is the case, then some key additional properties—in particular, the area theorem—will be satisfied by an event horizon.

The conjecture that "no naked singularities occur" is known as the "cosmic censor hypothesis", and can be formulated in a relatively precise manner as follows:

Cosmic Censor Hypothesis: Consider asymptotically flat initial data on a spacelike hypersurface (with compact "interior region") for a solution of Einstein's equation with "suitable" matter. Then the maximal Cauchy development of these data (i.e., the "largest" space-time uniquely determined by these data and Einstein's equation) "almost always" is asymptotically flat at null infinity (with the generators of $9+$ being complete).

The terms "suitable" and "almost always" appearing in this formulation of the cosmic censor hypothesis require some further explanation. Two obvious necessary conditions on matter for it to be "suitable" are that it be governed by deterministic (i.e., hyperbolic) differential equations and that it have locally positive energy density (more precisely, that its stress-energy tensor obey the dominant energy condition). However, perfect fluids with certain equations of state (such as "dust") obey both of these conditions, and yet are known to yield solutions with naked singularities. The naked singularities occurring in these solutions are generally viewed as resulting from the fluid matter not being a "suitable" model for the fundamental matter fields occurring in nature, rather than as an indication of the failure of cosmic censorship. A possible additional requirement on matter fields for them to be "suitable" is that when their differential equations are evolved on a fixed, nonsingular, globally hyperbolic spacetime (such as Minkowski spacetime), one always obtains globally nonsingular solutions. Consequently, any singularities occurring in the Einstein-matter system necessarily would be attributable to gravitational effects. The types of perfect fluid matter which are known to yield examples with naked singularites do not satisfy this additional requirement.

The "almost always" condition was inserted in the above formulation because it would not be fatal to the physical content of the conjecture if some counterexamples exist, provided that the initial data required for these counterexamples is so special (i.e., a "set of measure zero") that it would be physically impossible to achieve. Indeed, the types of fluid counterexamples mentioned above may be of this character, so even if one wished to include fluids as "suitable" matter, it is possible that no physically achievable counterexamples could be constructed with fluids. The examples of spherically symmetric Einstein-scalar-field solutions with naked singularities recently found by Christodoulou (1994) are known to be of a "non-generic" character.

In the more than twenty years since the cosmic censor conjecture was first posed, little progress has been made toward obtaining a direct, general proof of it. However, most (but not all) researchers have been convinced of its validity by some partial results, the failure of some proposed counterexamples, and the remarkable consistency of the picture of gravitational collapse to which it leads. A good example of this internal consistency can be found in our discussion of the "first law" given in section 6.2 below. Further discussion of the evidence both for and against the validity of the cosmic censor hypothesis can be found in Wald (1993b).

Let (M,  $g_{ab}$ ) be an asymptotically flat solution of Einstein's equation with "suitable" matter, which contains an asymptotically flat slice  $\Sigma$  with compact "interior region", and is such that M contains the maximal Cauchy development of data on  $\Sigma$ . Then, if the cosmic censor hypothesis is valid, generically, M will be asymptotically flat at  $J^{+}$, and the domain of dependence,  $D(\Sigma)$, of  $\Sigma$  in M (see eq. (4.1.3)) will include all events to the future of  $\Sigma$  which are "visible" from infinity i.e., it will include  $I^{+}(\Sigma)\cap I^{-}(\mathfrak{J}^{+})$. This means that, generically, phenomena in the entire region exterior to any black hole, B, that may form is "predictable" from  $\Sigma$  in the sense of theorem 4.1.2. It does not follow (even if the above formulation of cosmic censorship holds) that any events in B itself need be contained in  $D(\Sigma)$. However, the requirement that the event horizon,  $h^{+}$, of B be contained in  $D(\Sigma)$  would involve only a modest strengthening of the above formulation of the cosmic censor hypothesis. If, in addition to  $[I^{+}(\Sigma)\cap I^{-}(\mathfrak{J}^{+})]\subset D(\Sigma)$, we have  $h^{+}\subset D(\Sigma)$, then B is said to be predictable. In other words, an asymptotically flat spacetime (M,  $g_{ab}$ ) is said to contain a predictable black hole if there exists a globally hyperbolic region  $O\subset M$  which contains both the region exterior to the black hole and the event horizon of the black hole.

The area theorem holds for the event horizon of a predictable black hole. In order to prove it, we need to develop some simple properties of a family of null geodesics which generate a null hypersurface, $\mathfrak{N}$, such as an event horizon. Let $\lambda$ denote an affine parametrization of the null geodesic generators of $\mathfrak{N}$, and let $k^a$ denote their tangents with respect to this parametrization. Let $\alpha$ be a null geodesic generator of $\mathfrak{N}$, and let $p \in \alpha$. The expansion, $\theta$, of the null geodesic generators of $\mathfrak{N}$ at a point $p$ is defined by $\theta = \nabla_a k^a$. Equivalently, consider an infinitesimal cross-sectional area element of area A at $p$ and carry this area element (i.e., Lie transport it) along the null geodesic generators of $\mathfrak{N}$. Then $\theta$ is given by

$$
\theta = \frac {1}{A} \frac {d A}{d \lambda}\tag{6.1.2}
$$

i.e.,  $\theta$  measures the local rate of change of cross-sectional area as one moves up the geodesics.

The geodesic deviation equation governs the rate of change of $\theta$. Using it, we obtain the Raychauduri equation (see, e.g., Wald (1984a)),

$$
\frac {\mathrm{d} \theta}{\mathrm{d} \lambda} = - \frac {1}{2} \theta^ {2} - \sigma_ {a b} \sigma^ {a b} - R _ {a b} k ^ {a} k ^ {b}\tag{6.1.3}
$$

where $\sigma_{ab}$ denotes the shear of the geodesics and $R_{ab}$ is the Ricci curvature of the spacetime. Now, if Einstein's equation holds with the stress-energy tensor $T_{ab}$ satisfying the null energy condition $T_{ab} k^{ak^b} \geq 0$, we obtain $R_{ab} k^{ak^b} \geq 0$ and, hence,

$$
\frac {d \theta}{d \lambda} \leq - \frac {1}{2} \theta^ {2}\tag{6.1.4}
$$

from which it immediately follows that

$$
\theta^ {- 1} (\lambda) \geq \theta_ {0} ^ {- 1} + \frac {1}{2} \lambda\tag{6.1.5}
$$

where $\theta_0$ denotes the initial value of $\theta$. Thus, if $\theta_0 < 0$ (i.e., the geodesics initially are converging) we find that $\theta(\lambda_1) = -\infty$ (i.e., the convergence is infinite) at some $\lambda_1 \leq 2 / |\theta_0|$ provided, of course, that the geodesic $\alpha$ can be extended that far.

The machinery now is in place to state and prove the area theorem:

Theorem 6.1.2 (Area theorem): For a predictable black hole satisfying $R_{ab}k^ak^b \geq 0$ for all null $k^a$, the surface area of the future event horizon, $h^+$, never decreases with time.

Proof : We show, first, that we have $\theta \geq 0$ everywhere on the event horizon $h^{+}$ of a predictable black hole, $\mathfrak{B}$. If the null generators of the horizon were assumed to be geodesically complete (as in the original proof of Hawking (1971)), this conclusion actually would follow immediately from the above result together with the fact that, by theorem 6.1.1 above, we cannot have $\theta = -\infty$ at any point of $h^{+}$. However, for a predictable black hole, it is not necessary to assume completeness of the generators of $h^{+}$ (Hawking and Ellis 1973): If $\theta < 0$ at $p \in h^{+}$, we could deform a two-dimensional cross-section, S, of the horizon outward in a small neighborhood of p, keeping the expansion of the orthogonal null geodesics negative. Let S' denote this deformed cross-section. Then $\mathfrak{I}^{+}\cap\mathrm{I}^{+}(\mathrm{S}^{\prime})$ is nonempty, and global hyperbolicity implies that any point $q\in\mathfrak{I}^{+}\cap\dot{\mathrm{I}}^{+}(\mathrm{S}^{\prime})$ must be connected to $\mathrm{S}^{\prime}$ by a null geodesic, $\alpha$, which lies in $\dot{\mathrm{I}}^{+}(\mathrm{S}^{\prime})$ (see theorem 8.3.11 of Wald (1984a)). Furthermore, $\alpha$ is orthogonal to $\mathrm{S}^{\prime}$ and is future complete, so that $\theta=-\infty$ at some point of $\alpha$ for the congruence of null geodesics orthogonal to $\mathrm{S}^{\prime}$. Application of theorem 6.1.1 to the "deformed horizon"—i.e., the horizon associated with the family of observers who have endpoints on $\mathfrak{I}^{+}\cap\dot{\mathrm{I}}^{+}(\mathrm{S}^{\prime})$—then yields a contradiction. Note that this argument requires global hyperbolicity of only the region exterior to the black hole. Note also that the same argument shows that if the region exterior to a black hole is globally hyperbolic, then any trapped surface must be entirely contained within the black hole. (Here, a trapped surface is a compact, two-dimensional, spacelike submanifold having the property that both sets of orthogonal null geodesics (i.e., "ingoing" and "outgoing") have negative expansion, $\theta<0$.)

Since $\theta \geq 0$, the cross-sectional area of the horizon locally increases as one moves up the generators of $h^{+}$. By theorem 6.1.1, these generators cannot leave $h^{+}$ (although new generators can join $h^{+}$). Nevertheless, one has to worry about the possibility that these null geodesic generators might not reach a sufficiently late time slice $\Sigma$ (e.g., they might terminate on a singularity on the horizon), thus causing the area of $h^{+} \cap \Sigma$ to be smaller than the initial area. However, this possibility cannot occur for a predictable black hole, wherein the event horizon as well as the exterior region is contained in a globally hyperbolic region, $\mathfrak{O}$, of M. Namely, if $\Sigma$ is a Cauchy surface for this region, then by a standard theorem (see theorem 8.3.7 of Wald (1984a)) every null geodesic in $\mathfrak{O}$ must intersect $\Sigma$. Thus, if $\Sigma_{1}$ and $\Sigma_{2}$ are Cauchy surfaces with $\Sigma_{2} \subset I^{+}(\Sigma_{1})$, every generator of $h^{+}$ at $\Sigma_{1}$ must reach $\Sigma_{2}$. Thus the area of $h^{+} \cap \Sigma_{2}$ must be at least as large as the area of $h^{+} \cap \Sigma_{1}$, as we desired to show. $\square$

## 6.2 The Laws of Black Hole Mechanics

The statement of the area theorem bears a superficial resemblance to the statement of the second law of thermodynamics in that both results assert that a certain quantity never decreases with time. In this section, we shall show that other laws of black hole mechanics bear a striking mathematical similarity to the laws of thermodynamics.

We begin by recalling the following result due to Hawking (see proposition 9.3.6 of Hawking and Ellis (1973): Let $(M, g_{ab})$ be an asymptotically flat spacetime which is stationary, i.e., there exists a one-parameter group of isometries whose Killing field $\xi^{a}$ is time-like near infinity. Suppose, further, that $(M, g_{ab})$ is a solution of Einstein's equation with matter satisfying suitable hyperbolic equations, and that the metric and matter fields are analytic. (Analyticity of the metric and matter fields in the region where $\xi^{a}$ is timelike follows as a consequence of the ellipticity of the stationary field equations, but it is an additional assumption elsewhere.) Then the event horizon, $h^{+}$, of any black hole, $\mathfrak{B}$, in $(M, g_{ab})$ is a Killing horizon, i.e., there exists a Killing field $\chi^{a}$ (not necessarily coinciding with $\xi^{a}$) which is normal to $h^{+}$.

Since $h^{+}$ must be invariant (i.e., mapped into itself) under the stationary isometries, it is obvious that the stationary Killing field $\xi^{a}$ must be tangent to $h^{+}$. The above result states that if $\xi^{a}$ fails to be normal to $h^{+}$, then there exists an additional Killing field, $\chi^{a}$, which is. Furthermore, in this case where $\chi^{a} \neq \xi^{a}$, it can be shown that a linear combination, $\varphi^{a}$, of these two Killing fields, can be chosen so that the orbits of $\varphi^{a}$ are closed. Thus, if $\chi^{a} \neq \xi^{a}$, then (M, g\_{ab}) is axisymmetric as well as stationary. For a stationary black hole, we define the angular velocity of the horizon, $\Omega$, by,

$$
\chi^ {a} = \xi^ {a} + \Omega \varphi^ {a}\tag{6.2.1}
$$

where $\varphi^{\mathrm{a}}$ is normalized by requiring that the closed orbits have period $2\pi$, and $\xi^{\mathrm{a}}$ is normalized by requiring $\xi^{\mathrm{a}}\xi_{\mathrm{a}} \to -1$ at infinity.

The above result does not put any restriction on the type of Killing horizon that may occur, e.g., it does not imply that the event horizon of a stationary black hole must comprise a portion of a bifurcate Killing horizon (see section 5.2). However, it can be shown by a rather lengthy calculation (Bardeen et al. 1973) that if Einstein's equation holds with matter satisfying the dominant energy condition, then the surface gravity, $\kappa$, (defined by eq. (5.2.4) above) of any (connected) Killing horizon, $h$, must be constant over the horizon. However, if $\kappa$ is constant and nonzero over $h$, then it can be shown (Racz and Wald 1992) that one always can locally extend, if necessary, a neighborhood of $h$ so that $h$ comprises a portion of a bifurcate Killing horizon (although existence of a global extension with this property was not proven). This indicates that the only physically relevant types of Killing horizons—i.e., the only Killing horizons that occur in solutions of Einstein's equation with matter satisfying the dominant energy condition—are bifurcate Killing horizons and "degenerate horizons" (defined as those for which $\kappa = 0$). In particular, except in the degenerate case, the event horizon, $h^{+}$, of a stationary black hole should always correspond to the portion, $h_{A}$, of a bifurcate Killing horizon. This is indeed the case for all the known black hole solutions. In particular, the charged Kerr solutions with $Q^{2} + (J/M)^{2} \leq M^{2}$ comprise all the known stationary black hole solutions of the Einstein-Maxwell equations. The horizons of the charged Kerr black holes with $Q^{2} + (J/M)^{2} < M^{2}$ correspond to the bifurcate case (and have been proven to be the only solutions with $\kappa \neq 0$), whereas the horizons of the "extreme" charged Kerr black holes satisfying $Q^{2} + (J/M)^{2} = M^{2}$ correspond to the degenerate case.

We turn, now to the derivation of the "first law" of black hole mechanics. Actually, there are two logically independent versions of this law, which I will refer to as the "physical process version" and the "equilibrium state version."

For the "physical process version," we start with a stationary black hole and alter it by some (infinitesimal) physical process. We assume that the black hole is not destroyed by this process and that it "settles down" to a new stationary final state. We then relate its change in area to the changes in the other parameters describing the black hole.

For simplicity, we treat the case of a vacuum black hole which is altered by dumping in a small amount of matter represented by stress energy $\Delta T_{\mathrm{ab}}$. Then, to first order in $\Delta T_{\mathrm{ab}}$, we can neglect the change in the black hole geometry when computing the resulting changes in mass, $\Delta M$, and angular momentum, $\Delta J$, of the black hole. Thus, we obtain

$$
\Delta M = \int_ {0} ^ {\infty} d V \int d ^ {2} S \Delta T _ {a b} \xi^ {a} k ^ {b}\tag{6.2.2}
$$

$$
\Delta J = - \int_ {0} ^ {\infty} d V \int d ^ {2} S \Delta T _ {a b} \varphi^ {a} k ^ {b}\tag{6.2.3}
$$

where we have chosen to parametrize the null geodesics (with tangent  $k^{a}$ ) on the horizon by affine parameter, V, and the second integral in these expressions is over the cross-section, S, of the horizon corresponding to the "time" V. [Note that the product  $k^{b}dV$  is parametrization-independent. Note also that the range of integration from 0 to $\infty$ for V corresponds to the range $-\infty$ to $+\infty$ of Killing parameter v (see eq. (5.2.10)).] On the other hand, the change in area is governed by the Raychaudhuri equation (6.1.3) applied to the exact horizon. To first order in $\Delta T_{ab}$, the quadratic terms $\theta^2$ and $\sigma_{ab} \sigma^{ab}$ can be neglected. Hence, using Einstein's equation, we obtain,

$$
\frac {\mathrm{d} \theta}{\mathrm{dV}} = - 8 \pi \Delta T _ {a b} k ^ {a} k ^ {b}\tag{6.2.4}
$$

When integrating the right side of this equation over the horizon, the change in the black hole geometry may be neglected. Thus, on the right side of eq. (6.2.4), we may substitute for  $k^{a}$

$$
\begin{array}{r l} k ^ {a} & = (\partial / \partial V) ^ {a} = \frac {1}{\kappa V} (\partial / \partial v) ^ {a} = \frac {1}{\kappa V} \chi^ {a} \\ & = \frac {1}{\kappa V} (\xi^ {a} + \Omega \varphi^ {a}) \end{array}\tag{6.2.5}
$$

Hence, multiplying both sides of eq. (6.2.4) by κV and integrating over the horizon, we obtain (Hawking and Hartle 1972)

$$
\begin{array}{r l} \kappa \int_ {0} ^ {\infty} d V \int d ^ {2} S V \frac {d \theta}{d V} & = - 8 \pi \int_ {0} ^ {\infty} d V \int d ^ {2} S \Delta T _ {a b} (\xi^ {a} + \Omega \varphi^ {a}) k ^ {b} \\ & = - 8 \pi (\Delta M - \Omega \Delta J) \end{array}\tag{6.2.6}
$$

The left side of this equation can be evaluated by integration by parts,

$$
\int \mathrm{d} ^ {2} S \left(\int_ {0} ^ {\infty} V \frac {\mathrm{d} \theta}{\mathrm{d} V} \mathrm{d} V\right) = \int \mathrm{d} ^ {2} S (\theta V) \mid_ {0} ^ {\infty} - \int \mathrm{d} ^ {2} S \int_ {0} ^ {\infty} \theta \mathrm{d} V\tag{6.2.7}
$$

By eq. (6.1.2), the second term on the right side is just minus the change in area of the black hole. On the other hand, the first term vanishes since $V = 0$ at the lower limit and $\theta$ must vanish faster than $1/V$ as $V \to \infty$ if the black hole settles down to a stationary final state with finite area. Thus, we obtain

$$
\kappa \Delta A = 8 \pi (\Delta M - \Omega \Delta J)\tag{6.2.8}
$$

which is the desired "physical process" version of the first law. Note that eq. (6.2.8) together with the equality of the second and third terms in eq. (6.2.6) shows that $\Delta A \geq 0$ provided that $\Delta T_{ab} k^{a}k^{b} \geq 0$, in accordance with the area theorem.

The "equilibrium state" version of the first law simply compares the areas of two infinitesimally nearby stationary black hole solutions to Einstein's equation. The original derivation that eq.(6.2.8) holds for nearby stationary solutions involved a rather lengthy calculation (Bardeen et al. 1973). However, it turns out that eq. (6.2.8) can be derived in a very simple, direct, and general manner from the Hamiltonian or Lagrangian formulations of general relativity (Sudarsky and Wald 1992, Wald 1993a,c, Iyer and Wald 1994). We now shall outline the derivation of the equilibrium state version of the first law for general relativity using the Hamiltonian formulation, and then shall briefly sketch how the first law may be derived for an arbitrary diffeomorphism invariant theory of gravity obtained from a Lagrangian.

It is well known that general relativity can be given a Hamiltonian formulation (see e.g., Appendix E of Wald (1984a)). A point in the phase space of general relativity corresponds to the specification of the fields $(h_{ij},\pi^{ij})$ on a three dimensional manifold $\Sigma$. Here $h_{ij}$ is a Riemannian metric on $\Sigma$ and its canonically conjugate momentum is $(1 / 16\pi)\pi^{ij}$ where $\pi^{ij}$ is related to the extrinsic curvature, $K_{ij}$, of $\Sigma$ in the spacetime obtained by evolving this initial data by

$$
\pi^ {i j} = \sqrt {h} (K ^ {i j} - h ^ {i j} K)\tag{6.2.9}
$$

(The letters "i,j,k,..." are used here for "spatial indices", i.e., abstract indices of tensors on $\Sigma$; as elsewhere in this book, the letters "a,b,c,..." are used for "spacetime indices", i.e., abstract indices of tensors on M.) As also is well known, constraints are present in general relativity. In the vacuum case, the allowed initial data are restricted to the constraint submanifold in phase space defined by the vanishing at each point $x \in \Sigma$ of the quantities,

$$
0 = \mathfrak {G} _ {0} = \frac {1}{1 6 \pi} \sqrt {h} \left\{- (3) R + \frac {1}{h} \left[ \pi^ {i j} \pi_ {i j} - \frac {1}{2} \pi^ {2} \right] \right\}\tag{6.2.10}
$$

$$
0 = \mathfrak {C} _ {i} = - \frac {1}{8 \pi} \sqrt {h} D _ {j} \left(\pi_ {i} ^ {j} / \sqrt {h}\right)\tag{6.2.11}
$$

where $D_{i}$ denotes the derivative operator on $\Sigma$ compatible with $h_{ij}$ and (3)R denotes the scalar curvature of $h_{ij}$.

The ADM Hamiltonian, H, for general relativity has the "pure constraint" form,

$$
\mathrm{H} = \int_ {\Sigma} \mathrm{NaC} _ {\mathrm{a}}\tag{6.2.12}
$$

where  $N^{a}$  is to be viewed as a nondynamical variable, which may be prescribed arbitrarily. In the spacetime obtained by solving Hamilton's equations,  $N^{a}$  has the interpretation of being the time evolution vector field, i.e., its projection normal to  $\Sigma$  yields the lapse function, N, and its projection into  $\Sigma$  yields the shift vector,  $N^{i}$ . This "pure constraint" form of H is not special to the vacuum Einstein equations; any diffeomorphism invariant theory which can be given a Hamiltonian formulation always has a Hamiltonian of this general form (see the Appendix of Lee and Wald (1990) and Iyer and Wald (1994)).

Now, let  $(h_{ij}, \pi^{ij})$  be any initial data satisfying the constraints (6.2.10)-(6.2.11). Choose any time evolution vector field  $N^{a}$  on  $\Sigma$ . Let  $(\delta h_{ij}, \delta\pi^{ij})$  be an arbitrary perturbation of these data (not necessarily satisfying the linearized constraints). Then the variation of eq. (6.2.12) yields an equation of the form

$$
\delta H = \int_ {\Sigma} \left[ \wp^ {i j} \delta h _ {i j} + q _ {i j} \delta \pi^ {i j} \right] +" \text {surface terms}"\tag{6.2.13}
$$

where the "surface terms" arise from the integrations by parts needed to remove the spatial derivatives from $\delta h_{ij}$ and $\delta \pi^{ij}$. The statement that $H$ is a Hamiltonian for general relativity means precisely that the coefficient, $\mathfrak{P}^{ij}$, of $\delta h_{ij}$ equals minus the "time derivative" (i.e., the Lie derivative with respect to $N^a$) of the canonical momentum $(1/16\pi)\pi^{ij}$ in the solution to Einstein's equations arising from the initial data $(h_{ij}, \pi^{ij})$, and that the coefficient, $16\pi q_{ij}$, of $(1/16\pi)\delta \pi^{ij}$ equals the time derivative of $h_{ab}$. Explicit formulas for $\mathfrak{P}^{ij}$ and $q_{ij}$ can be found, e.g., in Appendix E of Wald (1984a).

Now, consider a stationary black hole with bifurcate Killing horizon. Choose an asymptotically flat hypersurface, $\Sigma$, which intersects the bifurcation surface, $\sigma$, of the horizon, and let $(h_{ij}, \pi^{ij})$ be the initial data which are induced on $\Sigma$. Choose the Killing field $\chi^a$, eq. (6.2.1), which is normal to the horizon (and thus vanishes at $\sigma$) as the time evolution vector field, $N^a$. Let $(\delta h_{ij}, \delta \pi^{ij})$ be any smooth perturbation of these data which is asymptotically flat and satisfies the linearized constraints (i.e., $\delta\mathfrak{C}_{\mathrm{a}} = 0$). Then it follows immediately from eq. (6.2.12) that for this perturbation, we have $\delta H = 0$. On the other hand, the fact that $\chi^{\mathrm{a}}$ is a Killing field of the background solution implies that $\mathcal{P}^{ij} = \mathcal{Q}_{ij} = 0$. Consequently, eq. (6.2.13) yields the result that

$$
" \text {surface terms}" = 0\tag{6.2.14}
$$

These surface terms are readily evaluated. Since  $N^{a} = \chi^{a}$  approaches a linear combination of a time translation and rotation at infinity (see eq. (6.2.1)), the surface term from infinity is directly related to the changes,  $\Delta M$  and  $\Delta J$ , in the mass and angular momentum ("as measured at infinity") produced by the perturbation ( $\delta h_{ij}, \delta\pi^{ij}$ ). On the other hand, the surface term from  $\sigma$  is readily evaluated to be proportional to  $\kappa$  times the change,  $\Delta A$ , in the area of  $\sigma$  produced by the perturbation (see Sudarsky and Wald (1992)). Consequently, eq. (6.2.14) takes the explicit form

$$
\frac {1}{8 \pi} \kappa \Delta \mathsf {A} = \Delta \mathsf {M} - \Omega \Delta \mathsf {J}\tag{6.2.15}
$$

which is our desired "equilibrium state" version of the first law. Note that our derivation shows that eq. (6.2.15) actually holds for any (nonsingular, asymptotically flat) perturbation satisfying the constraints, i.e., the perturbation may be nonstationary. Note also that this derivation admits a straight-forward generalization to the case where matter fields are present, provided only that the combined Einstein-matter system can be given a Hamiltonian formulation (see Sudarsky and Wald (1992) for the case of the Einstein-Yang-Mills system).

Indeed, much more generally, the basic form of eq. (6.2.15) can be shown to hold in an arbitrary diffeomorphism invariant theory of gravity (with arbitrary matter fields) derived from a Lagrangian (Wald 1993c, Iyer and Wald 1994). In this approach, one starts from a Lagrangian of the general form

$$
L = L (g _ {a b}, R _ {a b c d}, \nabla_ {e} R _ {a b c d}, \dots ; \psi , \nabla_ {a} \psi , \dots)\tag{6.2.16}
$$

in an n-dimensional spacetime, where  $\psi$  denotes the collection of matter fields present in the theory. For each vector field  $N^{a}$  on spacetime, one defines a Noether current, (most conveniently viewed as an (n-1)-form, j) associated with the local symmetry corresponding to the infinitesimal diffeomorphism generated by  $N^{a}$ . When the equations of motion hold, the Noether current can be derived from a potential, i.e., we have j = dQ for an (n-2)-form, Q, referred to as the Noether charge. Integration over the hypersurface  $\Sigma$  of the preceding paragraph of a general identity involving the variation of the Noether current then yields an equation of the general form (6.2.15), with the left side replaced by the variation,  $\Delta\int_{\sigma}Q$ , of the Noether charge associated the Killing field  $\chi^{a}$  integrated over the bifurcation surface  $\sigma$  (Wald, 1993c). Further analysis (Iyer and Wald 1994) shows that

$$
\Delta \int_ {\sigma} \mathbf {Q} = \frac {\kappa}{2 \pi} \Delta S\tag{6.2.17}
$$

where S is given by

$$
S = - 2 \pi \int_ {\sigma} E ^ {a b c d} n _ {a b} n _ {c d}\tag{6.2.18}
$$

where  $n_{ab}$  denotes the binormal to  $\sigma$ , and  $E^{abcd}$  is simply the functional derivative of L with respect to  $R_{abcd}$  holding  $g_{ab}$  (and  $\nabla_{a}$ ) fixed,

$$
E ^ {a b c d} \equiv \frac {\delta L}{\delta R _ {a b c d}}\tag{6.2.19}
$$

i.e.,  $E^{abcd} = 0$  would be the Euler-Lagrange equation of motion for  $R_{abcd}$  if one pretended that it were a dynamical field, independent of the metric, in the Lagrangian (6.2.16). Thus, for example, in the case of vacuum general relativity, we have

$$
L = \frac {1}{1 6 \pi} R = \frac {1}{1 6 \pi} g ^ {a c} g ^ {b d} R _ {a b c d}\tag{6.2.20}
$$

so we simply obtain

$$
E ^ {a b c d} = \frac {1}{1 6 \pi} g ^ {a c} g ^ {b d}\tag{6.2.21}
$$

and

$$
\begin{array}{r l} S & = - 2 \pi \int_ {\sigma} \frac {1}{1 6 \pi} g ^ {a c} g ^ {b d} n _ {a b} n _ {c d} \\ & = - \frac {1}{8} \int_ {\sigma} n ^ {a b} n _ {a b} = \frac {1}{4} A \end{array}\tag{6.2.22}
$$

Hence, we recover eq. (6.2.15). However, this derivation shows that eq. (6.2.15) continues to hold in an arbitrary diffeomorphism invariant theory provided that we replace the quantity A/4 by the local, geometrical quantity (6.2.18).

We remark that comparison of eqs. (6.2.8) and (6.2.15) shows that the differences in mass, angular momentum, and area of two nearby stationary black hole solutions satisfy precisely the relationship required by the "physical process" argument given above. If the "physical process" and "equilibrium state" versions of the first law disagreed, it would establish an inconsistency in the assumptions that went into the derivation of the "physical process" version, particularly the assumptions that the black hole is not destroyed by the process of throwing matter into it and that it "settles down" to a stationary final state. The fact that the two versions of the first law do agree is correspondingly strong support for the consistency of the idea that gravitational collapse always results in a pre-dictable black hole.

We are now in a position to describe the remarkable mathematical analogy between the ordinary laws of thermodynamics and certain laws (derived above) satisfied by black holes in classical general relativity. First we explain the framework of this analogy. We view a black hole as being analogous to an ordinary dynamical system with many degrees of freedom. Now, for a general, non-equilibrium state of an ordinary dynamical system, we must use the detailed, "microscopic" structure of the system to describe its state, and we must use the full "microscopic" dynamical laws to determine its time evolution. Similarly, for a general, nonstationary black hole, we must use the detailed initial data of general relativity to describe its state and the full Einstein equation to determine its time evolution. However, states of thermal equilibrium of an ordinary dynamical system can be characterized by a very small number of "state parameters" such as total energy, E, and volume, V. Similarly, stationary black hole states also can be characterized by a very small number of parameters. Indeed, it is known that in the electrovac case, the mass, M, angular momentum, J, and electric and magnetic charges,  $Q_{E}$  and  $Q_{M}$ , characterize a stationary black hole (see Wald (1984a) for a summary of the black hole uniqueness theorems). For thermal equilibrium states, one can define additional quantities such as temperature, T, and pressure, P. Similarly, for a stationary black hole—where the event horizon is a Killing horizon— we can define  $\kappa$  and  $\Omega$  as described above. Finally, there is an additional thermodynamic quantity, the total entropy, S, which also can be defined for nonequilibrium states. Similarly, the surface area, A, of the event horizon also is defined for nonstationary black holes.

The above analogy in the framework of black hole physics and the thermodynamics of ordinary dynamical systems is not particularly striking by itself. What is quite striking, however, is the analogy between the area theorem 6.1.2 and the ordinary second law of thermodynamics, which states that the total entropy, S, never decreases with time. Now, it might appear that the nature of the area theorem and the ordinary second law could hardly be more different: The area theorem is a rigorous theorem in differential geometry applicable to predictable black holes satisfying  $R_{ab}k^{akb} \geq 0$ . The time asymmetry in the area theorem arises from the fact one is dealing with a future horizon,  $h^{+}$ , rather than a past horizon. On the other hand, the ordinary second law is not believed to be a rigorous law but rather one which holds with (overwhelmingly) high probability. The time asymmetry of this law arises from a choice of (highly improbable) initial state. Nevertheless, there are very few laws of physics which involve time asymmetric behavior of a quantity—allowing it to increase with time but not decrease—so the analogy between these laws should not be dismissed.

The analogy between laws of black hole physics and thermodynamics is strongly reinforced when one compares eq. (6.2.15) (or, equivalently, eq. (6.2.8)) with the ordinary first law of thermodynamics:

$$
T \Delta S = \Delta E + P \Delta V\tag{6.2.23}
$$

(It is worth noting that for a given thermodynamic system, one typically obtains both a "physical process" and "equilibrium state" version of this ordinary first law, although one commonly does not emphasize the fact that the consistency of these two versions supports the conjecture that all physically realistic initial states of the dynamical system asymptotically approach a thermal equilibrium state.) The term "-ΩΔJ" in eq. (6.2.15) is closely analogous to the "work term" PΔV in eq. (6.2.23). Indeed, if one considers a rotating body in ordinary thermodynamics, one obtains precisely such a "-ΩΔJ" term in the ordinary first law. Thus, eqs. (6.2.15) and (6.2.23)

have remarkably similar characters.

The analogy is further strengthened by consideration of the "zeroth law" which, in ordinary thermodynamics, states that for a body in thermal equilibrium, the temperature must be uniform over the body. Comparing eqs. (6.2.15) and (6.2.23), we see that the quantity in black hole physics which plays the role analogous to temperature, T, is the surface gravity, κ. As discussed above, for a stationary black hole κ must be uniform over the event horizon.

One formulation of the third law of ordinary thermodynamics asserts that $S \to 0$ (or a universal constant) as $T \to 0$. The analog of this law is not satisfied in black hole physics, since, in particular, $\kappa = 0$ for all "extreme" ($J = M^2$) Kerr black holes, which have variable $A \neq 0$. However, while this formulation of the ordinary third law is believed to be satisfied by all materials presently known to occur in nature, in my opinion it is not at all a fundamental aspect of thermodynamics. Indeed, there are entirely sensible models of quantum dynamical systems (such as a quantum Boltzmann gas) which violate it (see, e.g., Huang (1963) for further discussion). Thus, I do not view the failure of the analog of this law to hold in black hole physics as particularly disturbing.

There is an alternate—and much vaguer—formulation of the third law, which states that it is impossible to achieve absolute zero temperature in a finite series of processes. (I would view this statement as being, in essence, a consequence of the second law, since it is entropically highly unfavorable to remove energy from a system near absolute zero temperature.) It appears that an analog of this formulation of the third law does hold in black hole physics (see Israel (1986)).

Taken together, the above results provide a striking mathematical analogy between the laws of thermodynamics and classical black hole physics. Furthermore, there even is a hint that the analogy may have some physical content as well: The quantity in the laws of black hole physics which plays the role mathematically analogous to total energy, E, is the mass, M, of the black hole, which, in general relativity, physically is the total energy of the black hole. However, at this stage, the physical analogy ends. The quantity in black hole physics mathematically analogous to temperature, T, is the surface gravity, κ. In classical black hole physics, κ has nothing whatever to do with the physical temperature of a black hole, which is absolute zero by any reasonable criteria (such as the ability to run heat engines). Nevertheless, we shall see in the next chapter, that this situation changes dramatically when quantum physics is taken into account.