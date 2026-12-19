## 7 The Hawking Effect

In chapter 5, we saw that in extended Schwarzschild spacetime, the Hartle-Hawking vacuum state—which is uniquely characterized by being everywhere nonsingular (i.e., of Hadamard form) and invariant under the Schwarzschild time translation isometries—is a thermal state at the "Hawking temperature" $\kappa /2\pi$. However, we also noted there that the Hartle-Hawking state has the rather unphysical feature of having incoming thermal radiation in region I of extended Schwarzschild spacetime correlated with similar incoming radiation in region II, as well as with radiation emerging from the "white hole" singularity. It is far from clear, a priori, what the relationship is between the mathematical properties of the Hartle-Hawking state in extended Schwarzschild spacetime and the physical effects that would occur when a black hole is produced in nature by the gravitational collapse of a body. Nevertheless, we shall see in section 7.1 that the analysis of the behavior of a quantum field at sufficiently late times following gravitational collapse to a black hole is closely related mathematically to the analysis of the Unruh effect given in chapter 5. The result of the analysis is the Hawking effect: A black hole will radiate exactly like a blackbody at temperature $\kappa /2\pi$.

One immediate ramification of the Hawking effect is that it solidifies the relationship between black holes and thermodynamics presented in the previous chapter. The surface gravity,  $\kappa$ , is not merely a mathematical analog of temperature, it literally is the physical temperature of a black hole. This strongly suggests that one-fourth of the area of a black hole should be interpreted as its physical entropy. These ideas are discussed in section 7.2.

A further major ramification of the Hawking effect arises when one considers the back-reaction of the quantum field on the black hole. As a result of back-reaction effects, an isolated black hole should completely "evaporate" within a finite time. Although a complete analysis of this phenomenon will have to await a quantum theory of gravity, it would seem difficult to avoid the conclusion that, in this process, an initially pure quantum state will evolve to a mixed state, i.e., "loss of quantum coherence" should occur. This ramification of the Hawking effect is explored in section 7.3.

## 7.1 Particle Creation by Black Holes

We wish to consider quantum field effects in a spacetime corresponding to the gravitational collapse of a body to form a black hole. For simplicity, we shall restrict attention to the case of spherically symmetric collapse to a Schwarzschild black hole. As we shall argue later, the behavior of the quantum field at asymptotically late times depends only upon the asymptotic final state of the black hole, so a nonspherical collapse producing a black hole which merely "settles down" to a Schwarzschild black hole at late times would yield the same results. The modifications to the analysis occurring for the case of collapse to a Kerr black hole (where the phenomenon of "superradiance" occurs) will not be discussed here, but can be found in Hawking (1975) and Wald (1975).

The spacetime geometry corresponding to the gravitational collapse of an initially static, spherical body to a Schwarzschild black hole is shown in fig. 7.1. Since the spacetime geometry is (by assumption) spherically symmetric, by Birkhoff's theorem, the region exterior to the body is isometric to a portion of extended Schwarzschild spacetime. Note, however, that this exterior region corresponds to only a part of regions I and III of fig. 5.3, and analogs of regions II and IV of that figure are entirely absent from fig. 7.1. In particular, no analog of the past horizon, $h_B$, appears in fig. 7.1.

![](images/page_167_image_6.webp)

Figure 7.1. A conformal diagram of a spacetime in which a spherical body undergoes collapse to a Schwarzschild black hole.

Consider, now, a Klein-Gordon quantum field in the spacetime of fig. 7.1. Since this spacetime is asymptotically static in the past, we have a natural quantum field theory construction—the "in" representation—which is obtained in the manner described at the end of section 4.3. States in the Fock space of the "in" representation have a natural particle interpretation in the asymptotic past.

Although the spacetime of fig. 7.1 also is static in region I in the asymptotic future, the static portion of region I does not contain a Cauchy surface for the spacetime, since any Cauchy surface must pass through the collapsing matter. Consequently, the construction of the "out" representation is less straightforward, and we proceed as follows: First, we assume that in the asymptotic future, each $\psi \in \mathcal{S}$ propagates entirely through the black hole horizon, $h_A$, and/or out to infinity. This "asymptotic completeness" assumption is supported by analyses of scattering in Schwarzschild spacetime (Dimock and Kay (1987); see also Wald (1984a)) but, as far as I am aware, has been rigorously proven only in the massless case (Dimock 1985). We then focus attention upon a subspace, $\delta_L$, of $\delta$, comprised by solutions which propagate into the black hole and/or to infinity at sufficiently "late times". For the spacetime of fig. 7.1, we make the following choice of $\delta_L$: Let $\Sigma$ be any Cauchy surface which intersects the event horizon outside of the collapsing matter and let $\delta_L$ consist of the solutions in $\delta$ whose data on $\Sigma$ have support outside the black hole. (In the more general case where the spacetime geometry merely "settles down" to a Schwarzschild final state, $\Sigma$ should be chosen so that the spacetime geometry has approached its Schwarzschild final state throughout the future of $\Sigma$ in region I, so that the spacetime can be considered to be static when solutions in $\delta_L$ propagate into the black hole and/or to infinity.) We define the "early time" subspace, $\delta_E$, of $\delta$, to be the symplectic complement of $\delta_L$ in $\delta$, so that $\delta_E$ consists of solutions in $\delta$ whose data on $\Sigma$ have support inside the black hole. As we shall see below, the solutions in $\delta_E$ will play a role in our analysis similar to the role played by solutions in region II of Minkowski spacetime in the derivation of the Unruh effect.

Since the portion of the spacetime of fig. 7.1 outside the collapsing matter is isometric to a portion of extended Schwarzschild spacetime, we may identify each solution in $\delta_{L}$ with the solution in extended Schwarzschild spacetime which has the same initial data on a Cauchy surface $\tilde{\Sigma}$ of extended Schwarzschild spacetime which coincides with $\Sigma$ in region I under the identification provided by the isometry relating the two spacetime regions. Given $\psi_{L} \in \mathcal{S}_{L}$, we denote the corresponding solution in extended Schwarzschild spacetime by $\tilde{\psi}_{L}$. We define the "out" representation to be such that for all $\psi_{L} \in \mathcal{S}_{L}$, the associated "mode function", $K\psi_{L}$, in the one-particle Hilbert space, $\mathcal{H}_{\text {out}}$, is the solution in the spacetime of fig. 7.1 which corresponds to the positive frequency part (with respect to Schwarzschild time translations) of $\tilde{\psi}_{L}$ in extended Schwarzschild spacetime. (Note that the positive frequency part of $\tilde{\psi}_{L}$ in extended Schwarzschild spacetime will have a small "tail" which propagates into the black hole at "early times," resulting in some ambiguity in identifying it with a solution in the spacetime of fig. 7.1. However, for solutions $\psi_{L} \in \mathcal{S}_{L}$ which propagate into the black hole or out to infinity at sufficiently late times, this "tail"—and hence this ambiguity in identification—becomes arbitrarily small.) We denote by $\mathcal{H}_{L}$ the (complex) subspace, $K\mathcal{S}_{L}$, of $\mathcal{H}_{\text {out}}$ spanned by the mode functions associated with $\mathcal{S}_{L}$. We extend K to $\mathcal{S}$ and we write $\mathcal{H}_{E} = K\mathcal{S}_{E}$. We shall leave the choice of extension of K to $\mathcal{S}$ unspecified for the present, but in the course of our analysis below we will make a convenient choice of $K\psi_{E}$ for certain $\psi_{E} \in \mathcal{S}_{E}$. It should be emphasized that the "out" representation Fock space we have just defined has a physically meaningful particle interpretation for modes in $\mathcal{H}_{L}$ (with respect to measurements by static observers in the future), but no meaningful particle interpretation is claimed for modes in $\mathcal{H}_{E}$.

We wish, now, to compute the S-matrix, $U:\mathfrak{F}_s(\mathscr{H}_{\text{in}}) \to \mathfrak{F}_s(\mathscr{H}_{\text{out}})$ relating the "in" and "out" representations. In particular, we wish to calculate $UI0_{in} >$. The density matrix in $\mathfrak{F}_s(\mathscr{H}_L)$ corresponding to $UI0_{in} >$ will then tell us about the spontaneous creation of particles as seen by static observers at late times. We shall give a sketch of the calculation of $UI0_{in} >$ along the lines of the original derivation (Hawking 1975, Wald, 1975) and then will describe an improved framework for analyzing this effect.

The relevant information needed to compute the density matrix in $\mathfrak{F}_{s}(\mathcal{H}_{L})$ corresponding to $U|0_{in}>$ can be obtained by starting with solutions in $\mathcal{H}_{L}$ (which, as described above, are "positive frequency" in region I in the future), propagating them into the past, and decomposing them into their positive and negative frequency parts there. We now assume the same "asymptotic completeness" property in extended Schwarzschild spacetime for the propagation of classical solutions into the past as we assumed above for the propagation of classical solutions into the future in the spacetime of fig. 7.1, i.e., we assume that in the asymptotic past, all solutions in extended Schwarzschild spacetime propagate entirely into the white hole and/or out to infinity. We then may further decompose $\mathfrak{H}_L\subset \mathfrak{H}_{\mathrm{out}}$ as

$$
\mathcal {H} _ {L} = \mathcal {H} _ {w h} \oplus \mathcal {H} _ {- \infty}\tag{7.1.1}
$$

where $\mathfrak{H}_{\mathrm{wh}}$ consists of solutions, $\psi_{L}$, which are positive frequency in the future and whose corresponding solution $\tilde{\psi}_{L}$ in extended Schwarzschild spacetime propagates entirely through the "white hole" horizon in the past. Similarly, $\mathfrak{H}_{-\infty}$ consists of solutions, $\psi_{L} \in \mathfrak{H}_{L}$, such that the corresponding solution $\tilde{\psi}_{L}$ propagates entirely to infinity in the asymptotic past. Now, apart from a "tail" which becomes arbitrarily small at late times, the solutions in $\mathfrak{H}_{-\infty}$ never propagate into the nonstatic region of the spacetime of fig. 7.1, i.e., their propagation is exactly the same as occurs in extended Schwarzschild spacetime. It follows immediately that for all $\psi_{-\infty} \in \mathfrak{H}_{-\infty}$, there is no "mixing of frequencies", so we have

$$
\mathrm{DC} ^ {- 1} \psi_ {- \infty} = 0\tag{7.1.2}
$$

This implies that no particle creation occurs in modes corresponding to $\mathfrak{H}_{-\infty}$. Note that this contrasts sharply with the properties of the Hartle-Hawking vacuum state of extended Schwarzschild spacetime, in which all modes in region I (including those corresponding to $\mathfrak{H}_{-\infty}$) are thermally populated.

Consider, now, the propagation of a solution $\psi_{\mathrm{wh}} \in \mathcal{H}_{\mathrm{wh}}$ in the spacetime of fig. 7.1 such that $\psi_{\mathrm{wh}}$ emerges to infinity and/or enters the black hole at sufficiently late times in the future. (Note that since $\psi_{\mathrm{wh}} \in \mathcal{H}_{\mathrm{wh}} \subset \mathcal{H}_{\mathrm{L}}$, $\psi_{\mathrm{wh}}$ automatically emerges to infinity and/or enters the black hole at "late times", i.e., within the static Schwarzschild region of the spacetime of fig. 7.1. By "sufficiently late times", we mean at sufficiently large values of Killing parameter within this static region.) When evolved backwards into the past, $\psi_{\mathrm{wh}}$ will propagate through the collapsing matter and emerge in the asymptotic past as an ultra-high-frequency solution. (One way of seeing this is that if one considers the "time translates" of $\psi_{\mathrm{wh}}$ to increasingly later times, the "blueshift" of these solutions as determined by any fixed, smooth family of observers falling into the black hole continues to increase, but the subsequent "redshift" resulting from their continued propagation through the collapsing matter approaches a finite limit.) We wish to decompose $\psi_{\mathrm{wh}}$ into its positive and negative frequency parts in the asymptotic past. The key result needed to do so is the following: The positive and negative frequency decomposition of $\psi_{\mathrm{wh}}$ in the asymptotic past in the spacetime of fig. 7.1 is the same as the decomposition of the corresponding solution, $\tilde{\psi}_{\mathrm{wh}}$, in extended Schwarzschild spacetime, where "positive and negative frequencies" are defined with respect to affine parameter along the white hole horizon, $h_B$. This follows from the fact that the geometrical optics approximation can be used to determine the propagation of $\psi_{\mathrm{wh}}$ into the asymptotic past starting from the Schwarzschild region just outside the collapsing matter, since $\psi_{\mathrm{wh}}$ is "ultra-high-frequency" throughout this region. Consequently, in this region, the surfaces of constant phase of the wave will be null. The propagation of the "pattern" of the wave will be governed by the geodesic deviation equation applied to the congruence of null geodesics which generate the surfaces of constant phase, and the above result then follows (see Hawking (1975) or Wald (1984a) for further details). Now, $\tilde{\psi}_{\mathrm{wh}}$ is purely positive frequency with respect to Schwarzschild time translations, so, to complete the calculation, we simply need the relationship between the positive and negative frequency decompositions of functions on the white hole horizon, $h_B$, of extended Schwarzschild spacetime, with respect to "Killing time" and "affine time". This, of course, was the key ingredient which entered our analysis of the Unruh effect. From eqs. (5.1.20) and (5.1.21) and their generalization described in section 5.3, we see that if $\tilde{\psi}_{\mathrm{wh}}$ is peaked sharply around the frequency $\omega > 0$, then in extended Schwarzschild spacetime the solutions

$$
\tilde {\Psi} _ {\omega} = \tilde {\psi} _ {\mathrm{wh}} + \exp (- \pi \omega / \kappa) \overline {{\tilde {\psi}}} _ {\mathrm{II}}\tag{7.1.3}
$$

and

$$
\tilde {\Psi} _ {\omega} ^ {\prime} = \tilde {\psi} _ {\mathrm{II}} + \exp (- \pi \omega / \kappa) \bar {\tilde {\Psi}} _ {w h}\tag{7.1.4}
$$

are purely positive frequency with respect to affine parameter on the white hole horizon,  $h_{B}$ , where  $\tilde{\psi}_{II}$  is the solution (whose initial data has support in region II of extended Schwarzschild spacetime) obtained by applying the "wedge reflection" isometry to  $\tilde{\psi}_{wh}$ , followed by complex conjugation. Consequently, in the spacetime of fig. 7.1, the solutions

$$
\Psi_ {\omega} = \psi_ {w h} + \exp (- \pi \omega / \kappa) \overline {{\psi}} _ {\mathrm{II}}\tag{7.1.5}
$$

$$
\Psi_ {\omega} ^ {\prime} = \psi_ {\mathrm{II}} + \exp (- \pi \omega / \kappa) \overline {{\psi}} _ {\mathrm{wh}}\tag{7.1.6}
$$

are purely positive frequency in the asymptotic past, where $\psi_{\mathrm{II}}$ is the solution corresponding to $\tilde{\psi}_{\mathrm{II}}$ in the "asymptotic future" (inside the black hole). Note that in the spacetime of fig. 7.1, $\psi_{\mathrm{II}}$ enters the black hole at "early times".

It is convenient, now, to define the "early time mode" subspace, $\mathfrak{H}_{E}$, of the "out" one-particle Hilbert space, $\mathfrak{H}_{\mathrm{out}}$, to be such that for all $\psi_{\mathrm{wh}}$ which emerge to infinity and/or enter the black hole at asymptotically late times, we have $\psi_{\mathrm{II}} \in \mathfrak{H}_{E}$. (The final results for the density matrix on $\mathfrak{F}_{s}(\mathfrak{H}_{L})$ do not depend on this choice.) Then from eqs. (7.1.5) and (7.1.6) we find that—exactly as in the derivation of eqs. (5.1.24) and (5.1.25) above—for any $\psi_{\mathrm{wh}} \in \mathfrak{H}_{L}$ which is peaked sharply around frequency $\omega > 0$, we have

$$
\mathsf {D C} ^ {- 1} \psi_ {\mathrm{wh}} = \exp (- \pi \omega / \kappa) \overline {{\psi}} _ {\mathrm{II}}\tag{7.1.7}
$$

$$
\mathrm{DC} ^ {- 1} \psi_ {\mathrm{II}} = \exp (- \pi \omega / \kappa) \overline {{\psi}} _ {\mathrm{wh}}\tag{7.1.8}
$$

Consequently, by an exact repetition of the steps which led to eq. (5.1.28), we obtain the following remarkable conclusion, known as the Hawking effect: The state $U|O_{in}>$ is a thermal state at the Hawking temperature $T = \kappa/2\pi$ with respect to modes in $\mathscr{H}_{wh}$ which emerge to infinity at asymptotically late times. It is a vacuum state with respect to modes in $\mathscr{H}_{-\infty}$.

These conclusions can be formulated more succinctly by stating simply that, at late times, a Schwarzschild black hole formed by gravitational collapse radiates precisely as a thermal blackbody at temperature

$$
k T = \kappa / 2 \pi = \frac {\hbar c ^ {3}}{8 \pi G M}\tag{7.1.9}
$$

Namely, the modes in $\mathfrak{H}_{-\infty}$ correspond to particles which appear to have propagated in from infinity at late times; these particle states are unpopulated. On the other hand, the modes in $\mathfrak{H}_{\mathrm{wh}}$ correspond to particles emanating from the white hole in the extended Schwarzschild spacetime. In the spacetime of fig. 7.1, these particles would appear to be emerging from the region where the black hole has formed. These particle states are thermally populated at the temperature (7.1.9). Thus, the net effect is radiation identical in nature to that which would be emitted by a perfect blackbody radiating into empty space (see section 7.3 of Dimock and Kay (1987)).

In extended Schwarzschild spacetime, one also could consider the state corresponding to the late time behavior of the quantum field in the spacetime of fig. 7.1. In region I, this state—known as the Unruh vacuum—would be a vacuum state with respect to particles propagating in from past infinity and a thermal state at the Hawking temperature with respect to particles emanating from the white hole. However, the Unruh vacuum would not be a physically acceptable state in extended Schwarzschild spacetime, since, as already mentioned in section 5.3, it is singular on the white hole horizon  $h_{B}$ . (That the Unruh vacuum must be singular somewhere follows from the general uniqueness result described in section 5.3, which shows that the Hartle-Hawking vacuum is the only globally nonsingular state which is invariant under the Schwarzschild time translations.) There is no analogous difficulty in the spacetime of fig. 7.1, since no analog of  $h_{B}$  exists there.

It is worth noting that although the above prediction that a black hole radiates as a blackbody holds only at "sufficiently late times", an examination of the derivation shows that observers near infinity should see this thermal radiation for all times, t, such that  $t - t_{0} >> t_{D}$ , where  $t_{0}$  denotes the "time of black hole formation" (defined in Wald (1976)) and the "dynamical timescale",  $t_{D}$ , is given by

$$
t _ {D} \sim \frac {G M}{c ^ {3}} \sim 1 0 ^ {- 5} \frac {M}{M _ {\odot}} \sec\tag{7.1.10}
$$

Thus, in fact, a black hole approaches its perfect blackbody state very rapidly.

Although a few of the steps in the construction of $\mathfrak{H}_{\mathrm{out}}$ and other aspects of the above derivation of the Hawking effect have been argued somewhat loosely, I see no obstacle to making this derivation completely rigorous, provided only that suitable forms of asymptotic completeness can be proven for classical scattering both in the spacetime of fig. 7.1 and in extended Schwarzschild space-time. Nevertheless, the derivation we have presented is quite awkward in the following two respects. First, as in the derivation of the Unruh effect, the S-matrix, U, does not actually exist, i.e., the "in" and "out" representations defined above are unitarily inequivalent. (Since the formal expression for U can still be interpreted in the manner described near the end of section 4.5, this does, indeed, correspond to an "awkwardness" of the derivation rather than a "fatal flaw".) Second, the results of the analysis concern the behavior of the quantum field at sufficiently late times, but the notion of particle is inherently a nonlocal one, i.e., the particle modes which propagate out to infinity and/or enter the black hole at "sufficiently late times" have small "tails" which reach infinity or enter the black hole at "early times". Consequently, one cannot give a clean, simple definition of $\mathfrak{H}_{\mathrm{L}}$. As already noted above, this is not a serious problem because these "tails" become arbitrarily small for modes which propagate to infinity and/or enter the black hole at sufficiently late times. Nevertheless, it is awkward to describe the late time behavior of the field in terms of such particle modes.

A much more sensible approach to the analysis of particle creation by black holes—which avoids these awkward features of the S-matrix derivation—would be to describe the phenomenon entirely in terms of the local behavior of the correlation functions, $<\hat{\phi}(x_1)\cdots\hat{\phi}(x_n) >$, of the quantum field. In other words, we may view the problem as an evolution problem for these correlation functions: Starting with the correlation functions for the quantum field in the static vacuum state (or some other physically reasonable state) in the past, what is the behavior of the correlation functions at late times in the future? Such an approach has been taken by Fredenhagen and Haag (1990) and we now briefly describe the main features of their analysis.

Let $\Sigma$ be a Cauchy surface for the spacetime of fig. 7.1 which intersects the black hole event horizon outside of the collapsing matter. (As indicated previously, if the collapse were nonspherical, then $\Sigma$ should be chosen so that it intersects the event horizon after the black hole has "settled down" to its stationary final state.) Now, for any test functions $f_1, \ldots, f_n \in \mathcal{T}$, and any state, $\omega$, we have (see eq. (3.2.28))

$$
<   \hat {\phi} (f _ {1}) \dots \hat {\phi} (f _ {n}) > _ {\omega} = <   \hat {\Omega} (\psi_ {1}, \cdot) \dots \hat {\Omega} (\psi_ {n}, \cdot) > _ {\omega}\tag{7.1.11}
$$

where $\psi_{i} = Ef_{i}$, with $E$ being the advanced minus retarded Green's function, eq. (3.2.22). By the construction used in the proof of the first part of lemma 3.2.1, the right side of eq. (7.1.11) may then be re-expressed in terms of the n-point correlation function smeared with test functions with support in an arbitrarily small neighborhood of  $\Sigma$ . In this manner, the correlation functions of the field can be obtained by "evolution" from their values in a neighborhood of  $\Sigma$ .

We wish to determine the correlation functions of the field in region I of fig. 7.1 at asymptotically late times. To do so, we start with the correlation function (7.1.11) for any test functions $f_i$ having support in the exterior region to the future of $\Sigma$, and we consider the behavior of this correlation function as these test functions are "time translated" via the Schwarzschild time translations by time t, with t large and positive. The corresponding solutions $\psi_i = Ef_i$ also will be "time translated" by t. The basic behavior of the initial data for these time translated solutions on $\Sigma$ in the limit as $t \to \infty$ then can be seen from the following argument: If we assume, again, that a suitable form of asymptotic completeness holds in the extended Schwarzschild spacetime of fig. 5.3, then the corresponding solution $\tilde{\psi}_i$ in extended Schwarzschild spacetime will be characterized by a portion which propagates in from the "white hole" and a portion which propagates in from infinity. When "time translated" by t, data for $\tilde{\psi}_i$ on the white hole horizon, $h_B$, will be translated "upwards" toward the bifurcation surface S (since the flow of the Schwarzschild isometries on $h_B$ is toward S); similarly, the portion of $\tilde{\psi}_i$ propagating in from infinity will emerge from infinity at a later time. This implies that the initial data on a corresponding Cauchy surface, $\tilde{\Sigma}$, in extended Schwarzschild spacetime for the time translate of $\tilde{\psi}_i$ by t will have support which is concentrated, in the limit as $t \to \infty$, arbitrarily near spatial infinity and arbitrarily near the black hole horizon. Since the exterior portion of the spacetime of fig. 7.1 lying to the future of $\Sigma$ is isometric to the corresponding portion of extended Schwarzschild spacetime, the analogous conclusion obviously holds for the spacetime of fig. 7.1. This implies that in a spacetime describing gravitational collapse to a black hole, the correlation functions of the quantum field at asymptotically late times are determined by the correlation functions at "time" $\Sigma$ in a neighborhood of spatial infinity and in an arbitrarily small neighborhood of the event horizon of the black hole.

To proceed, Fredenhagen and Haag (1990) assume that the two-point function of the quantum field in the vicinity of  $\Sigma$  near spatial infinity agrees with that of the Boulware vacuum, i.e., the static vacuum state in region I of extended Schwarzschild spacetime. This corresponds to assuming that no incoming particles are sent in from infinity at sufficiently late times. It follows immediately that the two-point function continues to agree with that of the Boulware vacuum at late times when smeared with test functions corresponding to solutions which do not propagate through the collapsing matter. (This corresponds to the conclusion of the analysis given above that no particle creation occurs for modes in $\mathfrak{H}_{-\infty}$.) They then further assume that near the black hole horizon, the two-point function has leading order singularity structure which agrees with the Hadamard form. This assumption is well motivated, since as discussed in section 4.6, the Hadamard form of the two-point function is necessary for the quantum field to have a nonsingular stress-energy tensor. Furthermore, since the vacuum state in a static spacetime has Hadamard form (Fulling et al. 1981) and since Hadamard form is preserved under evolution (Fulling et al. 1978; Kay and Wald 1991), the Hadamard form of the "in" vacuum state automatically holds throughout the spacetime. Thus, the leading order behavior of the two-point function on $\Sigma$ near the horizon is the same as that of the Hartle-Hawking vacuum of extended Schwarzschild spacetime, which is a thermal state at the temperature (7.1.9) with respect to the Schwarzschild time translations (see section 5.3). Fredenhagen and Haag then show that, when smeared at sufficiently late times with test functions corresponding to solutions which propagate through the collapsing matter (i.e., solutions, $\psi_{\mathrm{L}}$, such that $K_{\psi_{\mathrm{L}}}$ lies in $\mathfrak{H}_{\mathrm{wh}}$), the two-point function corresponds to a thermal state at temperature (7.1.9). Presumably, an extension of their analysis could be used to show that at sufficiently late times throughout region I, all the correlation functions of the field correspond to having a thermal population of the modes in $\mathfrak{H}_{\mathrm{wh}}$ and a vacuum state for all the modes in $\mathfrak{H}_{-\infty}$. In this manner, the Hawking effect can be derived in a manner that avoids the awkward features of the S-matrix derivation.

The derivation of Fredenhagen and Haag sketched above also clarifies several important features of the particle creation calculation. First, the derivation makes it manifest that the conclusion of thermal emission at late times depends only upon the assumption that there is no incoming radiation from infinity at late times and that the two-point function of the state has leading order singularity structure of Hadamard form near the horizon at "time" $\Sigma$. (In order to get thermal behavior of all of the correlation functions at late times, it presumably also would be necessary to assume additional nonsingularity conditions on them at "time" $\Sigma$.) Since the Hadamard form is preserved under evolution, this latter assumption holds if the state is nonsingular at arbitrarily early times. Thus, the thermal emission property actually holds for all physically nonsingular incoming states, not merely for $10_{\mathrm{in}}>$. (A similar—but more awkwardly formulated—conclusion was obtained in Wald (1976) from S-matrix arguments.) Secondly, since the derivation involves only evolution properties to the future of $\Sigma$, it is made manifest that the late time emission depends only on the final state of the black hole; the detailed nature of the collapse and the manner in which the black hole "settles down" to its final state are not relevant.

Finally, we note that the derivation of Fredenhagen and Haag also brings to the fore one disturbing feature of the derivation of particle creation by black holes: The derivation of thermal behavior of the quantum field at asymptotically late times is seen to arise from the singularity structure of the two-point function at arbitrarily short distances. However, even ignoring possible new effects arising from the quantum nature of gravity itself at distance scales smaller than the Planck length, it is unreasonable to assume that the simple, linear field model considered in the derivation will provide an accurate model to a realistic field theory at ultra-short-distance scales. Thus, one might question whether the particle creation effect will occur for nonlinear (i.e., interacting) fields even if these fields can be treated as noninteracting on large distance scales (i.e., at "low energies").

In response to this issue, it should be noted that the derivation of the Unruh effect for linear fields discussed in section 5.1 similarly depends upon the ultra-short-distance singularity structure of the two-point function near the horizon. Nevertheless, the theorem of Bisognano and Wichmann (1976) shows that in Minkowski space-time, the Unruh effect continues to hold for nonlinear fields. Furthermore, the arguments given at the end of section 5.3 strongly suggest that the Unruh effect also continues to hold for nonlinear fields in static curved spacetimes. For this reason—and also because of the intimate relationship between black holes and thermodynamics discussed further in the next section—I see no reason to doubt that, even for interacting fields, a black hole will continue to emit in exactly the same manner as a perfect blackbody; see Jacobson (1993) for further recent discussion of this issue. Note that since nonlinear interactions will couple the (initially thermally populated) modes in  $H_{wh}$  to the (initially unpopulated) modes in  $H_{-\infty}$, the actual spectrum of particles seen by a distant observer should deviate from a thermal one in a manner that would depend upon the details of the nonlinear interactions. This same remark would apply, of course, to an ordinary blackbody which radiates into empty space.

## 7.2 The Generalized Second Law

One of the most remarkable implications of the Hawking effect is the cementing of the relationship between the laws of black hole mechanics and the laws of thermodynamics. We saw in section 6.2 that at the classical level, there is a striking mathematical analogy between the ordinary laws of thermodynamics and certain laws applying to black holes. As we noted at the end of section 6.2, in this correspondence of laws, the mass of the black hole plays the same mathematical role as the total energy of a thermodynamic system. Since mass and energy represent the same physical quantity, this suggests that the analogy of laws might have some physical content. However, classically this physical analogy breaks down: The quantity in black hole physics which plays the role mathematically analogous to temperature in thermodynamics is the surface gravity, $\kappa$, but the physical temperature of a classical black hole is absolute zero. However, the results of the previous section produce a dramatic change in this situation: The Hawking effect shows that $\kappa/2\pi$ truly is the physical temperature of a black hole. Hence, this suggests the possibility that the laws of black hole mechanics truly are the ordinary laws of thermodynamics applied to a system containing a black hole.

If we compare eqs (6.2.15) and (6.2.23) making the physical identifications $M \leftrightarrow E$ and $\kappa / 2\pi \leftrightarrow T$, we see that the mathematical analogy between the laws of black hole physics and the laws of thermodynamics would carry over to a complete physical analogy if we could physically identify A/4 and S, i.e., if A/4 were to represent the physical entropy of a black hole. Thus, the key remaining issue in black hole thermodynamics is whether the physical entropy of a black hole is given by

$$
S _ {b h} = \frac {k c ^ {3}}{4 G \hbar} A\tag{7.2.1}
$$

where, in this formula, we have restored the fundamental constants of nature G, c, and  $\hbar$  as well as Boltzmann's constant, k. Note that eq. (7.2.1) corresponds to an enormous entropy. In particular, for a black hole of a solar mass, eq. (7.2.1) yields  $S_{bh}/k\sim10^{77}$ . By comparison, the ordinary entropy of the Sun is very roughly  $S_{sun}/k\sim10^{58}$ .

One approach to determine whether eq. (7.2.1) is valid would be to attempt to directly calculate the entropy of a black hole from first principles. However, this would require a detailed description of the microscopic degrees of freedom of a black hole at the quantum level, i.e., it should require us to have a complete, quantum theory of gravity. We do not have such a theory at present. Nevertheless, an interesting derivation of eq. (7.2.1) from ideas suggested by a Euclidean approach to quantum gravity was given by Gibbons and Hawking (1977b). For an ordinary quantum system, the partition function, Z, is defined by

$$
Z = \operatorname{tr} e ^ {- \beta H}\tag{7.2.2}
$$

where H is the Hamiltonian operator. An argument using the canonical (or grand canonical ensemble) then establishes that

$$
\mathsf {S} = \ln \mathsf {Z} + \beta \mathsf {E}\tag{7.2.3}
$$

(Additional terms involving chemical potentials will be present on the right side if there are other conserved quantities besides energy for the system plus heat bath.) For an ordinary quantum system, the right side of eq. (7.2.2) may be calculated using path integral methods. One obtains

$$
\operatorname{tr} \mathrm{e} ^ {- \beta H} = \int \mathfrak {D} [ \text {paths} ] \mathrm{e} ^ - \delta_ {E}\tag{7.2.4}
$$

where $\delta_{E}$ denotes the "Euclidean action", and the integral is taken over all Euclidean paths which are periodic in Euclidean time with period $\beta$.

In quantum field theory, one commonly evaluates (approximately) the right side of eq. (7.2.4) by expanding about a minimum of $\delta_{E}$ and then calculating the contribution to Z in the "one-loop approximation". In the case of the black hole, Gibbons and Hawking (1977b) calculated the path integral (7.2.4) in the "zero-loop approximation" by simply evaluating $\delta_{E}$ on a "quasi-Euclidean section." Remarkably, they then found that the entropy derived from the partition function in this approximation is given precisely by eq. (7.2.1). More generally (i.e., when other matter fields are included or in other theories of gravity), it can be shown that this method of calculation gives results in agreement with the method outlined in section 6.2 (Wald 1993c).

The result of this calculation is supportive both of eq. (7.2.1) and of the Euclidean approach to quantum gravity. However, there is at least one disturbing aspect of the calculation. From eq. (7.1.9) it is readily seen that the temperature of a Schwarzschild black hole varies inversely with its mass-energy, i.e., a Schwarzschild black hole has a negative heat capacity. This result should not be surprising on physical grounds, since an ordinary self-gravitating star in Newtonian gravity also has a negative heat capacity; if one removes energy from a star, it contracts and heats up. As in the case of an ordinary star, this negative heat capacity does not imply any fundamental difficulty in describing the thermodynamics of black holes, since the microcanonical ensemble still should be well defined for a finite system containing a black hole, and a black hole can exist in stable, thermal equilibrium in a sufficiently small box with walls that perfectly reflect radiation. However, the negative heat capacity implies that a Schwarzschild black hole cannot exist in a stable thermal equilibrium with an ordinary heat bath (at fixed "temperature as measured at infinity"). But such an equilibrium should be necessary in order to justify the use of the canonical ensemble for a black hole in the calculation given above. This problem also manifests itself by the fact that $A = 16\pi M^2$ for a Schwarzschild black hole, so—assuming the usual interpretation of entropy—the density of states of a Schwarzschild black hole should grow with $M$ as $\exp(4\pi M^2)$. However, in that case, the sum, eq. (7.2.2), defining $Z$ would not converge. Thus, there appears to be a logical inconsistency in the above Euclidean path integral calculation of $S_{bh}$, since the result of the calculation would seem to invalidate the method used to derive it. Some ideas as to how to overcome these difficulties by redefining the canonical ensemble have been suggested by York and collaborators (see Braden et al. (1987), Brown et al. (1990), and references cited therein). More recently, Brown and York (1993a,b) have proposed a derivation of these results based upon the microcanonical ensemble. Nevertheless, the essentially classical (i.e., "zero-loop") nature of the Euclidean path integral derivation of the formula  $S_{bh} = A/4$  remains rather mysterious.

Although it is not likely that one will be able to improve upon the above calculation of $S_{bh}$ from first principles until a complete quantum theory of gravity is at hand, there is a further idea—known as the "generalized second law"—which strongly suggests that A/4 must be regarded as the physical entropy of a black hole. To explain this idea, it first should be noted that there are some difficulties both with the ordinary second law of thermodynamics and with the area theorem. A difficulty with the ordinary second law arises when a black hole is present: One can take some matter and dump it into a black hole in which case—at least, according to classical general relativity—it will disappear into the singularity within the black hole. In this manner, the total entropy of matter in the universe can be decreased. On the other hand, the area theorem clearly must be violated in the quantum particle creation process, since the mass, M, of a Schwarzschild black hole (and hence its area $A = 16\pi M^2$) must decrease in the process if energy is to be conserved. (This violation of the conclusion of theorem 6.1.2 can occur because the expected stress-energy tensor of the quantum field violates the null energy condition at the horizon of the black hole.) Indeed, as we shall discuss in the next section, "back-reaction" effects of particle creation are expected to reduce the area of an isolated black hole to zero within a finite time. Note, however, that when the total entropy, $S_m$, of matter outside of black holes is decreased by dumping matter into a black hole, A will tend to increase. Similarly, when A is decreased during the particle creation process, thermal matter is created outside the black hole, so $S_m$ increases. Thus, although $S_m$ and A each can decrease individually, it is possible that the generalized entropy, $S'$, defined by

$$
\mathsf {S} ^ {\prime} = \mathsf {S} _ {\mathsf {m}} + \frac {1}{4} \mathsf {A}\tag{7.2.5}
$$

never decreases. The conjecture that  $\Delta S' \geq 0$  in all processes was first put forth by Bekenstein (1974)—prior to the discovery of the Hawking effect!—and is known as the generalized second law.

If valid, the generalized second law would have a very natural interpretation: Presumably, it simply would be the ordinary second law applied to a system containing a black hole. If so, then there could be no question that A/4 truly represents the physical entropy of a black hole. Thus, a key issue in the subject of black hole thermodynamics is whether the generalized second law holds.

At first thought, one might expect that the generalized second law could be violated easily as follows. For simplicity, consider the case of a static black hole. In that case, the Killing field which is timelike at infinity coincides with the Killing field, $\chi^{\mathrm{a}}$, which is normal to the horizon of the black hole. Far from the black hole, put matter of energy E and entropy S into a box and then lower the box on a rope toward the black hole. When the horizon is reached, open the box and allow the matter to fall into the black hole. Since no entropy need be generated in the lowering process, the entropy of matter outside the black hole will be decreased by S in this process, i.e., $\Delta S_{\mathrm{m}} = -S$. On the other hand, the area change of the black hole can be calculated as follows. The force exerted by a distant observer who holds the rope is given by

$$
F _ {\infty} = E \frac {d x}{d y}\tag{7.2.6}
$$

where $\chi$ denotes the "redshift factor" at the box (i.e., $\chi^2 = -\chi_a\chi_a$) and $y$ denotes proper distance along the path (orthogonal to the surfaces of constant $\chi$) followed by the box in the static hypersurface. (Here, for simplicity, it is assumed that the height (i.e., $y$-extent) of the box is negligible.) Hence, the work done at infinity during the process of lowering the box is

$$
W _ {\infty} = \int F _ {\infty} d y = (1 - \chi) E\tag{7.2.7}
$$

Thus, by conservation of energy, the energy delivered to the black hole is

$$
\Delta \mathsf {M} = \mathsf {E} - \mathsf {W} _ {\infty} = \chi \mathsf {E}\tag{7.2.8}
$$

By the first law of black hole mechanics, (see eq. (6.2.8) or eq. (6.2.15)) the area increase of the black hole in this process is given by

$$
\Delta A = \frac {8 \pi}{\kappa} \Delta M = \frac {8 \pi}{\kappa} \chi E\tag{7.2.9}
$$

However, at the horizon we have $\chi = 0$, so by lowering the box sufficiently close to the horizon, we can make $\Delta A$ arbitrarily small. Thus, it would appear that we can make $\Delta S' = -S + \Delta A/4$ negative, in violation of the generalized second law.

The above calculation does not take quantum effects like Hawking radiation into account, but since the calculation is applicable to a macroscopically large black hole, one might expect that such quantum effects could be made negligible simply by taking M to be sufficiently large. Remarkably, however, although for a large black hole the Hawking radiation seen at infinity indeed is negligible and there are no important nonclassical effects on freely falling bodies, we now shall show that the Unruh effect makes a large quantum correction to the behavior of a body which is slowly lowered toward the horizon of the black hole. As discussed in section 5.3, when the field is in the natural vacuum state of the extended black hole spacetime, a static observer will see himself immersed in a thermal bath at the locally measured temperature,

$$
T = \frac {\kappa}{2 \pi \chi}\tag{7.2.10}
$$

(see eq. (5.3.3) above). As discussed in detail in the previous section, for the case of an isolated black hole formed by gravitational collapse, only the particle states which correspond to modes emerging from the "white hole horizon" will be thermally populated according to eq. (7.2.10) at late times. However, since these modes dominate all modes near the black hole horizon, the deviation from an exactly thermal state (with respect to all modes) near the horizon is negligible, and will be ignored in our calculations below. (In any case, the deviations from thermality due to the fact that the particle states in $\mathcal{H}_{-\infty}$ are unpopulated should serve only to enhance the effects calculated below.)

Since the redshift factor $\chi$ is not constant, according to eq. (7.2.10) there will be a nonzero gradient of the locally measured temperature seen by static observers. By the Gibbs-Duhem relation of elementary thermodynamics (in the case of vanishing chemical potential) there will be a pressure gradient associated with the thermal bath given by

$$
\nabla_ {\mathsf {a}} \mathsf {P} = \mathsf {s} \nabla_ {\mathsf {a}} \mathsf {T}\tag{7.2.11}
$$

where s is the entropy density of the thermal bath. Consequently, there will be a buoyancy force exerted on a box lowered slowly toward a black hole, much as though the box were being lowered into an ordinary fluid body. I will now outline the calculation (Unruh and Wald 1982) that shows that this buoyancy force acts in just the right way to preserve the generalized second law.

Taking into account the buoyancy force, we find that the force, eq. (7.2.6), is modified to become

$$
F _ {\infty} = E \frac {d \chi}{d y} + V \frac {d (\chi P)}{d y}\tag{7.2.12}
$$

where V denotes the volume of the box. Integrating eq. (7.2.12), we find

$$
\mathrm{W} _ {\infty} = (1 - \chi) \mathrm{E} - \chi \mathrm{PV}\tag{7.2.13}
$$

so that the energy delivered to the black hole now is given by

$$
\Delta \mathsf {M} = \chi (\mathsf {E} + \mathsf {P V})\tag{7.2.14}
$$

Thus, more energy actually is delivered to the black hole than was found in the above classical calculation. Indeed, since $\chi P$ becomes large near the horizon, the optimal place to release the matter into the black hole no longer is at the black hole horizon. Rather, the optimal place now occurs at the value of $y$ at which

$$
0 = \frac {\mathrm{d} (\Delta M)}{\mathrm{dy}} = - \frac {\mathrm{dW} _ {\infty}}{\mathrm{dy}} = - F _ {\infty}\tag{7.2.15}
$$

i.e., at the "floating point" of the box. By eq. (7.2.12), the "floating point" condition is

$$
0 = E \frac {d \chi}{d y} + P V \frac {d \chi}{d y} + V \chi \frac {d P}{d y}
$$

$$
= (E + P V) \frac {d \chi}{d y} + V \chi s \frac {d T}{d y}
$$

$$
= (E + P V - V s T) \frac {d \chi}{d y}\tag{7.2.16}
$$

where eqs. (7.2.10) and (7.2.11) were used in the last two steps. Since $\mathrm{d}\chi/\mathrm{dy} \neq 0$, the floating point condition becomes

$$
E + P V - s T V = 0\tag{7.2.17}
$$

However, the integrated form of the Gibbs-Duhem relation for the thermal bath yields

$$
\mathrm{eV} + \mathrm{PV} - \mathrm{sTV} = 0\tag{7.2.18}
$$

where e denotes the energy density of the thermal bath. Thus, the condition for the box to float is simply

$$
E = e V\tag{7.2.19}
$$

which agrees with a result previously obtained by Archimedes.

We substitute eq. (7.2.19) into eq. (7.2.14) to obtain the minimum energy that can be delivered to the black hole in this process. Using eqs. (7.2.18) and (7.2.10), we obtain

$$
(\Delta M) _ {\min} = \frac {\kappa}{2 \pi} V s\tag{7.2.20}
$$

and hence,

$$
(\Delta \mathsf {A}) _ {\min} = \frac {8 \pi}{\kappa} (\Delta \mathsf {M}) _ {\min} = 4 \mathrm{Vs}\tag{7.2.21}
$$

Thus, the net change in generalized entropy in the process is given by

$$
\Delta S ^ {\prime} = \Delta S _ {m} + \Delta A / 4 \geq \Delta S _ {m} + (\Delta A) _ {\min} / 4 = - S + s V\tag{7.2.22}
$$

where s is the entropy density of the thermal bath at the floating point. But, by definition, at a given energy and volume, the entropy is maximum in a thermal state. Thus, taking eq. (7.2.19) into account, we obtain  $sV \geq S$  and thus,

$$
\Delta S ^ {\prime} \geq 0\tag{7.2.23}
$$

i.e., the generalized second law cannot be violated by this process. Note that this argument does not assume the existence of any bound (such as the one postulated by Bekenstein (1981)) for the amount of entropy at fixed energy that can be put in a box of a given size. If S/E is large for the matter lowered toward the black hole, then the entropy density of thermal matter at that energy density must be correspondingly large, and, by eq. (7.2.11), the buoyancy force on the box also will be correspondingly large, thereby preventing a violation of the generalized second law.

Note also that in the above calculation of the buoyancy force on the box, we attributed an energy density, e, and pressure, P, to the thermal bath of radiation. In fact, however, this is not correct: For a macroscopic black hole, the true expected stress-tensor $<T_{ab}>$ of the quantum field is negligibly small near the horizon, as expected on physical and dimensional grounds. The thermal bath values, e and P, used in the above calculation actually measure the expected energy and pressure relative to the natural vacuum state, $10 > _s$, defined by the static isometries. (Thus, it follows that for a macroscopic black hole, the expected energy density and pressure in the state $10 > _s$ are nearly -e and -P, respectively.) Since only the stress-tensor differences between the outside and inside of the box are relevant to the calculation of forces on the box, this shift of the "zero-point" of $<T_{ab}>$ has no effect upon the above results. However, it does indicate that the process is more accurately described by saying that—rather than feeling an externally applied buoyancy force—the box fills up with negative energy and pressure (flowing into the box by a "radiation by moving mirrors" effect) as it is slowly lowered. In this more accurate "inertial" description, the "floating point" occurs when a sufficient amount of negative energy has flowed into the box that the total energy of the box is zero. The difference between the behavior of a slowly lowered box—which feels a large force of quantum origin—and a freely falling box—which feels a negligible quantum force—also is readily explained in this inertial viewpoint, since the freely falling box does not fill up with negative energy. Further discussion of these features of the process as well as a discussion of the inverse process of "mining" energy from a black hole can be found in Unruh and Wald (1982).

The fact that the above gedankenexperiment fails to produce a counterexample to the generalized second law suggests that it should be possible to give a more general argument for the validity of that law, at least in the case of processes which can be treated as small perturbations of a stationary black hole. Such an argument has been given by Zurek and Thorne (1986) and Thorne, Zurek, and Price (1986). The following argument (Wald 1988, 1992) roughly corresponds to the one they have given; a related argument has been given very recently by Frolov and Page (1993).

We consider a process wherein we start with a stationary black hole and perturb it (infinitesimally) by some process, e.g., by dropping matter into it. We wish to calculate the net change, $\Delta S'$, in generalized entropy resulting from the process. In comparing the perturbed spacetime with the unperturbed black hole, it is convenient to make an identification of perturbed and unperturbed spacetimes in such a way that the black hole horizons coincide and have the same null generators. In addition, we identify the spacetimes so that in a neighborhood of the horizon of the perturbed spacetime, the image under this identification of the Killing field $\chi^{\mathrm{a}}$ normal to the horizon in the unperturbed spacetime has the same norm, $\chi^2 = -\chi_{\mathrm{a}}\chi^{\mathrm{a}}$, as it has in the unperturbed spacetime. (This can be achieved by composition of any horizon preserving identification with an additional diffeomorphism which moves points along the orbits of $\chi^{\mathrm{a}}$, thereby "compressing" or "stretching" $\chi^{\mathrm{a}}$ as needed.) We then define $\chi^{\mathrm{a}}$ on the perturbed spacetime to be the image of $\chi^{\mathrm{a}}$ under this identification of the Killing field $\chi^{\mathrm{a}}$. Thus, in this choice of "gauge", we automatically have $\delta \chi^{\mathrm{a}} = 0$ on the perturbed spacetime as well as $\delta \chi = 0$ in a neighborhood of the horizon.

Consider, now, the family of observers outside the black hole who follow orbits of $\chi^{\mathrm{a}}$. In the unperturbed spacetime, such observers "see" a thermal bath of particles, and—relative to the stationary vacuum state $10 >_{\mathrm{s}}$ associated with $\chi^{\mathrm{a}}$—they would assign a thermal bath energy density, e, to the quantum field given by

$$
\mathbf {e} = T _ {a b} \chi^ {a} \chi^ {b} / \chi^ {2}\tag{7.2.24}
$$

where $T_{ab}$ denotes the difference between the actual expected stress energy and the expected stress-energy in the state $10 > _s$. Such observers also would naturally assign to the quantum field a thermal bath entropy current of the form

$$
\mathsf {S} ^ {\mathsf {a}} = \mathsf {s} \chi^ {\mathsf {a}} / \chi\tag{7.2.25}
$$

However, as I shall discuss further below, in this case the "objective significance" of $S^a$ is far from clear. The local entropy density, s, then is given in terms of $S^a$ by

$$
s = - S _ {a} \chi a / \chi\tag{7.2.26}
$$

Consider, now, the perturbed spacetime and consider, again, the observers following orbits of  $\chi^{a}$ . The perturbation in the energy and entropy densities they would assign to the quantum field are given by

$$
\delta \mathbf {e} = \delta [ T _ {a b} \chi^ {a} \chi^ {b} / \chi^ {2} ]
$$

$$
= (\delta T _ {a b}) \chi^ {a} \chi^ {b} / \chi^ {2}\tag{7.2.27}
$$

and

$$
\delta \mathsf {s} = - \delta [ S _ {a} \chi^ {a} / \chi ] = - (\delta S _ {a}) \chi^ {a} / \chi\tag{7.2.28}
$$

However, $\delta s$ would be maximized for a given $\delta e$ if the perturbed field remained locally in a thermal state. Hence, we must have

$$
\delta \mathsf {s} \leq (\delta \mathsf {s}) _ {\mathrm{th}} = \delta \mathsf {e} / T = 2 \pi \chi \delta \mathsf {e} / \kappa\tag{7.2.29}
$$

where we have used the ordinary first law of thermodynamics for the thermal bath as well as the formula (7.2.10) for the locally measured temperature. We multiply eq. (7.2.29) by $\chi$ and take the limit as one approaches the horizon, using eqs. (7.2.27) and (7.2.28). We thereby obtain

$$
- (\delta S _ {a}) \left. \chi^ {a} \right| _ {\text {horizon}} \leq \frac {2 \pi}{\kappa} \left(\delta T _ {a b}\right) \left. \chi^ {a} \chi^ {b} \right| _ {\text {horizon}}\tag{7.2.30}
$$

We integrate eq. (7.2.30) over the horizon (with respect to Killing parameter v). The left side then can be interpreted as the total flux of matter entropy into the black hole, whereas the right side is proportional to the same combination of energy and angular momentum fluxes as appeared in the derivation of the first law (see eq. (6.2.6)). (Although  $T_{ab}$  is the "fictitious thermal bath stress-energy", the difference  $\delta T_{ab}$  is equal to the difference in true stress energies.) Using the first law of black hole mechanics (6.2.8), we thus obtain the final result

$$
- \Delta \mathsf {S} \leq \Delta \mathsf {A} / 4\tag{7.2.31}
$$

which states that the generalized second law is satisfied in any process that can be treated as a small perturbation of a stationary black hole.

Although the above calculation certainly is supportive of the validity of the generalized second law, we should point out a problematical aspect of the analysis. As already noted above, the calculation assumes that we can assign an entropy current density $S^a$ to the state of the quantum field in such a way that eqs. (7.2.26) and (7.2.29) hold and $-S_a\chi^a$ yields the matter entropy flux into the black hole. However, it is far from clear how to define a meaningful notion of an entropy current density in quantum field theory, particularly since one would wish to avoid the introduction of the problematical notion of "particles" in making such a definition. Indeed, the likely difficulties in defining $S^a$ in such a way as to validate the above argument are highlighted if we consider the entropy current to be assigned to the Minkowski vacuum state in flat space-time. By Poincare invariance, it is clear that any "objectively defined" entropy current density must vanish. However, a uniformly accelerating observer following the orbit of a boost Killing field $\chi^a$ would naturally assign a nonvanishing entropy current of the form (7.2.25) to this state, and, indeed, this type of assignment was assumed in the above calculation. One might expect that—in analogy with the situation for stress-energy—formula (7.2.25) actually should be interpreted as yielding the difference between a well defined, "objective" entropy current density of the Minkowski vacuum state (which vanishes) and that of the static (i.e., "Rindler") vacuum associated with $\chi^a$. However, that would entail the assignment of a negative entropy density to Rindler vacuum state in Minkowski spacetime, and it is not clear what this would mean. Alternatively, perhaps one should not attempt to define an "objective" entropy, but only define entropy with respect to a notion of time translations, so that, for example, the entropy current of the Minkowski vacuum with respect to ordinary time translations would vanish, but its entropy with respect to $\chi^a$ would be nonvanishing. However, in that case, it would appear that entropy could be defined only in the quasi-stationary case.

Despite this difficulty, I see little reason to doubt the validity of the generalized second law. (In any case, the recent arguments of Frolov and Page (1993) do not require the introduction of a local entropy current density.) If the validity of the generalized second law is accepted, then by far the most natural interpretation of the laws of black hole thermodynamics is that they simply are the ordinary laws of thermodynamics applied to a black hole. In that case, A/4 truly would represent the physical entropy of a black hole, and S' simply would be the total entropy of the universe, including contributions both from ordinary matter and from black holes. Indeed, in the absence of a complete quantum theory of gravity, it is hard to imagine how a more convincing case could be made for this conclusion.

Nevertheless, some major puzzles remain. Prominent among them are the following two: (1) Underlying ordinary thermodynamics and the usual interpretation of entropy is the idea that "time average = phase average" for general dynamical systems. In view of the nature of "time" in general relativity, it is hard to see how this notion would be applicable to a system containing a black hole, and, if it is not, what idea would replace it. In addition, the fact that a black hole cannot causally influence its exterior makes it difficult to understand the underlying mechanism by which thermal equilibrium could be achieved between a black hole and a material body. (2) Why is the entropy of a black hole so simply and directly related to its horizon area, even in the nonequilibrium case? A formula of the desired type could arise if all the degrees of freedom of a black hole were concentrated in a Planck length "skin" around the horizon. Namely, if a finite number of states are assigned to each Planck volume in this region, then the logarithm of the total number of states would be proportional to A. Some ideas for how to derive such a formula for entropy have been proposed by Sorkin and collaborators (see Bombelli et al. (1986), and references cited therein; see also 't Hooft (1991, 1992)). However, these ideas run counter to the notion in classical general relativity of the black hole horizon as being a globally defined, mathematical surface, possessing no local, physical significance, and thus providing a very poor candidate for where the true dynamical degrees of freedom of a black hole should lie.

Further investigation of these issues may well represent our best opportunity to gain further insight into the nature of quantum gravity.

## 7.3 Evaporation of Black Holes and Loss of Quantum Coherence

Another striking ramification of the Hawking effect arises from consideration of "back-reaction" effects. In the (fixed, background) space-time of fig. 7.1, the energy properties of the quantum field are described semiclassically by its expected stress-energy tensor $<T_{ab}>$ (see section 4.6). Since the spacetime is static outside of the collapsing matter, the expected energy current

$$
J _ {a} = <   T _ {a b} > t ^ {b}\tag{7.3.1}
$$

is conserved in that region, where  $t^{b}$  denotes the static Killing field of the Schwarzschild geometry. However, the particle creation calculation shows that at infinity—where the spacetime is nearly flat and, hence, normal ordering with respect to the static vacuum can be used to calculate  $<T_{ab}>$ —there will be a steady nonzero flux, F, associated with  $J^{a}$ . On dimensional grounds, for a massless field this flux must be of the form

$$
\mathsf {F} = \begin{array}{c} \alpha \\ \mathsf {M} ^ {2} \end{array}\tag{7.3.2}
$$

where $\alpha$ is of order unity in Planck units. The value of $\alpha$ can be estimated from the Stefan-Boltzmann flux law, $F_{S-B} = \sigma A T^4$, with $T = 1/(8\pi M)$ and $A = 4\pi (3\sqrt{3}M)^2$, where $3\sqrt{3}M$ is the effective radius of the black hole when "light bending" is taken into account. However, since the modes predominantly contributing to the flux have wavelength comparable to the size of the black hole, the Stefan-Boltzmann law holds only approximately, and a ("physical optics") mode sum must be done to compute $\alpha$ exactly. Note that eq. (7.3.2) also will hold approximately for any field whose mass is small compared with the black hole temperature (7.1.9), but the flux for fields whose mass is much greater than the black hole temperature would be negligible.

By conservation of  $J^{a}$ , a negative energy flux equal in magnitude to (7.3.2) must flow into the black hole. Consequently, it is clear that back-reaction effects will cause the black hole to lose mass. In order to calculate these back-reaction effects in the semiclassical approximation, we would like to self-consistently solve the semiclassical Einstein equation,

$$
G _ {a b} = 8 \pi <   T _ {a b} >\tag{7.3.3}
$$

Unfortunately, for the three reasons discussed near the end of section 4.6, this has not been done. Nevertheless, on physical grounds, one would expect that for a black hole whose mass, M, is much greater than the Planck mass, $M_P = (c\hbar / G)^{1/2} \approx 10^{-5}$ gm, the back-reaction effects will be locally small near the black hole horizon and in the entire exterior region (i.e., everywhere except very near the singularity within the black hole). In that case, the spacetime geometry should be accurately represented by a locally Schwarzschild geometry in which M decreases slowly with time in accordance with eq. (7.3.2). Thus, considering, for simplicity, only the contribution from massless fields, we obtain

$$
\frac {\mathrm{d} M}{\mathrm{d} t} = - F = - \frac {\alpha}{M ^ {2}}\tag{7.3.4}
$$

which is easily integrated to yield

$$
\mathsf {M} (t) = (M _ {0} ^ {3} - 3 \alpha t) ^ {1 / 3}\tag{7.3.5}
$$

Thus, we find that a black hole should completely "evaporate" (or, at least, reach the Planck mass, at which point this calculation certainly no longer can be trusted) in the finite time  $M_{0}^{3}/3\alpha$ .

A spacetime diagram depicting the process of black hole formation and evaporation is shown in fig. 7.2, under the assumption that complete evaporation occurs. The global manner in which M decreases—i.e., the region of spacetime corresponding to a particular value of M—is indicated in this figure. It should be noted (Wald 1986) that the spacetime of fig. 7.2 contrasts sharply with that of a Vaidya solution with the same mass dependence at future null infinity. In the Vaidya solution one has an everywhere positive energy flux which is locally large near the horizon, whereas in the space-time of fig. 7.2, the energy flux is locally negative near the horizon and is locally small everywhere outside of the black hole (until the black hole reaches Planck dimensions).

One immediate, noteworthy ramification of the idea the black holes can "evaporate" due to the Hawking effect is that conservation laws for lepton and baryon number apparently can be grossly violated. Indeed, one could imagine forming a black hole with M\~M$_{\odot}$ by the collapse of a neutron star, with baryon number \~10$^{57}$. This baryon number should not leave any "imprint" upon the black hole exterior at late times, so when the black hole evaporates, it should do so in a baryon-antibaryon symmetric manner. If so, then the expected baryon number after black hole evaporation would be zero. Indeed, one would expect, in any case, that essentially all of the energy of the black hole would be radiated in particles which carry zero baryon number, since the black hole temperature is much less than the mass of any baryon until the very late stages of evaporation. Thus, in order to have the possibility of conserving baryon number in the process of black hole formation and evaporation, it would be necessary to find a mechanism which would "shut off" the Hawking radiation of photons, neutrinos, etc., with essentially 100% efficiency. It seems highly implausible that such a mechanism exists.

![](images/page_193_image_2.webp)

Figure 7.2. A conformal diagram of a spacetime in which black hole formation and evaporation occurs. Below the contour labeled "M=M0" the region exterior to the collapsing body is well approximated by the Schwarzschild geometry of the initial mass M0. In a neighborhood of each of the other contours, the spacetime geometry also is well approximated by the Schwarzschild metric, but with a smaller value of mass. The contour labeled "M=0" lies at the retarded time corresponding to the final instant of black hole evaporation. If, for simplicity, we assume that all of the Hawking radiation emerges in the form of massless particles, then the spacetime geometry will be flat above this contour.

The idea that black holes can "evaporate" gives rise to another striking ramification of the Hawking effect: the "loss of quantum coherence." To explain this phenomenon, consider, first, the behavior of the quantum field in the spacetime of fig. 7.1, in which backreaction effects are not taken into account. Our analysis in section 7.1 showed that the state of the field at late times in region I—and, in particular, the particle flux reaching infinity—must be described by a density matrix. In the S-matrix analysis, this occurred because the particles present in region I at late times are strongly correlated with particles which entered the black hole at early times. (As seen from our analysis, these correlations are closely analogous to the correlations occurring between particles in region I and II of fig. 5.1 in the Unruh effect, as described in section 5.1.) In the algebraic viewpoint, this effect may be readily understood in the following manner. Consider a Cauchy surface for the spacetime of fig. 7.1 (such as the Cauchy surface $\Sigma$ shown there) which intersects the black hole event horizon. Break up $\Sigma$ into the portions $\Sigma_{\mathrm{I}}$ and $\Sigma_{\mathrm{III}}$, which, respectively, lie outside and inside the black hole. Consider the globally hyperbolic spacetime regions int $D(\Sigma_{\mathrm{I}})$ and int $D(\Sigma_{\mathrm{III}})$, where D denotes the domain of dependence (see eq. (4.1.3)) and "int" denotes the interior of a set. (Note that $I^{+}(\Sigma_{\mathrm{I}}) \cap \text{int } D(\Sigma_{\mathrm{I}})$ consists precisely of all of region I to the chronological future of $\Sigma$.) Then the fact that in the S-matrix calculation a density matrix must be used to describe the state of the field in region I at late times corresponds simply to the fact that the restriction of the state of the field to the subalgebra associated with the region int $D(\Sigma_{\mathrm{I}})$ yields a mixed state. As discussed near the end of section 4.5, this is to be expected since the domain of determinacy of int $D(\Sigma_{\mathrm{I}})$ is not the entire spacetime. Even if the state on the entire Weyl algebra is taken to be pure, correlations of the field should occur between the regions int $D(\Sigma_{\mathrm{I}})$ and int $D(\Sigma_{\mathrm{III}})$—i.e., between the regions outside and inside the black hole at "time" $\Sigma$.

Consider, now, the spacetime of fig. 7.3, in which back-reaction causes the black hole to "evaporate." In the S-matrix approach, the particles propagating out to infinity again will be described by a density matrix for the same reason as in the spacetime of fig. 7.1: The particles propagating to infinity are correlated with particles which enter the black hole. As in the previous case, particle creation and scattering will be described by an ordinary S-matrix, provided that the particles which propagate into the black hole are represented in the "out" Hilbert space. However, an important difference occurs in the spacetime of fig. 7.3: The black hole disappears from the spacetime, so at late times, the "entire" state of the field is mixed. Thus, if one takes the "out"

![](images/page_195_image_2.webp)

Figure 7.3. A conformal diagram illustrating the phenomenon of loss of quantum coherence in a spacetime in which black hole evaporation occurs.

Hilbert space to be the Fock space associated with particles propagating out to infinity at late times, one cannot describe particle creation and scattering by an ordinary S-matrix, since an initial pure state will evolve to a final density matrix. (However, a "superscattering matrix" can be used to describe this scattering; see Hawking (1976) and Wald (1980) for further discussion.) This is the phenomenon of "loss of quantum coherence."

In the algebraic viewpoint, this phenomenon can be understood as follows. Consider the hypersurface, $\Sigma_{2}$, of fig. 7.3, corresponding to a "time" after which the black hole has evaporated. Then int $D(\Sigma_{2})$ includes the "entire future" of the spacetime. However, the domain of determinacy, $\mathfrak{D}$ (int $D(\Sigma_{2})$), of int $D(\Sigma_{2})$ fails to be the entire spacetime, since, in particular, it does not include any portion of the black hole region. Hence, as discussed above, it should not be surprising that the restriction of a pure state, $\omega$, to the subalgebra associated with the region int $D(\Sigma_{2})$ should be mixed, since correlations of the field will occur between this region and the interior of the black hole. On the other hand, the domain of determinacy of the hypersurface $\Sigma_{1}$ plausibly will be the entire spacetime (see Wald (1984b)). In that case, the "evolution" of the state from "time" $\Sigma_{1}$ to "time" $\Sigma_{2}$ will correspond to the restriction of the state from the Weyl algebra of the entire spacetime to the Weyl algebra for int $D(\Sigma_{2})$. Hence, one will obtain evolution from a pure state to a mixed state.

This evolution from a pure state to a mixed state is commonly regarded as corresponding to a serious breakdown of quantum theory. I do not share this view. Exactly the same sort of phenomenon occurs for a massless quantum field in flat spacetime if one considers its evolution from an initial Cauchy hypersurface, $\Sigma_{1}$, (such as a hyperplane) to a final hypersurface, $\Sigma_{2}$, (such as a hyperboloid) which fails to be a Cauchy surface for Minkowski spacetime (see fig. 7.4). In this case, the field in int $D(\Sigma_{2})$ will be correlated with radiation propagating out to infinity rather than radiation propagating into a black hole but the consequence is the same: the final state will be mixed even if the initial state is pure. Thus, again there is a "loss of quantum coherence." Scattering cannot be described using an ordinary S-matrix, and a superscattering matrix must be employed. In both this case and the case of the evaporating black hole, this phenomenon is entirely attributable to the failure of the "final" hypersurface, $\Sigma_{2}$, to be a Cauchy surface, so that the "final state" does not provide a complete description of the "full state" of the field. Thus, in both cases the "breakdown" of ordinary S-matrix scattering is directly attributable to the incompleteness of the characterization of the field in terms of its final state. It should be emphasized that there is no corresponding "breakdown" in any of the local laws governing the behavior of the quantum field. In particular, in both cases all local conservation laws will continue to hold and no qualitatively new phenomena will be seen by any family of observers making measurements over a compact region of spacetime.

![](images/page_196_image_4.webp)

Figure 7.4. A spacetime diagram showing a hyperplane, $\Sigma_{1}$, and a hyperboloid, $\Sigma_{2}$, in Minkowski spacetime. Evolution from $\Sigma_{1}$ to $\Sigma_{2}$ results in a loss of quantum coherence similar to that occurring in fig. 7.3.

Nevertheless, although the above semiclassical description of the phenomenon of loss of quantum coherence in black hole formation and evaporation does not correspond to any breakdown in the ordinary local dynamical laws of quantum field theory, it does suggest the possibility that these local laws might be significantly modified when quantum gravity itself is taken into account. Namely, if we grant that, under appropriate circumstances, "real" black holes can form and evaporate in quantum gravity, one might expect that, under all circumstances, "virtual" black holes should have a nonzero amplitude to "mediate" processes in which a pure state evolves to a mixed state. In that case, the effective, "macroscopic" (compared with the Planck scale) local dynamical laws for a quantum field might well yield a nonzero probability for evolution from a pure to mixed state. However, there appear to be some serious difficulties with formulating causal and energy conserving local evolution laws in which pure states locally evolve to mixed states (Banks, Susskind, and Peskin 1984). Thus, in this sense, there appears to be a potential conflict between the the phenomenon of black hole evaporation and the existence of acceptable local evolution laws in ordinary quantum field theory.

My own view is that serious potential conflicts with the usual properties of local evolution laws in quantum theory are inherently present in any quantum theory of gravity (i.e., any theory in which the spacetime metric is treated as a quantum field), whether or not the theory admits black holes. In particular, if the spacetime metric is not treated classically, there should be "fluctuations" possible in the local light cone structure (which, presumably, would be large at the Planck scale), so the causal relationships between events will not be well defined. Presumably, this should give rise to a (small) nonzero probability for acausal propagation in the effective, "macroscopic" local dynamical laws in quantum field theory. The key point is that, at present, one can at best make guesses about the true, fundamental character of dynamical evolution in a quantum theory of gravity, and any proposed quantum theory of gravity will face major challenges in attempting to account for how the ordinary, local, dynamical laws of quantum field theory in a classical spacetime emerge from the fundamental dynamics. The inclusion of phenomena in quantum gravity corresponding to black hole formation and evaporation does not, in my view, significantly enhance this challenge.

Nevertheless, the loss of quantum coherence predicted to occur in the process of black hole formation and evaporation by the above semiclassical arguments is a remarkable phenomenon—which, indeed, might provide some important clues to the fundamental nature of dynamics in quantum gravity—so it is of interest to critically examine the assumptions which lead to this prediction to see if there exists a plausible means by which the conclusion might be evaded. If we exclude radical proposals which introduce new physics well before the spacetime curvature reaches the Planck scale, there appear to be only two basic alternative models of the evaporation process in which "loss of quantum coherence" does not occur:

(1) A Planck mass "remnant" of the black hole remains which has sufficiently many states to contain all of the "correlated information" of the evaporation process. The field outside the remnant is described by a highly mixed state as above, but the total state of the field remains pure.

(2) The correlations between particles emitted at early times and the quantum state of the black hole are somehow transferred, as the black hole evaporates, to particles which are emitted at later times. This could occur in either of the following two ways: (a) Most of the correlated information emerges when the black hole has reached Planck dimensions. (b) The correlated information emerges gradually, as the black hole slowly evaporates. In either of these subcases, the black hole evaporates completely in the manner described above, but the final state of the field is pure.

In my view, possibility (1) is highly implausible, since the initial black hole could be arbitrarily large, so the Planck mass remnant would have to admit arbitrarily many internal states in order to correlate with the emitted particles. The arbitrarily large number of internal states thereby required would seem to be in sharp conflict with the formula (7.2.1) for black hole entropy, which suggests that a black hole of Planck dimensions should have \~1 internal state. In addition, unless the remnant and its internal states are observable, possibility (1) actually would not be physically distinguishable from a model where true loss of quantum coherence occurs.

Possibility (2a) also suffers from the fact that it would require a black hole of Planck dimensions to have an arbitrarily large number of internal states. In addition, this black hole would be required to emit matter in a state of enormous entropy, but with only $\sim M_P \sim 10^{-5}$ gm total energy. In order to do this, it presumably would be necessary to distribute the energy in the form of massless particles of arbitrarily long wavelength. It seems difficult to imagine a mechanism by which an object of size $\sim I_P \sim 10^{-33}$ cm could efficiently emit particles of arbitrarily long wavelength.

Possibility (2b) probably is the most plausible of the alternative possibilities. Indeed, this is the manner in which an ordinary material body—initially in a pure state—would cool to T = 0 by emission of photons: The photons emitted at early times are correlated with the atoms which emitted them, and these correlations are then gradually transferred to the photons emitted at later times. However, there is a crucial difference between an evaporating black hole and an ordinary hot body. When the black hole is much larger than the Planck size, a classical description of the spacetime geometry outside of the black hole should be an excellent approximation. However, in that case, information about the state of the field inside the black hole cannot causally propagate outside the black hole. Thus, unlike the case of a hot body, it is difficult to imagine a mechanism so efficient that it would restore all of the correlations and yet not produce a gross violation of causality.

Indeed, the difficulties which arise with arguments along the lines of possibility (2b) are greatly magnified if one considers the evaporation process for a large black hole formed by the collapse of a subsystem of quantum matter which is in a highly mixed state, but is correlated with distant matter in the universe, so that the initial state of the complete system is pure. For example, suppose that we start with a pure state of matter corresponding to a large collection of pairs of spin-1/2 particles, each of which is in a spin-0 state, so that the spin of the first particle in each pair is perfectly anti-correlated with the spin of the second. We now build a star of mass M out of the collection of "first particles" in each pair, and disperse the "second particles" to distant regions of the universe. We then allow this star to collapse to a black hole. For sufficiently large M, this black hole will form at a stage in which all the usual local measures of the importance of quantum effects (energy density of matter, spacetime curvature, etc.) are negligibly small. The matter will rapidly plunge into the deep interior of the black hole (where, classically, it is predicted to disappear into a spacetime singularity). In order for the black hole to evaporate in such a way that the final state is pure, it is necessary that the emitted Hawking radiation be strongly correlated with the spin states of the distant matter. In order for this to be possible, it seems necessary that either the collapsing matter must exert a (highly acausal) influence on the particle creation process from deep inside the black hole, or that it somehow must leave an imprint on the spacetime structure exterior to the black hole which is so powerful that it affects the particle creation process in such a way as to restore all of the initial correlations with the distant matter. It seems very difficult to imagine a mechanism by which either of these alternatives could occur with the efficiency needed to produce a final pure state—or, if there were such a mechanism, why its effects would not easily be seen in (nearly) flat spacetime physics.

Thus, in my view, by far the most plausible outcome of the particle creation process is that the black hole evaporates completely and that an initially pure state evolves to mixed state. Nevertheless, a completely definitive determination of the behavior of an evaporating black hole will not be available until a complete calculation—taking into account all back-reaction and quantum effects—can be done. Such a complete calculation would require, of course, a complete formulation of a quantum theory of gravity, so there is little prospect that such a calculation can be undertaken in the foreseeable future. However, a semiclassical back-reaction calculation within the framework described at the end of section 4.6 could, at least, provide an important first step toward such a calculation, and should provide a strong indication as to whether the basic picture of the evaporation process described above is correct. Unfortunately, for the reasons discussed at the end of section 4.6, even such a semiclassical analysis does not appear to be a feasible undertaking at the present time.

A natural approach to dealing with this situation is to consider a simpler "toy theory" in which at least the semiclassical analysis could be undertaken. Ordinary general relativity in fewer than four dimensions is dynamically trivial, and thus is not a suitable candidate for such a theory. However, the addition of a "dilaton" scalar field to lower dimensional general relativity results in a theory which is dynamically nontrivial, but still appears to mimic many of the features of four-dimensional general relativity. Recently, investigations of black hole evaporation have been undertaken (Callen et al. 1992) on a field theory model in two-spacetime-dimensions in which the dynamical variables consist of a Lorentz metric, $g_{ab}$, a dilaton scalar field, $\psi$, and an ordinary scalar field, $\phi$. The ("string inspired") action of the theory is taken as

$$
S = \frac {1}{2 \pi} \int d ^ {2} x \sqrt {- g} \left\{e ^ {- 2 \psi} [ R + 4 \nabla_ {a} \psi \nabla^ {a} \psi + 4 \Lambda^ {2} ] - \frac {1}{2} \nabla_ {a} \phi \nabla^ {a} \phi \right\}\tag{7.3.6}
$$

where $\Lambda$ is a "cosmological constant". Classically, the field equations derived from this action admit solutions with spacetime structure analogous to fig. 7.1, which describe the gravitational collapse of the matter field $\phi$ to form a black hole. Furthermore, classically, there exist laws of black hole mechanics in this theory which are completely analogous to the general relativistic laws discussed in section 6.2 (Frolov 1992). Thus, this theory would appear to provide a suitable testing ground for ideas on the quantum behavior of black holes. Of course, there is no guarantee that the semi-classical (or fully quantum) behavior of this or similar models will yield an accurate description of the four-dimensional theory.

If one treats $\phi$ as a (linear) quantum field propagating in a classical, background spacetime corresponding to the formation of a black hole by gravitational collapse, then the same analysis as given in section 7.1 for ordinary general relativity shows that Hawking radiation will result. One may then investigate the semiclassical back-reaction effects of the Hawking radiation in this model by dynamically evolving the classical fields, $g_{ab}$ and $\psi$, and the quantum field $\phi$ via the analog for this model of the semiclassical Einstein equation (7.3.3). Remarkably, the three formidable difficulties of the semiclassical Einstein equation in four dimensions discussed in section 4.6 either do not occur or are significantly alleviated in this model.

First, in two dimensions there is no analogous "local curvature ambiguity" in the expected stress energy, $<T_{ab}>$, of the scalar field. This can be understood from the fact that in two dimensions, $<T_{ab}>$ should have dimension (length)$^{-2}$, so the appropriate "local curvature terms" would have to be linear in the curvature. However, since the Einstein tensor vanishes identically in two dimensions, no conserved local curvature terms of the correct dimension exist.

Secondly, for essentially the same reason, $<T_{ab}>$ contains derivatives of the metric only up to second (rather than fourth) order, and thus does not drastically alter the second order differential character of the classical equations. Hence, the semiclassical evolution equations of this model are better behaved mathematically than their four-dimensional counterparts. In particular, the equations should not admit any new, spurious, "runaway" solutions.

Third, for the case occurring in this model of a massless Klein-Gordon field—which is conformally invariant in two dimensions— $<T_{ab}>$  is easily computed in a general curved background. (This computation is greatly facilitated by the fact that an arbitrary curved spacetime is locally conformally flat in two dimensions.) Furthermore, for the "in" vacuum state,  $<T_{ab}>$  is given by a simple formula which is local in the conformal factor (see, e.g., Wald (1978b) for further details). Thus, in this model, the semiclassical evolution equations are simply local partial differential equations of the same differential order as in the classical theory.

However, it turns out that the new terms in the semiclassical equations arising from $<T_{ab}>$ do change the character of the evolution equations sufficiently that situations can arise where the fields are nonsingular but their dynamical evolution is not well defined. Nevertheless, this difficulty can be treated by the imposition of appropriate boundary conditions, and in addition, modifications of the original model (7.3.6) also can be considered which make it possible to solve the semiclassical equations analytically (Russo et al. 1992). The spacetime structure and quantum field behavior of the solutions thus obtained yield a picture of black hole evaporation consistent with the above discussion in the sense that it is found that the black hole radiates most of its mass in Hawking radiation (at which point the semiclassical approximation should break down), and no restoration of correlations occurs by this stage. Of course, if the restoration of correlations were to occur, one would not necessarily expect it to occur within the context of the semiclassical approximation, so it would be of considerable interest to study these "toy models" beyond the semiclassical approximation. Such investigations are presently being pursued, and one may hope that they will yield some further insights into the nature of black hole evaporation.