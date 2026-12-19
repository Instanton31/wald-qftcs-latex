# Quantum Field Theory in Curved Spacetime and Black Hole Thermodynamics

> Robert M. Wald (1994) — MinerU 4.4.6 本地解析产物（`--tier standard --ocr-mode ocr`）
> 注：仅限个人学习与检索参考；原书受版权保护。


<!-- ===== 00_frontmatter | PDF pages 9-15 | Contents, Preface, Notation (vii-xiii) ===== -->

- Preface ix
- Notation, Conventions, and Terminology xii
- 1 Introduction and Overview 1
- 1.1 The Formulation of Quantum Field Theory in Curved Spacetime 1
- 1.2 Classical Black Hole Thermodynamics 6
- 1.3 The Hawking Effect and Its Ramifications 8
- 2 Quantum Mechanical Preliminaries 10
- 2.1 Classical Dynamics of Particle Systems 10
- 2.2 Quantum Mechanics 17
- 2.3 Harmonic Oscillators 21
- 3 Quantum Fields in Flat Spacetime 31
- 3.1 Basic Construction 31
- 3.2 Reformulation 35
- 3.3 Particle Interpretation 46
- 4 Quantum Fields in Curved Spacetime 53
- 4.1 Curved Spacetimes; Global Hyperbolicity 54
- 4.2 Construction of Quantum Field Theory in a Curved Spacetime 57
- 4.3 Quantum Field Theory in Stationary Spacetimes 61
- 4.4 Unitary Equivalence; the S-Matrix 66
- 4.5 The Algebraic Approach 73
- 4.6 The Stress-Energy Tensor 85
- 4.7 Other Linear Fields 100
- 5 The Unruh Effect 105
- 5.1 The Unruh Effect in Flat Spacetime 106
- 5.2 Killing Horizons 118
- 5.3 The Unruh Effect in Curved Spacetimes 123

## viii CONTENTS

6 Classical Black Hole Thermodynamics 133  
6.1 Classical Black Holes and the Area Theorem 133  
6.2 The Laws of Black Hole Mechanics 139

7 The Hawking Effect 151  
7.1 Particle Creation by Black Holes 152  
7.2 The Generalized Second Law 163  
7.3 Evaporation of Black Holes and Loss of Quantum Coherence 175

Appendix: Some Basic Definitions and Constructions Pertaining to Hilbert Spaces 188  
A.1 Some Basic Definitions 188  
A.2 Some Basic Constructions 190  
A.3 Index Notation 192

References 195  
Notation Index 201  
General Index 203

The subject of quantum field theory in curved spacetime is the study of the behavior of quantum fields propagating in a classical gravitational field. It is used to analyze phenomena where the quantum nature of fields and the effects of gravitation are both important, but where the quantum nature of gravity itself is assumed not to play a crucial role, so that gravitation can be described by a classical, curved spacetime, as in the framework of general relativity. Its two applications of greatest interest are to phenomena occurring in the very early universe and to phenomena occurring in the vicinity of black holes. During the past twenty-five years such phenomena have been explored theoretically, and some unexpected and intriguing results have been obtained. Most prominent among these was the discovery by Hawking that particle creation occurs in the vicinity of black holes. As a direct consequence, a deep connection was obtained between the laws of black hole physics and the ordinary laws of thermodynamics. The Hawking effect and its implications are probably the most valuable clues we have, at present, as to the fundamental features that a quantum theory of gravity is likely to possess.

A student or researcher wishing to learn these developments faces a number of impediments. In my view, the most serious among these is the fact that the standard treatments of quantum field theory in flat spacetime rely heavily on Poincaré symmetry (usually entering the analysis implicitly via plane-wave expansions) and interpret the theory primarily in terms of a notion of "particles". Neither Poincaré (or other) symmetry nor a useful notion of "particles" exists in a general, curved spacetime, so a number of the familiar tools and concepts of field theory must be "unlearned" in order to have a clear grasp of quantum field theory in curved spacetime.

One of the main goals of these lecture notes is to provide a coherent, pedagogical introduction to the formulation of quantum field theory in curved spacetime. We begin with a treatment of the ordinary, one-dimensional, quantum harmonic oscillator and logically progress, through the construction of quantum field theory in flat spacetime, to the possible constructions of quantum field theory in curved spacetime, and, ultimately, to the algebraic formulation of the theory. It is my hope that this presentation will help disentangle the essential features of the theory from some inessential ones (such as a particle interpretation), and that it will help clarify the relationships between the various different approaches that have been taken toward the formulation of the theory.

The other main goal of these lecture notes is to provide a comprehensive, up-to-date account of the Unruh effect, the Hawking effect, and some of the ramifications of the Hawking effect, particularly with regard to black hole thermodynamics. Although the key results on these topics were obtained in the 1970's, they remain an active area of current research.

The reader should be made aware that it has not been my goal to present a balanced, comprehensive review of all research on quantum field theory in curved spacetime. In particular, it should be noted that, with the exception of some brief discussion of quantum field effects in deSitter spacetime (see section 5.3), there is very little discussion relating to the applications of the theory to cosmology.

In writing these notes, I have assumed that the reader has a knowledge of classical general relativity comparable to the level of a one-term, graduate, introductory course. This amounts to assuming that the reader is comfortable with the notion of spacetime as a manifold together with a Lorentz signature metric, and is familiar with such concepts as tensor fields, covariant derivatives, and geodesics. An introduction to the needed "advanced topics" of global hyperbolicity, Killing horizons, and black holes is given in these notes in a basically self-contained manner.

I also have assumed that the reader has a knowledge of quantum field theory comparable to the level of an introductory graduate course. In principle, only a basic knowledge of ordinary quantum mechanics actually should be necessary, since quantum field theory in flat spacetime is developed ab initio in these notes. Indeed, for some of the discussion, it may be more useful for the reader not to have had a prior knowledge of standard presentations of quantum field theory. However, readers who are entirely unfamiliar with concepts such as Fock space, annihilation and creation operators, etc., may have a relatively difficult time reading portions of these notes.

I wish to thank Steve Fulling and Ted Jacobson for reading the entire manuscript with great care, and making many valuable suggestions for improvements. Similar thanks are due Rainier Verch for reading chapter 4, and I also wish to thank Bernard Kay for a number of helpful comments. I am greatly indebted to Miles Blencowe for carefully proofreading the entire manuscript and suggesting some improvements in the exposition. Chapters 2, 3, and 4 of these notes as well as parts of chapters 5 and 7 correspond closely to my lectures presented at the 1992 Les Houches School on Gravitation and Quantization. I wish to thank Elsevier Science Publishers for waiving any time restrictions on my use of this material from my Les Houches lectures. Support from NSF grant PHY-9220644 to the University of Chicago also is gratefully acknowledged.

# Notation, Conventions, and Terminology

Our notation and conventions for spacetime quantities follow Wald (1984a). In particular, we choose metric signature -+++ and employ the abstract index notation for tensor fields on spacetime used in that reference. In a few places (particularly in sections 3.3 and 4.4) we also shall employ a similar abstract index notation for elements of the tensor products of Hilbert spaces. The rules for this index notation are explained in Appendix A.3. Since our use of the index notation for tensors over Hilbert spaces is quite limited and takes place in a context where no confusion with spacetime tensors should occur, we shall use lower case latin letters for the abstract indices of tensors in both the Hilbert space and spacetime cases.

A number of special symbols defined in the book are used frequently but are not always redefined whenever they appear. For the convenience of the reader, a notation index of these symbols—which provides a brief definition of each symbol as well as the page number on which it is defined—can be found at the end of the book.

One point of terminology should be mentioned here. The term "vacuum state" has a number of independent connotations. One such connotation is that of being a ground state (i.e., a state of minimum energy) with respect to some notion of "time translations". The standard vacuum state of free quantum field theory in Minkowski spacetime has this property, and the "vacuum states" for stationary spacetimes that will be constructed in section 4.3 also are ground states. However, in a general, nonstationary, curved spacetime there is no preferred notion of "time translations", and, in general, no useful notion of a "ground state" exists. Another connotation of the term "vacuum state" (for the quantum field theory of a linear field) is one where the correlation functions of the field correspond to having "Gaussian fluctuations"; equivalently, all the "truncated n-point functions" of the field vanish. This notion makes sense in a general, curved spacetime; in the algebraic approach, it corresponds to the notion of a "quasi-free state" (see section 4.5). Yet a third connotation of "vacuum state" is that of a particular vector in a Fock space constructed from a one-particle Hilbert space comprised by a suitably chosen complex subspace of solutions to the classical field equations. Such "vacuum states" automatically have vanishing truncated n-point functions (i.e., they are automatically quasi-free) and, in addition, are pure states in the sense defined in section 4.5; conversely, any pure quasi-free state arises as the "vacuum vector" in a suitable Fock space construction. This third notion of a "vacuum state" is the one used by most researchers in quantum field theory in curved spacetime, and I shall employ this terminology here. Thus, in these notes, the term "vacuum state" means, in the algebraic language, a "pure, quasi-free state".


<!-- ===== 01_ch1_intro | PDF pages 17-25 | Chapter 1: Introduction and Overview (1-9) ===== -->

## 1 Introduction and Overview

The main goals of these notes are (i) to present a mathematically precise formulation of the theory of quantum fields in curved spacetime, (ii) to present some of the principal results of the theory—particularly the Unruh and Hawking effects—and (iii) to discuss, in depth, some of the ramifications of the Hawking effect, particularly with regard to the remarkable analogy between the laws of black hole physics and the laws of thermodynamics. In this chapter, we give a brief introduction to these ideas and give an overview of the contents of these notes.

## 1.1 The Formulation of Quantum Field Theory in Curved Spacetime

In quantum field theory in curved spacetime, one treats gravitation classically, as in the framework of general relativity. Thus, spacetime structure is described by a manifold, M, on which is defined a classical, Lorentz signature metric,  $g_{ab}$ . One thereby avoids confronting the fundamental difficulty of how to formulate quantum field theory without a classical background metrical (and causal) structure of spacetime. The matter fields propagating in this classical spacetime are then treated as quantum fields, in the same sort of manner as in the theory of a charged scalar (or Dirac) field propagating in an external electromagnetic field. As we shall see, for linear fields in curved spacetime, a fully satisfactory, mathematically rigorous theory can be constructed.

One expects that quantum field theory in curved spacetime should have only a limited range of validity. In particular, it certainly should break down—and be replaced by a quantum theory of gravitation coupled to matter—when the spacetime curvature approaches Planck scales. Of course, the precise criteria for the validity of quantum field theory in curved spacetime will be known only when the ultimate theory of quantum gravity is available. Nevertheless, one would expect that its range of validity should include a wide variety of phenomena of interest, such as particle creation near a black hole whose Schwarzschild radius is much greater than the Planck length.

The difficulties involved in explaining the formulation of quantum field theory in curved spacetime to a reader familiar with standard treatments of quantum field theory in flat spacetime is somewhat analogous to the difficulties involved in explaining general relativity to a reader familiar with special relativity in the manner in which it normally is formulated—where primary emphasis is placed upon the existence of global families of inertial observers and the relationships between these families described by Poincaré transformations. Neither the notion of global inertial observers nor Poincaré transformations generalize in a meaningful way to curved spacetime. However, when one recognizes that the structure of spacetime in special relativity is most naturally and simply described by a flat spacetime metric—and that the existence of global families of inertial observers may be viewed as a secondary consequence of the presence of this flat metric—the transition to the framework of general relativity is straightforward: One simply allows the spacetime metric to be curved.

In a similar manner, in quantum field theory in flat spacetime, the Poincaré group plays a key role in picking out a preferred vacuum state and defining the notion of a "particle". In the past, much attention has been devoted to the issue of how to generalize the notion of "particles" to curved spacetime. One of the key points which will be emphasized by our presentation here is that this issue is irrelevant to the formulation of quantum field theory in curved spacetime—in much the same manner as the issue of how to generalize the definition of global inertial coordinates to curved spacetime is irrelevant to the formulation of general relativity. Quantum field theory is a quantum theory of fields, not particles. Although in appropriate circumstances a particle interpretation of the theory may be available, the notion of "particles" plays no fundamental role either in the formulation or interpretation of the theory.

In these notes, we shall present quantum field theory directly as a theory resulting from applying the principles of quantum theory to a classical field system. We thereby shall circumvent the usual convoluted historical and pedagogical route toward the construction of quantum field theory, wherein one first pretends that one is constructing the theory of a relativistic particle, then recognizes difficulties with that theory, and then cures these difficulties via "second quantization." In this manner, it will be clear from the outset that the fundamental observables of the theory are field amplitudes and momenta. As we shall see, in flat spacetime—and, more generally, in a curved stationary spacetime—a natural particle interpretation will emerge when we couple the field to a simple model quantum mechanical system (i.e., a "particle detector") and investigate the effects of the interaction. In curved spacetimes which are asymptotically stationary in the past and/or future, natural particle interpretations are also available in these asymptotic regions. However, in other circumstances, the notion of "particle" is, at best, of very limited utility.

The quantum theory of a field system differs from the quantum theory of a particle system primarily in that a field system has infinitely many degrees of freedom. Now, for a system with finitely many degrees of freedom, the "kinematical structure" of the theory is entirely determined by the canonical commutation relations for the position and momentum operators. More precisely, as we shall review in section 2.2, the Stone-von Neumann theorem implies that these canonical commutation relations determine uniquely (up to unitary equivalence) a choice of Hilbert space $\mathfrak{F}$ and a choice of self-adjoint operators on $\mathfrak{F}$ corresponding to the position and momentum observables. However, the Stone-von Neumann theorem does not hold for a field system, which has infinitely many degrees of freedom. As we shall see explicitly in section 4.4, infinitely many unitarily inequivalent, irreducible representations of the canonical commutation relations exist in quantum field theory.

In flat spacetime, Poincaré symmetry is used to pick out a preferred representation. This selection of a preferred representation is mathematically equivalent to a selection of a preferred "vacuum state", which, in turn, is mathematically equivalent to the selection of a preferred definition of the notion of "particles" in the theory. However, as already indicated above, in a general curved spacetime, there does not appear to be any preferred notion of "particles." Indeed, for a noncompact space, in cases where natural notions of "particles" are available in both the asymptotic past and the asymptotic future, the representations of the canonical commutation relations corresponding to these two notions will, in general, be unitarily inequivalent. (An analogous phenomenon occurs in the "infra-red catastrophe" of quantum electrodynamics.) Thus, it might appear that there exists a fundamental difficulty in formulating quantum field theory in curved spacetime.

This apparent difficulty is cured by formulating the theory via the algebraic approach. In essence, the algebraic approach allows one to consider—on an equal footing—all states arising in all the different (i.e., unitarily inequivalent) Hilbert space constructions of the theory. In this manner, the theory can be formulated in a clear, mathematically precise, manner without requiring at the outset that one pick a preferred representation of the canonical commutation relations, and, in particular, without requiring one to define a preferred notion of "particles".

In our development of quantum field theory in curved spacetime, it is essential that we distinguish between "universal" elements of the theory—which carry over without essential change from flat spacetime to curved spacetime—from those elements of quantum field theory in flat spacetime which rely on Poincaré symmetry to pick out a preferred representation of the canonical commutation relations. These latter elements generalize in a natural way only to very special curved spacetimes (in particular, stationary spacetimes), and they play no essential role when the theory is reformulated via the algebraic approach. In effect, the "plane-wave expansions" used in standard textbook treatments of quantum field theory in flat spacetime mix together these different elements. Hence, in these notes, we will devote considerable attention to formulating quantum field theory in flat spacetime in a way that disentangles these elements.

In our treatment of quantum field theory, we will focus attention on the case of a real, linear, scalar field. However, we will formulate all the basic ideas so that they will carry over without any essential change to all real, linear bosonic fields. The minor modifications needed to treat complex, linear, bosonic fields will be briefly discussed in section 4.7. The modifications needed to formulate the theory of linear fermionic fields consist, in essence, of several key sign changes, and we also shall describe these in section 4.7. However, with the exception of a few remarks, nonlinear (i.e., self-interacting) fields will not be treated in these notes.

Historically, the first key issue to stimulate the development of quantum field theory in curved spacetime was that of particle creation produced by the expansion of the universe near the "big bang". The basic framework and structure of quantum field theory in curved spacetime emerged by the late 1960's from the analyses of this phenomenon by Parker (1969) and others. The development of quantum field theory in curved spacetime then received enormous further impetus from the discovery by Hawking (1975) that black holes radiate as blackbodies due to particle creation. Many investigations related to quantum field theory in curved spacetime were undertaken in the mid-to-late 1970's. (A comprehensive summary of much of this work can be found in the book of Birrell and Davies (1982) and a more up-to-date review with more emphasis on mathematical and foundational issues can be found in Fulling (1989).) Although the level of intensity of effort has declined considerably since then, research on quantum field theory in curved spacetime has continued. In particular, research on some key issues related to the Hawking effect remains active, although some of this work extends beyond the borders of quantum field theory in curved spacetime.

The mathematically rigorous formulation of quantum field theory in curved spacetime is based mainly on the work of Segal (1963, 1967) and others on the general theory of linear dynamical systems and on the algebraic approach to field theory initiated by Haag and Kastler (1964) (see Haag (1992) for a recent comprehensive review). Most of the elements of this body of work which do not make explicit reference to the Poincaré group can be taken over directly to quantum field theory in curved spacetime. Some new issues which arise in quantum field theory in curved spacetime involve the definition of the stress-energy tensor of the quantum field and the specification of a preferred class of states on which the stress-energy is defined. Research on some mathematical questions raised by these issues continues to be pursued.

It is worth noting that most of the available treatments of quantum field theory in curved spacetime either are oriented strongly toward mathematical issues (and deal, e.g., with C\*-algebras, KMS states, etc.) or are oriented toward a concrete physical problem (and deal, e.g., with particular mode function expansions of a quantum field in a certain spacetime). An important goal of these notes is to bridge some of the gap that exists between these two approaches to the subject.

We shall begin in the next chapter with some preliminaries on the quantum theory of particle systems, i.e., systems with finitely many degrees of freedom. (Some mathematical preliminaries on Hilbert spaces are given in the Appendix.) In chapter 3 we shall develop the theory of a free Klein-Gordon scalar quantum field in flat spacetime. The generalization of this construction to globally hyperbolic, curved spacetimes then will be given in chapter 4. In that chapter, we also will analyze in detail the issue of the unitary equivalence of different constructions. This issue is of direct mathematical importance with regard to the formulation of the theory and also is of direct physical importance for the calculation of the S-matrix—describing particle creation and scattering—in situations where asymptotic notions of "particles" exist. The formulation of quantum field theory in curved spacetime via the algebraic framework then will be presented in section 4.5. In section 4.6 we shall give an analysis of the expected stress-energy tensor of a quantum field and discuss how "back-reaction" is treated in the theory. The "Hadamard condition" on states will be introduced in the course of this analysis. Chapter 4 concludes with a brief discussion of how the construction of the quantum theory of a scalar field in curved spacetime can be generalized to other linear boson and fermion fields.

The remainder of these notes will be devoted to applications of quantum field theory in curved spacetime to the analysis of phenomena related to the "Hawking effect" of particle creation by black holes. In chapter 5, we shall explain how it happens that a uniformly accelerating observer in flat spacetime "feels himself" to be immersed in a thermal bath of particles when the quantum field is in its vacuum state. The generalization of this "Unruh effect" to curved spacetime also is presented in chapter 5. Chapter 6 lays the groundwork for a discussion of the Hawking effect by presenting some key results in the classical theory of black holes, particularly the laws of black hole mechanics. Finally, in chapter 7 we present a derivation of the Hawking effect and discuss its ramifications.

We now give a brief introduction to the key issues and ideas contained in chapters 5, 6, and 7.

## 1.2 Classical Black Hole Thermodynamics

In physical terms, a "black hole" is a region where gravity is so strong that nothing—not even light—can escape. A mathematically precise definition of a black hole can be given for a spacetime which is asymptotically flat: Any events in the spacetime which do not lie to the past of the family of all observers who remain in the (nearly flat) asymptotic region for all time are said to be contained within a black hole. The boundary of a black hole is called its event horizon.

A theorem of Schoen and Yau (1983) asserts that a trapped surface must form whenever a sufficiently large quantity of matter is compacted into a sufficiently small region. It then follows from the singularity theorems of classical general relativity (see, e.g., Hawking and Ellis (1973)) that a spacetime singularity must occur. As we shall discuss further in section 6.1, the cosmic censorship conjecture asserts that any singularity produced in this manner must be hidden within a black hole, i.e., the complete gravitational collapse of a star or other body will always result in a black hole rather than a "naked singularity". Although there remains little direct evidence concerning the validity of this conjecture within classical general relativity, most researchers believe that it holds, and, hence, that black holes are physically relevant objects, describing the endpoint of gravitational collapse.

The theory of black holes in classical general relativity was largely developed in the late 1960's and early 1970's. A number of remarkable results were obtained. In particular, it was shown that stationary (i.e., "time-independent") black holes with a "non-degenerate" horizon in Einstein-Maxwell theory (i.e., general relativity with no matter fields present except source-free electromagnetic fields) are uniquely determined by only three parameters: mass, angular momentum, and charge. (See, e.g., Wald (1984a) for a summary of these uniqueness theorems.) In addition, it was shown that energy can be extracted from stationary black holes which are rotating or charged. However, perhaps the most remarkable result obtained in these investigations was the discovery of a close mathematical analogy between certain laws of "black hole mechanics" and the ordinary laws of thermodynamics (Bardeen et al, (1973)). In this analogy, the mass of the black hole plays the role of the energy of a thermodynamic system, its surface gravity plays the role of temperature, and the area of its event horizon plays the role of entropy. Chapter 6 is primarily devoted to deriving the laws of black hole mechanics in classical general relativity.

A hint that the analogy between the laws of black hole mechanics and thermodynamics might extend beyond a formal, mathematical similarity is contained in the fact that the quantities appearing in one pair of mathematical analogs—namely, black hole mass and thermodynamic energy—are, in fact, physically analogous: In general relativity, the mass of a black hole is the same quantity as its total energy. However, the physical relationship breaks down beyond this point in classical theory, since, clearly, the physical temperature of a black hole in classical general relativity is absolute zero.

## 1.3 The Hawking Effect and its Ramifications

The gravitational collapse of a body to form a black hole is a violent event, so it would be expected that in quantum field theory, particle creation should occur in the strongly time-dependent gravitational field associated with the collapse. Particle creation effects occurring at "late times" after the black hole has "settled down" to its stationary final state also would be expected in the case of a rotating or charged black hole, where energy extraction is possible classically. However, it came as a great surprise when an analysis by Hawking (1975) showed that particle creation also occurs at "late times" following the collapse of a body to a nonrotating, uncharged black hole. It came as an even greater surprise that this radiation which, in effect, is "emitted" by the black hole, has a remarkably simple and familiar form: It corresponds to perfectly thermal, "blackbody" radiation, at temperature  $kT = \kappa/2\pi$ , where  $\kappa$  denotes the surface gravity of the black hole. We shall present the derivation of this result in section 7.1.

The Hawking effect is closely related mathematically to an effect subsequently discovered by Unruh (1976), who found that an accelerating observer in flat spacetime feels himself to be immersed in a thermal bath of particles at temperature  $kT = a/2\pi$  (where a denotes the acceleration of the observer) when the quantum field is in its vacuum state as determined by inertial observers. More precisely, the inertial vacuum state of Minkowski spacetime is a thermal ("KMS") state when analyzed with respect to the notion of "time translations" defined by a one-parameter family of Lorentz boosts. (The orbits of these Lorentz boost isometries correspond to a family of uniformly accelerating observers.) This result—known as the "Unruh effect"—is actually a consequence of the fact that the Lorentz boost isometries possess a Killing horizon, i.e., a null surface to which the Killing field generating the isometries is normal. The Unruh effect has a generalization to curved spacetimes possessing a one-parameter group of isometries which have an associated Killing horizon. The close mathematical relationship between the Unruh effect and the Hawking effect stems from the fact that the event horizon of a stationary black hole is a Killing horizon. We shall analyze the Unruh effect and its generalization to curved spacetimes in detail in chapter 5.

An important, immediate consequence of the Hawking effect is that it puts the analogy between the laws of black hole mechanics and the laws of thermodynamics on a firm physical foundation: The surface gravity of a black hole—which plays a role mathematically analogous to temperature—is now seen to be the physical temperature of the black hole in a completely literal sense. Furthermore, the Hawking effect and other closely related quantum effects make viable the "generalized second law of thermodynamics", which asserts that the total entropy of matter outside black holes plus 1/4 the surface area of all black holes never decreases with time. This suggests that the laws of black hole mechanics literally are the ordinary laws of thermodynamics applied to a system containing a black hole. However, the manner in which these laws might arise from a statistical mechanics based upon a complete quantum theory of gravity remains a mystery. The ramifications of the Hawking effect for black hole thermodynamics and the generalized second law will be discussed in detail in section 7.2.

An important further ramification of the Hawking effect concerns an issue posed when "back-reaction" of the quantum field on the black hole is taken into account. Clearly, if total energy is to be conserved, the black hole must lose mass as it emits radiation via the particle creation process. A simple estimate indicates that a black hole should radiate all of its mass—and, thus, "evaporate" completely—within a finite time. Since the black hole emits radiation in a thermal (and, thus, highly mixed) state, it would appear that in the process of black hole formation and evaporation, an initial pure quantum state can evolve to a mixed state. This raises some issues of principle concerning the nature of quantum theory, which presently continue to remain at the center of considerable discussion and debate. The phenomenon of black hole evaporation and the consequent "loss of quantum coherence" will be discussed in section 7.3.


<!-- ===== 02_ch2_qm_prelim | PDF pages 26-46 | Chapter 2: Quantum Mechanical Preliminaries (10-30) ===== -->

## 2 Quantum Mechanical Preliminaries

Our formulation of quantum field theory in curved spacetime will be based directly upon the quantum mechanics of systems satisfying linear equations of motion, i.e., harmonic oscillators. Indeed, the only important difference between a linear (i.e., non-self-interacting) field in curved spacetime and a collection of ordinary harmonic oscillators (with possibly time dependent masses and spring constants) is that the field system has infinitely many degrees of freedom. The main goal of this chapter is to reformulate some standard results from the quantum mechanics of harmonic oscillator systems in a manner that will enable us, in the next two chapters, to give a direct formulation of quantum field theory in flat and curved spacetimes. We shall begin with a very brief discussion of the classical mechanics of nonlinear systems with finitely many degrees of freedom, so that we may introduce the symplectic form in a general setting. Then we shall specialize to linear systems, and will write the quantum theory of a collection of harmonic oscillators in a manner that brings to the fore both the role of the symplectic vector space structure of the classical solutions and the freedom available in making a choice of "one-particle Hilbert space". Although the material covered in this chapter is entirely elementary in the sense that the quantum theory we construct is the same as can be found in any introductory text on nonrelativistic quantum mechanics, some aspects of our discussion and notation will be unconventional (within this quantum mechanical setting). It is hoped, thereby, that this chapter will afford a useful link between ideas with which the reader undoubtedly is very familiar and the construction of quantum field theory in curved spacetime given in the subsequent chapters of these notes.

## 2.1 Classical Dynamics of Particle Systems

The quantum theory of a system composed of finitely many particles (or, more generally, any system with finitely many degrees of freedom) is based directly upon the structure present in the Hamiltonian formulation of the classical theory. In this section, we review the key elements of this classical structure.

The reader undoubtedly is familiar with classical Hamiltonian mechanics in the manner presented in most introductory textbooks. In such treatments, it normally is assumed that the state of a classical system with finitely many degrees of freedom is characterized by n "generalized coordinates", $q_1, \dots, q_n$, (describing its "configuration") together with n corresponding "conjugate momenta", $p_1, \dots, p_n$. The collection of all possible values of coordinates and momenta, $(q_1, \dots, q_n; p_1, \dots, p_n)$, is referred to as phase space. Dynamical evolution on phase space is then determined by specifying a Hamiltonian function, $H = H(q_1, \dots, q_n; p_1, \dots, p_n)$, and imposing Hamilton's equations of motion,

$$
\frac {\mathrm{d} \mathbf {q} _ {\mu}}{\mathrm{d} t} = \frac {\partial H}{\partial p _ {\mu}}, \frac {\mathrm{d} p _ {\mu}}{\mathrm{d} t} = - \frac {\partial H}{\partial q _ {\mu}}\tag{2.1.1}
$$

We can express these equations more succinctly by writing $y = (q_1, \dots, q_n; p_1, \dots, p_n)$ and introducing the antisymmetric $2n \times 2n$ matrix $\Omega^{\mu\nu}$, with $\Omega^{\mu\nu} = 1$ when $v = \mu + n$ and $\Omega^{\mu\nu} = 0$ when $|\mu - v| \neq n$. We obtain, for $\mu = 1, \dots, 2n$,

$$
\frac {\mathrm{d} y ^ {\mu}}{\mathrm{d} t} = \sum_ {v = 1} ^ {2 n} \Omega^ {\mu v} \frac {\partial H}{\partial y ^ {v}}\tag{2.1.2}
$$

It is not too large a jump to go from Hamilton's equations in the form (2.1.2) to the much more general and abstract formulation of Hamiltonian mechanics given, e.g., in (Arnold 1989), in which the essential mathematical structure which is needed to define the theory can be seen more clearly. In this more abstract formulation, states of a classical system with n degrees of freedom are represented by points in a 2n-dimensional manifold, M, which we continue to refer to as phase space. The fundamental structure on M needed to formulate Hamiltonian mechanics is a symplectic form, $\Omega_{ab}$, by which is meant a nondegenerate, closed, 2-form on M. In other words, $\Omega_{ab}$ is a tensor field of type (0,2) on M such that, $\Omega_{ab} = \Omega_{[ab]}, \nabla_{[a}\Omega_{bc]} = 0$, (where square brackets denote antisymmetrization) and for any tangent vector $v^{b}$ on M, we have $\Omega_{ab}v^{b} = 0$ if and only if $v^{b} = 0$. The nondegeneracy of $\Omega_{ab}$ implies that it has a unique inverse, denoted $\Omega^{ab}$, satisfying $\Omega^{ab} \Omega_{bc} = \delta^{a}_{c}$. The Hamiltonian, $H$, of the system is viewed as a function on $\mathfrak{M}$, i.e., $H: \mathfrak{M} \to \mathbb{R}$. The Hamiltonian vector field, $h^a$, on $\mathfrak{M}$, is defined in terms of $H$ and the inverse symplectic form by

$$
h ^ {a} = \Omega^ {a b} \nabla_ {b} H\tag{2.1.3}
$$

Hamilton's equations of motion then correspond to the statement that the dynamically possible motions on phase space are those which correspond to integral curves of $h^a$ on $\mathfrak{M}$.

The relationship between the two formulations of Hamilton's equations of motion described above can be seen as follows: We can pass from the standard treatment of Hamiltonian mechanics to the more abstract formulation by viewing the configuration variables,  $(q_{1},\ldots,q_{n})$ , as local coordinates on an n-dimensional manifold, q, corresponding to the configuration space of the system. The phase space, M, appearing in the more abstract treatment then corresponds to the cotangent bundle of q, i.e.,  $\mathfrak{M}=T_{*}(\mathfrak{q})$ . (Here, the cotangent bundle,  $T_{*}(\mathfrak{N})$ , of any n-dimensional manifold, N, is defined to be the 2n-dimensional manifold comprised by all points, x, of N together with all cotangent (i.e., dual) vectors at x; see any text on differential geometry for further discussion.) The local coordinates  $(q_{1},\ldots,q_{n})$  on q give rise to natural local coordinates  $(q_{1},\ldots,q_{n};p_{1},\ldots,p_{n})$  on M by taking  $(p_{1},\ldots,p_{n})$  to be the components of the cotangent vectors in the coordinate basis associated with  $(q_{1},\ldots,q_{n})$ . The symplectic form,  $\Omega_{ab}$ , on M then may be defined by

$$
\Omega_ {a b} = 2 \sum_ {\mu} (\nabla p _ {\mu}) _ {[ a} (\nabla q _ {\mu}) _ {b ]}\tag{2.1.4}
$$

or, equivalently, in the notation of differential forms,

$$
\Omega = \sum_ {\mu} d p _ {\mu} \wedge d q _ {\mu}\tag{2.1.5}
$$

We define $\Omega^{ab}$ and $h^a$ as above. It then may easily be checked that for a curve $y(t)$ whose tangent coincides at every point with $h^a$, the components of eq. (2.1.3) in the coordinates $(q_1, \dots, q_n; p_1, \dots, p_n)$ yield precisely eq. (2.1.2). It also is easily checked that the tensor field, $\Omega_{ab}$, on $\mathfrak{M}$ defined by eq. (2.1.4) does not depend upon the choice of local coordinates on $\mathfrak{q}$. Thus, eq. (2.1.3) has the advantage of yielding a form of Hamilton's equations of motion that is independent of the choice of "generalized coordinates" on $\mathfrak{q}$. Note also that eq. (2.1.3) shows that Hamilton's equations actually retain the form (2.1.2) in any system of coordinates on $\mathfrak{M}$, for which $\Omega_{\mathrm{ab}}$ takes the form (2.1.4), including systems of coordinates which "mix" the original q's and p's.

Conversely, to pass from the abstract formulation of Hamiltonian mechanics to the more standard treatment, we note that given a 2n-dimensional manifold, $\mathfrak{M}$, (not necessarily expressed as the cotangent bundle of a configuration space, $\mathfrak{q}$) together with a symplectic form, $\Omega_{ab}$, the Darboux theorem states that it always is possible locally to choose coordinates $(q_1,\dots,q_n; p_1,\dots,p_n)$ on $\mathfrak{M}$ so that $\Omega_{ab}$ takes the form (2.1.4). (Any such coordinates are referred to as canonical coordinates on $\mathfrak{M}$.) Thus, locally at least, the formulation of Hamiltonian mechanics associated with eq. (2.1.3) is completely equivalent to the usual formulation associated with eqs. (2.1.1) or (2.1.2). The primary advantage of the abstract formulation is that it deflects attention away from the inessential features of the usual formulation of classical mechanics (such as the choice of canonical coordinates) and focuses attention upon the relevant geometrical structure of the theory. The key quantity in this geometrical structure is the symplectic form, $\Omega_{ab}$, and this symplectic form will play a central role in our constructions below.

It follows immediately from eq. (2.1.3) that the specification of a point in $\mathfrak{M}$ is appropriate initial data for determining a solution to Hamilton's equations of motion, i.e., each point, $y$, of $\mathfrak{M}$ gives rise to a unique solution to the dynamical evolution equations such that the initial data at $t = 0$ corresponds to $y$. We therefore may identify phase space, $\mathfrak{M}$, with the manifold, $\delta$, of solutions to the equations of motion. We shall freely make use of this correspondence below.

Observables in classical mechanics are represented by real-valued functions on $\mathfrak{M}$, i.e., an observable, $f$, is a map, $f:\mathfrak{M}\to\mathbb{R}$, which we will assume to be smooth ($C^\infty$). The set of all observables, $\mathfrak{O}$, has a natural (infinite dimensional) vector space structure. Furthermore, the inverse symplectic form, $\Omega^{ab}$, gives rise to an algebraic (i.e., "product") structure on the vector space of observables, called the Poisson bracket, which is defined by

$$
\{\mathsf {f}, \mathsf {g} \} = \Omega^ {\mathsf {a b}} \nabla_ {\mathsf {a}} \mathsf {f} \nabla_ {\mathsf {b}} \mathsf {g}\tag{2.1.6}
$$

The Poisson bracket is manifestly antisymmetric, and it is not difficult to show that it satisfies the Jacobi identity by virtue of the closedness of  $\Omega_{ab}$ .

Since the canonical coordinates $q_{\mu}, p_{\nu}$, are, of course, functions on $\mathfrak{M}$, they may be viewed as observables. Indeed, these observables are "fundamental" in the sense that all other observables are functions of them. By eqs. (2.1.4) and (2.1.6), the Poisson bracket of these fundamental observables is given by

$$
\{\mathsf {q} _ {\mu}, \mathsf {q} _ {\nu} \} = \{\mathsf {p} _ {\mu}, \mathsf {p} _ {\nu} \} = 0\tag{2.1.7}
$$

$$
\{\mathsf {q} _ {\mu}, \mathsf {p} _ {\nu} \} = \delta_ {\mu \nu}\tag{2.1.8}
$$

Our attention in these lectures will be focused almost exclusively on "linear dynamical systems". More precisely, we shall consider systems for which the following two properties hold. (1) We have $\mathfrak{M} = T_{*}(\mathfrak{q})$, where $\mathfrak{q}$ has the natural structure of a vector space. In that case, we can choose a basis of $\mathfrak{q}$, and use the basis components of the vectors in $\mathfrak{q}$ to define "linear coordinates", $(q_1, \dots, q_n)$, globally on $\mathfrak{q}$. These coordinates then give rise to globally well defined linear canonical coordinates $(q_1, \dots, q_n; p_1, \dots, p_n)$ on $\mathfrak{M}$ such that eq. (2.1.4) holds. (2) The Hamiltonian, H, is a quadratic function on $\mathfrak{M}$, so that the equations of motion, (2.1.1), are linear in the linear canonical coordinates. In that case, the manifold of solutions, $\mathfrak{Q}$, also acquires a natural vector space structure.

Note that a linear dynamical system is thus simply a collection of coupled harmonic oscillators (possibly with time-dependent and/or negative masses and spring constants). As already mentioned above, a linear field in curved spacetime, is, in essence, an infinite collection of such harmonic oscillators.

A key consequence of property (1) is that it allows us to view the symplectic form, $\Omega_{ab}$, in the following manner. On account of the vector space structure of $\mathfrak{M}$, we may identify the tangent space at any point $y \in \mathfrak{M}$ with $\mathfrak{M}$ itself. Under this identification, the symplectic form, $\Omega_{ab}$, becomes a bilinear function, $\Omega: \mathfrak{M} \times \mathfrak{M} \to \mathbb{R}$, on $\mathfrak{M}$. Furthermore, since, by eq. (2.1.4), the components of $\Omega_{ab}$ are constant in the linear canonical coordinate basis, this bilinear map, $\Omega$, is independent of the choice of point $y$ used to make the identification. We shall refer to $\Omega$ as a symplectic structure on $\mathfrak{M}$. For $y_1, y_2 \in \mathfrak{M}$, $\Omega$ is given explicitly by

$$
\Omega (\mathbf {y} _ {1}, \mathbf {y} _ {2}) = \sum_ {\mu} [ p _ {1 \mu} q _ {2 \mu -} p _ {2 \mu} q _ {1 \mu} ]\tag{2.1.9}
$$

In this way, the phase space of a linear dynamical system, may be naturally viewed simply as a symplectic vector space,  $(\mathfrak{M}, \Omega)$ —i.e., a vector space, M, on which is defined a nondegenerate, antisymmetric, bilinear map,  $\Omega$ —rather than as a symplectic manifold,  $(\mathfrak{M}, \Omega_{ab})$ .

For a system satisfying property (1), we may use the symplectic structure, $\Omega$, to, in effect, replace the linear canonical coordinates $(q_1, \ldots, q_n; p_1, \ldots, p_n)$ as follows: Fix $y \in \mathfrak{M}$. Then, we may view the quantitiy $\Omega(y, \cdot)$ as a linear function on $\mathfrak{M}$. If we choose $y = (0, \ldots, 0, q_\mu = 1, 0, \ldots, 0)$, then by eq. (2.1.9) we see that $\Omega(y, \cdot)$ is just the function whose value at an arbitrary point of $\mathfrak{M}$ is $-p_\mu$, where "$p_\mu$ " is the value of the $\mu^{th}$ momentum coordinate. Similarly, it is easily checked that for $y = (0, \ldots, 0, p_\mu = 1, 0, \ldots, 0)$, we have $\Omega(y, \cdot) = q_\mu$. It follows that the collection of functions of the form $\Omega(y, \cdot)$, with $y$ ranging over $\mathfrak{M}$, correspond to arbitrary linear combinations of the linear canonical coordinates $(q_1, \ldots, q_n; p_1, \ldots, p_n)$. Thus, we may rewrite any relations involving the linear canonical coordinates in terms of the functions $\Omega(y, \cdot)$. In particular, the Poisson bracket relations (2.1.7)-(2.1.8) are equivalent to the single relation,

$$
\{\Omega (\mathsf {y} _ {1}, \cdot), \Omega (\mathsf {y} _ {2}, \cdot) \} = - \Omega (\mathsf {y} _ {1}, \mathsf {y} _ {2})\tag{2.1.10}
$$

It may seem to the reader that eq. (2.1.10) does little more than express the perfectly satisfactory and familiar relations (2.1.7)-(2.1.8) in a much more obscure form. However, even in the finite dimensional case considered here, eq. (2.1.10) has a notable advantage over (2.1.7)-(2.1.8) in that it allows us to write down the fundamental Poisson bracket relations without requiring us to make a particular choice of linear canonical coordinates on $\mathfrak{M}$. More importantly, when we treat fields in curved spacetime (for which $\mathfrak{M}$ is infinite dimensional), it is far from clear how to generalize the relations (2.1.7)-(2.1.8) in such a way as to define the Poisson bracket on a natural class of linear functions on $\mathfrak{M}$. On the other hand, the Poisson bracket relation in the form (2.1.10) generalizes straightforwardly to the infinite dimensional case. Consequently, in these notes, we will work almost exclusively with the functions $\Omega(y,\cdot)$ as the fundamental observables on $\mathfrak{M}$, and the reader is urged to become familiar and comfortable with the notation used in eq.(2.1.10).

Only property (1) of linear dynamical systems has been used thus far. We now explore some consequences of property (2), which states that the Hamiltonian function, H, on M at any time t takes the form

$$
H (t; y) = \frac {1}{2} \sum_ {\mu , v} K _ {\mu v} (t) y ^ {\mu} y ^ {v}\tag{2.1.11}
$$

where $y^{\mu}$ denotes the linear canonical coordinates, $(q_1, \ldots, q_n; p_1, \ldots, p_n)$, of point $y$, and where, without loss of generality, we take $K_{\mu\nu} = K_{\nu\mu}$. By eq. (2.1.2), Hamilton's equations of motion are

$$
\frac {\mathrm{d} y ^ {\mu}}{\mathrm{d} t} = \sum_ {\rho , v} \Omega^ {\mu \rho} K _ {\rho v} y ^ {v}\tag{2.1.12}
$$

Now, let $y_{1}(t), y_{2}(t)$ be two solutions of the equations of motion (2.1.12) and let

$$
\begin{array}{r l} \mathsf {s} (t) & = \Omega (\mathsf {y} _ {1} (t), \mathsf {y} _ {2} (t)) \\ & = \sum_ {\alpha , \beta} \Omega_ {\alpha \beta} \mathsf {y} _ {1} ^ {\alpha} \mathsf {y} _ {2} ^ {\beta} \end{array}\tag{2.1.13}
$$

Then, we have

$$
\begin{array}{l l} \frac {\mathrm{d} s}{\mathrm{d} t} & = \sum_ {\alpha , \beta} \Omega_ {\alpha \beta} \left[ \frac {\mathrm{d} y _ {1} {} ^ {\alpha}}{\mathrm{d} t} y _ {2} ^ {\beta} + y _ {1} ^ {\alpha} \frac {\mathrm{d} y _ {2} {} ^ {\beta}}{\mathrm{d} t} \right] \\ & = \sum_ {\alpha , \beta , \rho , v} \Omega_ {\alpha \beta} \left[ \Omega^ {\alpha \rho} K _ {\rho v} y _ {1} ^ {v} y _ {2} ^ {\beta} + \Omega^ {\beta \rho} K _ {\rho v} y _ {2} ^ {v} y _ {1} ^ {\alpha} \right] \\ & = - \sum_ {\beta , v} K _ {\beta v} y _ {1} ^ {v} y _ {2} ^ {\beta} + \sum_ {\alpha , v} K _ {\alpha v} y _ {2} ^ {v} y _ {1} ^ {\alpha} \\ & = 0 \end{array}\tag{2.1.14}
$$

Thus, for a linear dynamical system, the "symplectic product", s, of two solutions is conserved. (This result is really a consequence of the much more general fact for nonlinear systems that dynamical evolution defines a canonical transformation on phase space.) Thus, the symplectic structure, $\Omega: \mathfrak{M} \times \mathfrak{M} \to \mathbb{R}$, on $\mathfrak{M}$ gives rise to a natural symplectic structure (also denoted $\Omega$) on the vector space of solutions, $\mathcal{S}$, since the symplectic structure on $\mathcal{S}$ obtained by identifying $\mathfrak{M}$ and $\mathcal{S}$ does not depend upon the choice of "initial time" $t = 0$ under which the identification is made. The explicit form of $\Omega$ on $\mathcal{S}$ can be obtained by expressing $p_{\mu}$ as a function of the q's and their time derivatives via Hamilton's equations of motion (2.1.1), and then substituting the result in eq. (2.1.9).

The symplectic vector space structure $(\delta, \Omega)$ of the manifold of solutions for a linear dynamical system is the fundamental classical structure that underlies the construction of the quantum theory of a linear field.

## 2.2 Quantum Mechanics

The mathematical framework of quantum mechanics differs drastically from classical mechanics: A state in quantum theory is represented by a vector in an infinite dimensional Hilbert space, $\mathfrak{F}$, rather than being represented by a point in a finite dimensional manifold $\mathfrak{M}$. An observable in quantum theory is represented as a self-adjoint operator acting on $\mathfrak{F}$, rather than being represented by a real-valued function on $\mathfrak{M}$. Finally, dynamical evolution is given by a one-parameter family of unitary transformations on $\mathfrak{F}$ generated by a Hamiltonian operator, rather than being given by a one-parameter family of canonical transformations on $\mathfrak{M}$ generated by a Hamiltonian function via eq. (2.1.3).

The key issue in the construction of a quantum theory corresponding to a classical system is how to choose the Hilbert space $\mathfrak{F}$ and the self-adjoint operators $\hat{\mathfrak{f}}_{\mathrm{i}}:\mathfrak{F}\to \mathfrak{F}$ corresponding to the classical observables of interest, $f_{i}$. The basic guiding principle in making the choice of $(\mathfrak{F},\hat{f}_{i})$ is the "Poisson-bracket-commutator" relationship: The Poisson-bracket (2.1.6) gives an algebraic structure on the space of classical observables $\mathfrak{O}$, whereas commutators provide a similar algebraic structure on quantum observables $\hat{\mathfrak{O}}$. One seeks a correspondence map $\hat{} : \mathfrak{O} \to \hat{\mathfrak{O}}$, taking classical observables to quantum observables, such that for any pair of classical observables $f, g$ we have

$$
[ \hat {f}, \hat {g} ] = i \{\hat {f}, g \}\tag{2.2.1}
$$

where we choose units where $\hbar = 1$. In fact, it is well known (see, e.g., Chernoff (1981) or Gotay (1980)) that—for theories in which the position and momentum operators are represented in the standard way—no correspondence map "^" exists such that eq. (2.2.1) holds for all observables. However, it turns out that in the case where $\mathfrak{M} = T_{*}(\mathfrak{q})$ (where $\mathfrak{q}$ need not have vector space structure), it is possible to choose $\mathfrak{F}$ and a correspondence map "^" such that for the canonical coordinates $(q_1, \dots, q_n; p_1, \dots, p_n)$ on $\mathfrak{M}$ arising from any coordinates $(q_1, \dots, q_n)$ on $\mathfrak{q}$, we have

$$
[ \hat {\mathbf {q}} _ {\mu}, \hat {\mathbf {q}} _ {\nu} ] = 0, [ \hat {\mathbf {p}} _ {\mu}, \hat {\mathbf {p}} _ {\nu} ] = 0\tag{2.2.2}
$$

$$
\left[ \hat {\mathbf {q}} _ {\mu}, \hat {\mathbf {p}} _ {\nu} \right] = \mathrm{i} \left\{\mathbf {q} _ {\mu}, \hat {\mathbf {p}} _ {\nu} \right\} = \mathrm{i} \delta_ {\mu \nu} \mathrm{I}\tag{2.2.3}
$$

where I denotes the identity operator (and we omit writing the "$\hat{\wedge}$" over it.). Equivalently (since this can be done for all choices of coordinates on $\mathfrak{q}$), all observables which are at most linear in the momentum can be represented such that eq. (2.2.1) holds; see, e.g., Appendix C of Ashtekar (1991) for further discussion of this correspondence.

We now restrict attention to the case where property (1) of the definition of linear dynamical systems given in the previous section holds, so that $\mathfrak{q}$ (and, hence, $\mathfrak{M}$) has a natural vector space structure. (See Isham (1984) for a discussion of an approach applicable to some cases where $\mathfrak{M}$ does not have a natural vector space structure.) Then eqs. (2.2.2)-(2.2.3) for classical linear observables can be expressed as (see eq. (2.1.10))

$$
[ \hat {\Omega} (\mathbf {y} _ {1}, \cdot), \hat {\Omega} (\mathbf {y} _ {2}, \cdot) ] = - i \Omega (\mathbf {y} _ {1}, \mathbf {y} _ {2}) I\tag{2.2.4}
$$

for all $y_1, y_2 \in \mathfrak{M}$. (Note that here and below, for typographical reasons, we insert the "^" over $\Omega$ only rather than over the entire expression $\Omega(y, \cdot)$, as would be more logically consistent.)

Some technical difficulties arise when one attempts to work with relation (2.2.4) because the self-adjoint operators appearing in these equations are unbounded and, hence, only densely defined; thus, for example, their composition (and, hence, commutator) need not be well defined. For this reason it is convenient to work with the following "exponentiated version" of eq. (2.2.4): We write

$$
W (y) = \exp [ i \Omega (y, \cdot) ]\tag{2.2.5}
$$

and seek a correspondence map "^" for which $\hat{W}(y)$ is unitary, varies continuously with $y$ in the "strong operator topology" (defined, e.g., in Reed and Simon (1980)), and satisfies,

$$
\hat {W} (y _ {1}) \hat {W} (y _ {2}) = \exp (i \Omega (y _ {1}, y _ {2}) / 2) \hat {W} (y _ {1} + y _ {2})\tag{2.2.6}
$$

as well as

$$
\hat {\mathsf {W}} ^ {\dagger} (\mathbf {y}) = \hat {\mathsf {W}} (- \mathbf {y})\tag{2.2.7}
$$

Equations (2.2.6) and (2.2.7)—known as the Weyl relations—together with the requirement of strong continuity are formally equivalent to eq. (2.2.4), but, since the operator  $\hat{W}(y)$  is unitary, its action is well defined on all vectors, and "domain problems" are thereby avoided.

Thus, a key criterion we impose upon the construction of the quantum theory of a linear system is that our choice of $\mathfrak{F}$ and the operators $\hat{\mathsf{W}} (\mathsf{y})$ for all $y\in \mathfrak{M}$, be such that the Weyl relations (2.2.6)-(2.2.7) are satisfied. It might be thought that this would place only a relatively mild restriction upon the choice of Hilbert space $\mathfrak{F}$ and unitary operators $\hat{\mathsf{W}} (\mathsf{y})$. Remarkably, this is not the case: The Weyl relations, in essence, uniquely determine $(\mathfrak{F},\hat{\mathsf{W}} (\mathsf{y}))$. Before stating the theorem which provides this result, we remind the reader of two basic definitions:

First, a Hilbert space $\mathfrak{F}$ together with operators $\hat{W}(y)$ satisfying the Weyl relations (2.2.6)-(2.2.7) will be said to be an irreducible representation of the Weyl relations if no proper subspace of $\mathfrak{F}$ is invariant under all $\hat{W}(y)$; equivalently, given any $\Psi \in \mathfrak{F}$, the span of all vectors of the form $\hat{W}(y)\Psi$ for $y \in \mathfrak{M}$, comprises a dense subspace of $\mathfrak{F}$. It is natural to impose the requirement that $(\mathfrak{F}, \hat{W}(y))$ be irreducible, since, if not, $\mathfrak{F}$ could be decomposed as a direct sum of irreducible representations, each of which could be analyzed separately.

Secondly, a Hilbert space $\mathfrak{F}$ together with any collection of operators $V_{\alpha}: \mathfrak{F} \to \mathfrak{F}$ will be said to be unitarily equivalent to $(\mathfrak{F}', V'_{\alpha})$ if there exists a unitary map $U: \mathfrak{F} \to \mathfrak{F}'$ satisfying $U^{-1} V'_{\alpha} U = V_{\alpha}$ for all $\alpha$. If the $V_{\alpha}$ are the observables in a quantum theory, all physical predictions will be obtained by taking matrix elements of these operators. Hence, if $(\mathfrak{F}, V_{\alpha})$ and $(\mathfrak{F}', V'_{\alpha})$ are unitarily equivalent, the two quantum theories will be physically equivalent in the sense that given any $\Psi \in \mathfrak{F}$, the state $U\Psi$ in the quantum theory $(\mathfrak{F}', V'_{\alpha})$ will have exactly the same physical properties as did state $\Psi$ in the quantum theory (F, Vα).

The key theorem alluded to above is the following:

Theorem 2.2.1 (Stone-von Neumann theorem): Let $(\mathfrak{M},\Omega)$ be a finite dimensional symplectic vector space. Let $(\mathcal{F},\hat{W}(y))$ and $(\mathcal{F}',\hat{W}'(y))$ be strongly continuous, irreducible, unitary representations of the Weyl relations (2.2.6)-(2.2.7). Then $(\mathcal{F},\hat{W}(y))$ and $(\mathcal{F}',\hat{W}'(y))$ are unitarily equivalent.

A proof of the Stone-von Neumann theorem can be found, e.g., in Simon (1972) (see theorem 7.5 of that reference).

In ordinary Schrodinger quantum mechanics, the Hilbert space is taken to be $\mathfrak{F} = L^2(\mathbb{R}^3)$, the position operator, $\hat{\mathbf{q}}_{\mu}$, is represented by multiplication by $q_{\mu}$, and the momentum operator, $\hat{p}_{\mu}$, is represented by $-i\partial/\partial\hat{q}_{\mu}$. The exponentiation of these operators yields an irreducible representation of the Weyl relations. Thus, the Stone-von Neumann theorem provides a powerful justification for the standard choices of Hilbert space and position and momentum operators used in Schrodinger quantum mechanics: Any other choice yielding an (irreducible) representation of the Weyl relations would yield a physically equivalent theory insofar as measurements of position and momentum are concerned. Note, however, that the Stone-von Neumann theorem does not give guidance as to how to represent observables besides position and momentum. As already stated above, a natural prescription (preserving the Poisson-bracket-commutator relationship (2.2.1)) exists for quantum observables corresponding to classical observables which are at most linear in the momentum. However, "factor ordering" ambiguities arise for more general observables and, as mentioned above, no choice of factor ordering can be made so as to satisfy the Poisson-bracket-commutator relationship. Thus, although considerable effort has been devoted to analysis of this issue (see, e.g., Woodhouse (1980)), the question of how to represent general observables in quantum theory remains largely unanswered. Fortunately, these difficulties will not concern us here, since the only observable aside from position and momentum which we shall consider at this stage is a Hamiltonian operator of the form (2.1.11), for which no factor ordering ambiguities arise.

Finally, we emphasize that in the Stone-von Neumann theorem the hypothesis that $\mathfrak{M}$ is finite dimensional is essential. As we shall see explicitly in section 4.4, for an infinite dimensional phase space (i.e., for a field system), infinitely many unitarily inequivalent irreducible representations of the Weyl relations exist. For fields in flat spacetime, the additional criterion of Poincaré invariance can be imposed to obtain a preferred representation. However, in a general curved spacetime, no such additional criterion exists. Nevertheless, as we shall see, the algebraic framework will allow us to formulate quantum field theory in curved spacetime without the need of selecting a preferred representation.

## 2.3 Harmonic Oscillators

We turn our attention, now, to the quantum theory of a classical, linear, dynamical system of finitely many degrees of freedom, i.e., a collection of coupled harmonic oscillators (with possibly time-dependent masses and spring constants). Harmonic oscillators, of course, are among the most widely studied systems in quantum mechanics, and the reader undoubtedly will be very familiar with the standard construction of the quantum theory of time-independent harmonic oscillators. The first task undertaken in this section will be to suitably rewrite this standard quantum theory of time-independent oscillators in a manner that can be generalized to the case of infinitely many degrees of freedom. This reformulation then will be generalized to the case of a general, linear, dynamical system, with time-dependent Hamiltonian, thereby laying the foundation for our construction of quantum field theory in a general curved space-time. This final reformulation, of course, is equivalent to the standard Schrodinger quantum mechanics of time-dependent oscillators, but it is likely to look quite unfamiliar to the reader.

Consider, first, the standard, "textbook" single, time-independent, harmonic oscillator with Lagrangian

$$
\mathfrak {X} = \frac {1}{2} \dot {\mathsf {q}} ^ {2} - \frac {1}{2} \omega^ {2} \mathsf {q} ^ {2}\tag{2.3.1}
$$

and corresponding classical Hamiltonian given by

$$
H = \frac {1}{2} p ^ {2} + \frac {1}{2} \omega^ {2} q ^ {2}\tag{2.3.2}
$$

with $\omega \neq 0$. In accordance with the remarks following theorem 2.2.1 above, we can construct the quantum theory by taking the Hilbert space, $\mathcal{F}$, to be $L^2 (\mathbb{R})$ and representing $q$ and $p$ by operators on $L^2 (\mathbb{R})$

in the standard way. We define the Hamiltonian operator by eq. (2.3.2), with q and p replaced by their corresponding quantum operators. No factor ordering ambiguities occur here, and the operator version of eq. (2.3.2) uniquely defines a self-adjoint operator  $\hat{H}$ . Since we shall not consider other observables besides q, p, and H here, this completes the specification of the quantum theory of the classical oscillator (2.3.1).

Nevertheless, this quantum theory of a harmonic oscillator can be re-written in a very different looking manner, which will be of considerable importance for quantum field theory. The annihilation and creation operators (usually called lowering and raising operators in the context of harmonic oscillators) play a central role in this new description, and I shall now briefly review their construction within the context of the standard quantum theory. In addition, I shall give the Heisenberg form of the evolution equations, which also will be of considerable importance for field theory.

We define the "annihilation operator", a, by

$$
a = \sqrt {\frac {\omega}{2}} q + i \sqrt {\frac {1}{2 \omega}} p\tag{2.3.3}
$$

where, here and throughout the following, I shall omit writing "^" above quantum observables except in some cases where confusion with classical observables might arise. It then follows directly that we have

$$
[ \mathsf {a}, \mathsf {a} ^ {\dagger} ] = \mathsf {I}\tag{2.3.4}
$$

$$
\mathsf {H} = \omega \left(\mathsf {a} ^ {\dagger} \mathsf {a} + \frac {1}{2} \mathsf {I}\right)\tag{2.3.5}
$$

and

$$
[ H, a ] = - \omega a\tag{2.3.6}
$$

From eq. (2.3.6), we see immediately that in the Heisenberg representation, the annihilation operator satisfies

$$
\frac {\mathrm{d} \mathsf {a} _ {\mathsf {H}}}{\mathrm{d} t} = \mathrm{i} [ \mathsf {H}, \mathsf {a} _ {\mathsf {H}} ] = - \mathrm{i} \omega \mathsf {a} _ {\mathsf {H}}\tag{2.3.7}
$$

where the subscript "H" denotes Heisenberg representation, i.e.,

$$
a _ {H} (t) \equiv U _ {t} ^ {- 1} a U _ {t}\tag{2.3.8}
$$

where $U_{t}$ is the time evolution operator, i.e., $U_{t} = \exp(-iHt)$. Hence, we obtain

$$
a _ {H} (t) = \exp (- i \omega t) a\tag{2.3.9}
$$

and

$$
\begin{array}{r l} q _ {H} (t) & = \sqrt {\frac {1}{2 \omega}} (a _ {H} + a _ {H} ^ {\dagger}) \\ & = \sqrt {\frac {1}{2 \omega}} (\exp (- i \omega t) a + \exp (i \omega t) a ^ {\dagger}) \end{array}\tag{2.3.10}
$$

Thus, the annihilation operator, a, in the Schrodinger picture is precisely the "positive frequency part" of the Heisenberg position operator,  $q_{H}$ . The Heisenberg momentum operator,  $p_{H}$ , is given by

$$
p _ {H} = \frac {d q _ {H}}{d t}\tag{2.3.11}
$$

It is worth noting that eqs. (2.3.10) and (2.3.11) uniquely determine the Hamiltonian operator up to a multiple of the identity operator. Namely, if two different Hamiltonians, H and  $H'$ , give rise to the same formulas for  $q_{H}$  and  $p_{H}$ , then by the Heisenberg equation of motion,  $H-H'$  must commute with q and p, and hence must commute with all Weyl operators  $W(y)$ . Since  $(\mathfrak{F}, W(y))$  is irreducible it then follows from Schur's lemma that  $H-H'$  is a multiple of the identity operator. Thus, eqs. (2.3.10) and (2.3.11) are equivalent to a specification of H up to a multiple of the identity operator. This means of specifying H is particularly convenient in field theory, where, as we shall see, analogs of eqs. (2.3.10) and (2.3.11) can be obtained straightforwardly, but an "infinite subtraction" would be needed to define H directly.

As is familiar to any student of quantum mechanics, the ground state,  $\Psi_{0}$ , of the harmonic oscillator satisfies

$$
\mathsf {a} \Psi_ {0} = 0\tag{2.3.12}
$$

The nth excited state,  $\Psi_{n}$ , is given by

$$
\Psi_ {n} = \sqrt {\frac {1}{n !}} (a ^ {\dagger}) ^ {n} \Psi_ {0}\tag{2.3.13}
$$

and it satisfies

$$
\mathsf {H} \Psi_ {n} = (n + \frac {1}{2}) \omega \Psi_ {n}\tag{2.3.14}
$$

Before rewriting the quantum theory in a new form, we generalize the above considerations to a collection of n decoupled, time-independent harmonic oscillators of frequencies  $\omega_{1},\ldots,\omega_{n}$ . According to the standard rules of quantum theory, the Hilbert space, F, of the combined system is taken to be the tensor product (see Appendix A.2) of the Hilbert spaces,  $F_{1},\ldots,F_{n}$ , of the individual oscillator systems,

$$
\mathfrak {F} = \mathfrak {F} _ {1} \otimes \dots \otimes \mathfrak {F} _ {n} \cong L ^ {2} (\mathfrak {q})\tag{2.3.15}
$$

where $\mathfrak{q}$ is the classical configuration space of the collection of oscillators. The operators $q_{i}, p_{k}$ of the individual oscillators extend to $\mathfrak{F}$ in an obvious way and yield an irreducible representation of the Weyl relations (2.2.6), (2.2.7). Annihilation and creation operators $a_{i}, a_{i}^{\dagger}$ can be introduced for each oscillator as above, and analogs of all the results for the single harmonic oscillator carry over straightforwardly. In particular, the ground state, $\Psi_0$, satisfies $a_{i}\Psi_0 = 0$ for all $i$, and the states obtained by applying arbitrary products of creation operators to $\Psi_0$ span $\mathfrak{F}$.

We now give an alternate construction of the quantum theory of n decoupled, time independent harmonic oscillators. This construction will play a key role in our formulation of quantum field theory, since the tensor product construction (2.3.15) will not generalize suitably to the case of infinitely many degrees of freedom. In addition, this reformulation will be of importance for the development of a particle interpretation of quantum field theory.

We shall formulate the alternative construction in terms of the symplectic vector space $(\mathcal{S},\Omega)$ of classical solutions of the equations of motion (see the end of section 2.1 above) rather than in terms of phase space, $\mathfrak{M}$. (However, we will continue to pass freely between $\mathcal{S}$ and $\mathfrak{M}$ by identifying a solution with its initial data at $t = 0$.) Our first step in the construction is to complexify $\mathcal{S}$, thereby obtaining a 2n-complex dimensional vector space, denoted $\mathcal{S}^{\mathbb{C}}$. We extend $\Omega$ to $\mathcal{S}^{\mathbb{C}}$ by (complex) linearity in each variable. Now, consider the map $(,): \mathcal{S}^{\mathbb{C}} \times \mathcal{S}^{\mathbb{C}} \to \mathbb{C}$ defined by

$$
(y _ {1}, y _ {2}) = - i \Omega (\overline {{y}} _ {1}, y _ {2})\tag{2.3.16}
$$

where the bar denotes complex conjugation. Then ( , ) satisfies all the properties of an inner product (see Appendix A.1) on $\delta^{①}$, except that it fails to be positive definite. However, let $\mathfrak{H}$ denote the $n$-complex dimensional subspace of $\delta^{\mathfrak{C}}$ spanned by the (complex) solutions of the classical equations of motion which oscillate with purely positive frequency:

$$
\mathrm{q} _ {\mathrm{i}} (\mathrm{t}) = \alpha_ {\mathrm{i}} \exp (- \mathrm{i} \omega_ {\mathrm{i}} \mathrm{t})\tag{2.3.17}
$$

Then, it is easily verified that ( , ) is positive definite on $\mathfrak{K}$, thus making $\mathfrak{K}$ into an n-dimensional complex Hilbert space. Additional key properties of $\mathfrak{K}$ will be pointed out below.

Let $\mathfrak{F}_{\mathrm{s}}(\mathcal{H})$ denote the symmetric Fock space associated with $\mathcal{H}$, constructed in the manner explained in Appendix A.2. Let $\xi_{i} \in \mathcal{H}$ denote the (complex) positive frequency solution of the classical equations of motion in which only the $i^{\text{th}}$ harmonic oscillator is excited, with $\xi_{i}$ normalized so that $\| \xi_{i} \|^{2} = (\xi_{i}, \xi_{i}) = 1$. Then $\{\xi_{i}\}$ comprises an orthonormal basis of $\mathcal{H}$. Let $a_{i}$ denote the annihilation operator on $\mathfrak{F}_{\mathrm{s}}(\mathcal{H})$ associated with $\bar{\xi}_{i}$ (see Appendix A.3).

The new formulation of the quantum theory of our collection of n harmonic oscillators is defined as follows: We choose the Hilbert space to be $\mathfrak{F}' = \mathfrak{F}_s(\mathfrak{H})$. We define the Heisenberg position and momentum operators on $\mathfrak{F}'$ by

$$
\mathrm{q} _ {\mathrm{iH}} ^ {\prime} (t) = \xi_ {\mathrm{i}} (t) \mathrm{a} _ {\mathrm{i}} + \bar {\xi} _ {\mathrm{i}} (t) \mathrm{a} _ {\mathrm{i}} ^ {\dagger}\tag{2.3.18}
$$

$$
\mathrm{p} _ {\mathrm{iH}} ^ {\prime} (\mathrm{t}) = \mathrm{dq} _ {\mathrm{iH}} ^ {\prime} / \mathrm{dt}\tag{2.3.19}
$$

As pointed out above, eqs. (2.3.18) and (2.3.19) are equivalent to specifying the Schrodinger position and momentum operators together with a specification of the Hamiltonian,  $H'$ , up to a (physically irrelevant) multiple of the identity operator. Thus, our construction of the Hilbert space  $F'$  together with eqs. (2.3.18)-(2.3.19) define a quantum theory of the system of harmonic oscillators.

Although our construction of  $(\mathfrak{F}'; q_{i}', p_{j}', H')$  is rather different in appearance from the preceding construction of  $(\mathfrak{F}; q_{i}, p_{j}, H)$ , it can be readily verified that the two constructions are unitarily equivalent. First, note that from the commutation relations for annihilation and creation operators on Fock space, it may be verified directly that the Schrodinger position and momentum operators determined by this construction satisfy the canonical commutation relations (2.2.2)-(2.2.3). The unitary equivalence of $(\mathfrak{F}'; q_i', p_j')$ with $(\mathfrak{F}; q_i, p_j)$ then follows immediately from the Stone-von Neumann theorem, since it is easily seen that both constructions yield an irreducible representation of the Weyl relations. Since, by eqs. (2.3.10)-(2.3.11) and (2.3.18)-(2.3.19), this unitary correspondence also maps the Heisenberg position and momentum operators into each other, it follows that it must also carry $H$ into $H'$ (up to a multiple of the identity). Indeed, it is easily seen that the unitary correspondence, $U:\mathfrak{F} \to \mathfrak{F}'$, of the two constructions is given explicitly by $U\Psi_0 = |0\rangle$, $U\Psi_{1i} = a_i^\dagger |0\rangle$, etc., where $|0\rangle$ denotes the "vacuum vector" of the Fock space.

We now rewrite eqs. (2.3.18) and (2.3.19) in a basis-independent manner as follows. Let $\overline{\mathcal{H}}$ denote the complex conjugate space to $\mathcal{H}$ (see Appendix A.2). Then $\overline{\mathcal{H}}$ may be identified with the subspace of negative frequency (complex) solutions to the classical harmonic oscillator equations of motion. Since $\mathcal{H}$ and $\overline{\mathcal{H}}$ are n-complex-dimensional subspaces of $\delta^{\mathbb{C}}$ with no nonzero vectors in common, it follows that every $z\in\delta^{\mathbb{C}}$ can be expressed uniquely as $z=z^{+}+z^{-}$, with $z^{+}\in\mathcal{H}$, $z^{-}\in\overline{\mathcal{H}}$. This fact allows us to "project" any vector in $\delta^{\mathbb{C}}$ onto $\mathcal{H}$. In particular, it follows that there exists a real-linear, one-to-one, and onto "projection map" $K$: $\delta\to\mathcal{H}$, defined by the operation of extracting the "positive frequency part" of any real classical solution. The (basis independent) information corresponding to that contained in eq. (2.3.3) for a single oscillator now can be stated as follows: For each $y\in\delta$ the (Schrodinger picture) operator representing the classical observable $\Omega(y,\cdot)$ (see section 2.1) is given by

$$
\hat {\Omega} (\mathbf {y}, \cdot) = \mathrm{i} \mathsf {a} (\overline {{\mathsf {K y}}}) - \mathrm{i} \mathsf {a} ^ {\dagger} (\mathsf {K y})\tag{2.3.20}
$$

where $a(\mathsf{Ky})$ denotes the annihilation operator associated with $\mathsf{Ky} \in \mathcal{H}$ (see Appendix A.3). Equations (2.3.18) and (2.3.19) then can be re-expressed as the statement that the Heisenberg operator at time t corresponding to the Schrodinger operator (2.3.20) is

$$
\hat {\Omega} _ {H} (y, \cdot) = i a (\overline {{K y}} _ {t}) - i a ^ {\dagger} (K y _ {t})\tag{2.3.21}
$$

where  $y_{t}$  denotes the solution whose initial data at time t is the same as the initial data of y at time t = 0 (i.e.,  $y_{t}$  is the "time translate" of y by t).

We turn our attention, now, to the quantum theory of a general, linear, dynamical system, described classically by the Hamiltonian (2.1.11). When H is time-independent, we can decouple the degrees of freedom by a normal mode decomposition and apply our prescription above, so our concern here is in the generalization of the above constructions to the time-dependent case. There is no difficulty whatsoever in straightforwardly applying the standard, Schrodinger quantum mechanical construction of  $(\mathfrak{F}; q_{i}, p_{j}, H)$  to the case of a general linear dynamical system with time-dependent Hamiltonian. However, this will not be useful for our construction of quantum field theory, since, as we remarked above, the tensor product construction (2.3.15) does not generalize suitably to the case of infinitely many degrees of freedom. On the other hand, it is not immediately obvious how to generalize our construction of  $(\mathfrak{F}'; q_{i}', p_{j}', H')$ , since that construction made essential use of the time translation symmetry present in the classical theory: If H fails to be time-independent, solutions which oscillate with purely positive frequency (see eq. (2.3.17)) will not exist, so it is not at all clear how to define an analog of the subspace, K, of  $S^{C}$ . It is essential that we reformulate our alternate construction without making use of time translation symmetry if we wish to treat a quantum field in a general, nonstationary, curved spacetime. We now shall proceed to do so.

Let $(\mathcal{S},\Omega)$ be the symplectic vector space of solutions to the equations of motion of a general, linear classical system with time-dependent Hamiltonian, H, of the form eq. (2.1.11). As in the case of a time-independent Hamiltonian, we complexify $\mathcal{S}$ and define a (non-positive-definite) inner product on $\mathcal{S}^{\mathrm{T}}$ by eq. (2.3.16). However, as already noted above, in the case of a time-dependent Hamiltonian, solutions do not oscillate harmonically, and there is no natural, unique analog of the subspace of positive frequency solutions used above. Nevertheless, we can proceed by choosing any subspace, $\mathcal{H}$, of $\mathcal{S}^{\mathrm{T}}$ which satisfies the following properties:

(i) The "inner product", eq. (2.3.16), is positive definite on $\mathfrak{H}$, thus making $\mathfrak{H}$ into a Hilbert space over $\mathbb{C}$.

(ii) $\frac{\mathcal{A}^{\mathbb{C}}}{\overline{\mathcal{H}}}$ is equal to the span of $\mathfrak{H}$ and its complex conjugate space,

(iii) For all $z^{+} \in \mathcal{H}$ and $z^{-} \in \overline{\mathcal{H}}$, we have $(z^{+}, z^{-}) = 0$. It is not difficult to check that there are many choices of subspace, $\mathcal{H}$, which satisfy these three properties.

These properties imply that every $z \in \mathcal{B}^{\mathbb{C}}$ can be uniquely expressed as $z = z^{+} + z^{-}$, with $z^{+} \in \mathcal{H}$, $z^{-} \in \overline{\mathcal{H}}$. Hence, given a choice of $\mathcal{H}$ satisfying these properties, we again obtain a real-linear, one-to-one, onto map $K: \mathcal{B} \to \mathcal{H}$, defined for all $y \in \mathcal{B}$ by $Ky = y^{+}$. We note that for all $y_{1}, y_{2} \in \mathcal{B}$, we have

$$
\begin{array}{r l} \operatorname{Im} (\mathrm{Ky} _ {1}, \mathrm{Ky} _ {2}) _ {\mathcal {H}} & = - \operatorname{Re} \{\Omega (\overline {{\mathrm{Ky}}} _ {1}, \mathrm{Ky} _ {2}) \} \\ & = - \frac {1}{2} \Omega (\overline {{\mathrm{Ky}}} _ {1}, \mathrm{Ky} _ {2}) - \frac {1}{2} \Omega (\mathrm{Ky} _ {1}, \overline {{\mathrm{Ky}}} _ {2}) \\ & = - \frac {1}{2} \Omega (\mathrm{y} _ {1}, \mathrm{y} _ {2}) \end{array}\tag{2.3.22}
$$

where in the last step we used condition (iii) together with the fact that for all $y \in \mathcal{S}$, we have $y = Ky + \overline{Ky}$.

To define the quantum theory, we choose the Hilbert space to be $\mathfrak{F}_s(\mathcal{H})$. In analogy with eq. (2.3.21), for each $y \in \mathcal{S}$ we define the quantum Heisenberg observable at time $t$ corresponding to $\Omega(y, \cdot)$ to be

$$
\hat {\Omega} _ {H} (y, \cdot) = i a (\overline {{K y}} _ {t}) - i a ^ {\dagger} (K y _ {t})\tag{2.3.23}
$$

This construction defines a quantum theory of a general linear dynamical system. However, the construction has the potentially unsatisfactory feature that it appears to depend on our choice of $\mathfrak{H}$, and—as already noted above—in the absence of time translation symmetry, no natural, "preferred" choice of $\mathfrak{H}$ is available. Fortunately, this turns out not to be a difficulty for the case considered here of a system with finitely many degrees of freedom: By the Stone-von Neumann theorem together with the dynamical behavior (2.3.23) of the Heisenberg operators, it follows that for any choice of $\mathfrak{H}$ satisfying (i)-(iii) above—$(\mathfrak{F}_{s}(\mathfrak{H}); \hat{\Omega}_{H}(y,\cdot))$ is unitarily equivalent to the standard tensor product construction of the quantum theory. Thus, in particular, for any two subspaces, $\mathfrak{H}$ and $\mathfrak{H}'$, of $\mathcal{A}^{\mathbb{C}}$, satisfying (i)-(iii), the theories $(\mathfrak{F}_{s}(\mathfrak{H}); \hat{\Omega}_{H}(y,\cdot))$ and $(\mathfrak{F}_{s}(\mathfrak{H}')$; $\hat{\Omega}'_{H}(y,\cdot))$ are unitarily equivalent. Indeed, a direct proof of this unitary equivalence will follow from the analysis we shall give in section 4.4 below.

Thus, we obtain a fully satisfactory alternate construction of the quantum theory of a linear dynamical system (with finitely many degrees of freedom) possessing a time-dependent Hamiltonian. However, it is worth noting here that—as we shall see explicitly in section 4.4—the situation changes dramatically when $\mathcal{A}$ is infinite dimensional, since in that case different choices of $\mathcal{A}$ will, in general, yield unitarily inequivalent theories. This poses a potential serious difficulty for the formulation of quantum field theory in curved spacetime. As we shall see in section 4.5 this difficulty can be resolved by formulating the theory via the algebraic approach.

It is worth pointing out that even in the case of n decoupled, time-independent oscillators, we also are free to make a choice, $\mathcal{H}'$, of subspace of $\mathcal{A}^{\mathbb{C}}$ (satisfying (i)-(iii)) different from the standard choice, $\mathcal{H}$, of positive frequency solutions. The Hamiltonian on $\mathcal{F}' = \mathcal{F}_s(\mathcal{H}')$ then will no longer have the simple form (2.3.5) in terms of annihilation and creation operators on $\mathcal{F}_s(\mathcal{H}')$—it will also have "aa" and "ata†" terms—and the "vacuum state" $10 > ' \in \mathcal{F}_s(\mathcal{H}')$ will not be an eigenstate of the Hamiltonian. Nevertheless, $10 >'$ will possess all of the "kinematical properties" of a ground state. In the literature on atomic physics and optics, a state of the form $10 >'$ usually is referred to as a squeezed vacuum state. As a by-product of the analysis given in section 4.4 below (see eq. (4.4.23)), we will obtain an explicit expression for $10 >'$ as a state in the standard Hilbert space $\mathcal{F}_s(\mathcal{H})$.

Finally, we point out a useful way of characterizing the freedom available in the choice of $\mathcal{H}$. First, we note that a specification of a complex subspace, $\mathcal{H}$, of $\mathcal{B}^{\mathbb{C}}$ satisfying (i)-(iii) allows us to obtain a real inner product $\mu: \mathcal{B} \times \mathcal{B} \to \mathbb{R}$ on the original ("uncomplexified") vector space of real solutions as follows: For $y_1, y_2 \in \mathcal{B}$, we define

$$
\begin{array}{r l} \mu (\mathsf {y} _ {1}, \mathsf {y} _ {2}) & = \mathsf {R e} (\mathsf {K y} _ {1}, \mathsf {K y} _ {2}) _ {\mathfrak {H}} \\ & = \mathsf {I m} \Omega (\overline {{\mathsf {K y}}} _ {1}, \mathsf {K y} _ {2}) \end{array}\tag{2.3.24}
$$

where $K: \mathcal{S} \to \mathcal{H}$ denotes the "projection map" onto $\mathcal{H}$. Note that by eq. (2.3.22), we have for all $y_1, y_2 \in \mathcal{S}$,

$$
(\mathrm{Ky} _ {1}, \mathrm{Ky} _ {2}) _ {\mathcal {H}} = \mu (\mathrm{y} _ {1}, \mathrm{y} _ {2}) - \frac {\mathrm{i}}{2} \Omega (\mathrm{y} _ {1}, \mathrm{y} _ {2})\tag{2.3.25}
$$

Now, by the Schwarz inequality, for all  $z_{1}, z_{2} \in H$  we have

$$
| | z _ {1} | | ^ {2} | | z _ {2} | | ^ {2} \geq | (z _ {1}, z _ {2}) | ^ {2} \geq | \mathrm{Im} (z _ {1}, z _ {2}) | ^ {2}\tag{2.3.26}
$$

Hence, writing  $z_{1}=Ky_{1}$ ,  $z_{2}=Ky_{2}$ , we find that  $\mu$  must satisfy

$$
\mu (y _ {1}, y _ {1}) \mu (y _ {2}, y _ {2}) \geq \frac {1}{4} [ \Omega (y _ {1}, y _ {2}) ] ^ {2}\tag{2.3.27}
$$

for all $y_1, y_2 \in \mathcal{B}$. Indeed, since $K$ is one-to-one and onto and since the Schwarz inequality (2.3.26) on $\mathcal{H}$ always can be "saturated", we obtain the following stronger version of eq. (2.3.27): For each $y_1 \in \mathcal{B}$ we have

$$
\mu (y _ {1}, y _ {1}) = \frac {1}{4} \max _ {y _ {2} \neq 0} \frac {[ \Omega (y _ {1} , y _ {2}) ] ^ {2}}{\mu (y _ {2} , y _ {2})}\tag{2.3.28}
$$

Note that $\mu$ appears on both sides of eq. (2.3.28), and this equation provides a condition on $\mu$ which does not determine $\mu$ uniquely.

Conversely, suppose we are given a positive-definite, symmetric, bilinear map $\mu:\mathcal{A}\times\mathcal{B}\to\mathbb{R}$ satisfying eq. (2.3.28). Then, for each $y_{1}\in\mathcal{A}$, there exists a unique $y_{2}\in\mathcal{A}$ such that

$$
\frac {1}{2} \Omega (\mathbf {y} _ {1}, \mathbf {y} _ {2}) = \mu (\mathbf {y} _ {1}, \mathbf {y} _ {1})\tag{2.3.29}
$$

and

$$
\mu \left(y _ {2}, y _ {2}\right) = \mu \left(y _ {1}, y _ {1}\right)\tag{2.3.30}
$$

(Uniqueness of $y_2$ follows from the fact that if $y_2' \neq y_2$ also satisfied eqs. (2.3.29) and (2.3.30), then linear combinations of $y_2$ and $y_2'$ would violate eq. (2.3.28).) The association

$$
y _ {1} \rightarrow \frac {1}{2} (y _ {1} + i y _ {2})\tag{2.3.31}
$$

then maps $\mathcal{S}$ onto an n-complex-dimensional subspace, $\mathcal{H}$, of $\mathcal{S}^{\mathbb{C}}$. It is not difficult to show that $\mathcal{H}$ satisfies properties (i)-(iii) (see the discussion following eq. (3.2.16) below). Furthermore, this choice of $\mathcal{H}$ reproduces the given $\mu$ via eq. (2.3.24). Thus, we see that a specification of $\mathcal{H}$ satisfying properties (i)-(iii) is completely equivalent to a specification of real inner product, $\mu$, on $\mathcal{S}$ satisfying eq. (2.3.28). As we shall see, in the field theory case there are significant technical advantages to specifying the quantum theory via a choice of $\mu$ rather than via a choice of $\mathcal{H}$.


<!-- ===== 03_ch3_flat_qft | PDF pages 47-68 | Chapter 3: Quantum Fields in Flat Spacetime (31-52) ===== -->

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


<!-- ===== 04_ch4_curved_qft | PDF pages 69-120 | Chapter 4: Quantum Fields in Curved Spacetime (53-104) ===== -->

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


<!-- ===== 05_ch5_unruh | PDF pages 121-148 | Chapter 5: The Unruh Effect (105-132) ===== -->

## 5 The Unruh Effect

As our first application of quantum field theory in curved spacetime, we return to Minkowski spacetime! In Minkowski spacetime, any one-parameter group of Lorentz boost isometries has orbits which are timelike in a globally hyperbolic region. Hence, we may view this region as a spacetime in its own right and perform the quantum field construction of section 4.3, using Lorentz boosts as the notion of "time translations". We then may compare this construction to the standard quantum field construction for all of Minkowski spacetime given in chapter 3. In particular, we may attempt to express the standard Minkowski vacuum state, $|0\rangle_{M}$, as a state in the folium of the new construction. As we shall see in section 5.1, when we do so, we obtain the remarkable conclusion—known as the "Unruh effect"—that the Minkowski vacuum corresponds to a thermal state in the new construction. In physical terms, this means that when the field is in the standard vacuum state, $|0\rangle_{M}$, an accelerating observer will "feel himself" to be immersed in a thermal bath of particles.

The key geometrical structure in the Minkowski spacetime analysis which gives rise to the thermal state property of $10 >_{\mathrm{M}}$ is the bifurcate Killing horizon generated by the Lorentz boost isometries. The geometry of bifurcate Killing horizons is studied in section 5.2. This will give us the tools needed to generalize the Unruh effect to curved spacetimes possessing a bifurcate Killing horizon, which we shall do in section 5.3.

Although, as we shall emphasize in section 5.3, the Unruh effect is both physically and mathematically distinct from the "Hawking effect" of spontaneous particle creation by black holes, these two effects are very closely related. Indeed, the Unruh effect was discovered in an attempt to gain more insight into the nature of the Hawking effect. The mathematical machinery developed here in the course of our analysis of the Unruh effect will play an important role in our analysis of the Hawking effect, given in chapter 7.

## 5.1 The Unruh Effect in Flat Spacetime

Let us reconsider the construction of quantum field theory in Minkowski spacetime from the perspective of the general prescription for constructing quantum field theory in an arbitrary, globally hyperbolic, stationary spacetime (see section 4.3). Let $\xi^{\mathrm{a}}$ denote an "ordinary time translation" Killing field, corresponding to the "time direction" of some global family of inertial observers. Then eq. (4.3.2) holds, so if $m > 0$ we may apply the stationary quantization prescription of section 4.3. (If $m = 0$ this construction also works for spacetime dimension greater than two; however, infra-red divergences occur when one attempts to apply this construction to two-dimensional Minkowski spacetime.) The result of applying this prescription, of course, is precisely the standard quantum field theory that we previously constructed in section 3.2.

In fact, Minkowski spacetime possesses a three-parameter family of "ordinary time translations", corresponding to the different possible choices of "time direction" for global families of inertial observers. Hence, one could repeat the above construction making a different choice of time translation Killing field. However, it is not difficult to show that the use of a different time translation Killing field gives rise to precisely the same $\mu$, and thus the quantum field construction actually does not depend upon the choice of $\xi^{a}$ (see Chmielowski (1994) for a proof of a generalization of this result). This result may be interpreted as saying that different global families of inertial observers will agree upon the "particle content" of any state of the field.

However, Minkowski spacetime also admits other isometries. In particular, consider the one-parameter group of Lorentz boost isometries generated by the Killing field

$$
\mathrm{b} ^ {\mathrm{a}} = \mathrm{a} [ \mathrm{X} (\partial / \partial \mathrm{T}) ^ {\mathrm{a}} + \mathrm{T} (\partial / \partial \mathrm{X}) ^ {\mathrm{a}} ]\tag{5.1.1}
$$

where $a$ is an arbitrary constant and $T$ and $X$ are global inertial coordinates. Figure 5.1 shows the orbit structure of these isometries. It can be seen from that figure that although $b^{a}$ fails to be globally timelike, it is timelike in the "right wedge" region labeled as "I". Note also that region I is globally hyperbolic. Hence, we can construct a quantum field theory for region I—viewed as a spacetime in its own right—by the prescription of section 4.3, using $b^{a}$ as the timelike Killing vector field. (Note, however, that eq.(4.3.2) is not satisfied, so "infra-red divergences" cannot be ruled out a priori.) The vacuum state, $|0\rangle_{\mathrm{I}}$, for region I obtained by this construction is known as the Rindler vacuum. States in the associated Fock space have a natural particle interpretation for the "stationary observers" of region I, i.e., the observers following orbits of $\mathsf{b}^{\mathsf{a}}$. These observers all undergo uniform acceleration, although this acceleration varies from orbit to orbit. Since the acceleration of the orbit on which $\mathsf{b}^{\mathsf{a}}\mathsf{b}_{\mathsf{a}} = -1$ is $a$, it is conventional to view the orbits of $\mathsf{b}^{\mathsf{a}}$ as corresponding to a family of observers naturally associated with an observer who accelerates uniformly with acceleration $a$. Similarly, the notion of "particles" obtained from this quantum field construction are referred to as the "particles seen by an observer who undergoes uniform acceleration $a$".

![](chapters/05_ch5_unruh/images/page_122_image_2.webp)

Figure 5.1. A spacetime diagram of Minkowski spacetime, showing the four "wedges" determined by the boost Killing field $b^{a}$.

The key question we wish to consider is the following: View the ordinary Minkowski vacuum state, $10 >_{M}$, (i.e., the vacuum state of the standard quantum field construction using an "ordinary time translation" $\xi^{a}$) as an algebraic state. Its restriction to region I defines a state in that spacetime (see the discussion at the end of section 4.5). What is this state when expressed (formally) as a state in the Fock space obtained via the quantum field construction using $b^{a}$ for the spacetime I? In other words, what is the "particle content" of $10 >_{M}$ as seen by accelerated observers?

Before beginning our analysis of this question, it is worth making two comments. First, we already know that the restriction of $|0\rangle_{M}$ to region I cannot equal the Rindler vacuum, $|0\rangle_{I}$, for the simple reason that $|0\rangle_{I}$ defines a pure state on the Weyl algebra, $\mathcal{A}_{I}$, for region I, whereas by the remark at the end of the section 4.5, the restriction of $|0\rangle_{M}$ defines a mixed state. Second, we have no reason to expect that the restriction of $|0\rangle_{M}$ actually lies in the folium of $|0\rangle_{I}$. However, the calculation of the formal expression for the restriction of $|0\rangle_{M}$ as a state in the folium of $|0\rangle_{I}$ is of direct interest for the reasons given below theorem 4.5.2. Thus, we shall not concern ourselves below with such issues as whether eqs. (4.4.2) and (4.4.21) are satisfied for the two constructions. (As it turns out, they are not satisfied, i.e., the restriction of $|0\rangle_{M}$ does not lie in the folium of $|0\rangle_{I}$.)

Our strategy for (formally) expressing the restriction of $10 >_{\mathrm{M}}$ as a state in the folium of $10 >_{\mathrm{I}}$ is as follows: The standard quantum field construction on all of Minkowski spacetime corresponds to choosing the one-particle-Hilbert space, $\mathfrak{H}_1$, to consist of solutions which are purely positive frequency with respect to ordinary time translations generated by $\xi^{\mathrm{a}}$. Now, let $\Sigma$ be a Cauchy surface for Minkowski spacetime which passes through the "bifurcation surface", S, of fig. 5.1. Let $\Sigma_{\mathrm{I}}$ and $\Sigma_{\mathrm{II}}$ denote the portions of $\Sigma$ lying in regions I and II, respectively (so that $\Sigma_{\mathrm{I}}$ and $\Sigma_{\mathrm{II}}$ are Cauchy surfaces for these regions). Consider a second quantum field construction for all of Minkowski spacetime obtained by choosing the one-particle-Hilbert space, $\mathfrak{H}_2$, to be

$$
\mathcal {H} _ {2} = \mathcal {H} _ {\mathrm{I}} \oplus \mathcal {H} _ {\mathrm{II}}\tag{5.1.2}
$$

where $\mathfrak{H}_{\mathrm{I}}$ consists of solutions with initial data with support on $\Sigma_{\mathrm{I}}$ which are positive frequency with respect to $b^{\mathrm{a}}$, and $\mathfrak{H}_{\mathrm{II}}$ consists of solutions with initial data with support on $\Sigma_{\mathrm{II}}$ which are positive frequency with respect to $-b^{\mathrm{a}}$, i.e., $\mathfrak{H}_{\mathrm{I}}$ and $\mathfrak{H}_{\mathrm{II}}$ are the one-particle Hilbert spaces arising from the construction of section 4.3 applied to regions I and II, respectively. (We must use $-b^{\mathrm{a}}$ rather than $b^{\mathrm{a}}$ to define "positive frequency" in region II because $-b^{\mathrm{a}}$ is future-directed there.) We shall use eq. (4.4.23) to compute the action of the "S-matrix" $U:\mathfrak{F}_s(\mathfrak{H}_1)\to \mathfrak{F}_s(\mathfrak{H}_2)$ on $|0\rangle_{M} = |0\rangle_{1}\in \mathfrak{F}_s(\mathfrak{H}_1)$. In this way, we shall (formally) express the Minkowski vacuum as a state in

$$
\mathfrak {F} _ {\mathrm{s}} (\mathfrak {K} _ {2}) \cong \mathfrak {F} _ {\mathrm{s}} (\mathfrak {K} _ {\mathrm{I}}) \otimes \mathfrak {F} _ {\mathrm{s}} (\mathfrak {K} _ {\mathrm{II}})\tag{5.1.3}
$$

By "tracing out" over the states in $\mathfrak{F}_{\mathrm{s}}(\mathfrak{H}_{\mathrm{II}})$ we shall obtain the desired density matrix on $\mathfrak{F}_{\mathrm{s}}(\mathfrak{H}_{\mathrm{I}})$ corresponding to the restriction of $10 > _{\mathrm{M}}$ to region I. Indeed, the intermediate stages of this calculation will yield additional results of interest: The expression yielding $U|0 > _{\mathrm{M}}$ as a state in $\mathfrak{F}_{\mathrm{s}}(\mathfrak{H}_{\mathrm{I}})\otimes \mathfrak{F}_{\mathrm{s}}(\mathfrak{H}_{\mathrm{II}})$ will display the correlations between the particle content seen by accelerating observers in regions I and II.

The following three observations will aid us considerably in our calculation of the S-matrix. First, in terms of the global inertial coordinates T, X, Y, Z, we define advanced and retarded null coordinates U, V by

$$
\mathrm{U} = \mathrm{T} - \mathrm{X}, \mathrm{V} = \mathrm{T} + \mathrm{X}\tag{5.1.4}
$$

Then it is not difficult to show that a solution lies in $\mathfrak{K}_1$ (i.e., it is positive frequency with respect to $T$ in the coordinates $T$, $X$, $Y$, $Z$) if and only if it is positive frequency with respect to $U$ in the coordinates $U$, $V$, $Y$, $Z$ or, equivalently, if and only if it is positive frequency with respect to $V$ in these coordinates.

Second, consider the intersecting null planes, $h_A$ and $h_B$, of fig. 5.1, to which $b^a$ is normal. (As will be discussed further in the next section, these planes comprise a bifurcate Killing horizon.) Then it follows from results from the standard null initial value formulation together with the Holmgren uniqueness theorem that any solution to the Klein-Gordon equation (3.1.2) on Minkowski spacetime is uniquely determined by its restriction to $h_A \cup h_B$ (see proposition 2.5 of Kay and Wald (1991)). Indeed, it is worth pointing out that for the massless Klein-Gordon field in Minkowski spacetime of any dimension greater than two, a considerably stronger result holds: Any solution $\psi \in \delta$ is uniquely determined by its restriction to $h_A$ alone (or, alternatively, to $h_B$ alone). This can be proven most simply by conformally completing Minkowski spacetime and noting that any $\psi \in \delta$ has a smooth extension to this conformal completion (see, e.g., proposition 11.1.1 of Wald (1984a)). In the conformally completed spacetime, the null plane $h_A$ is the past boundary—minus the single generator lying on $\mathfrak{I}^{+}$—of a point $p \in \mathfrak{I}^{+}$ and it also is the future boundary—minus the generator on $\mathfrak{I}^{-}$—of a point $q \in \mathfrak{I}^{-}$. The value of $\psi$ on the two "missing generators" of these boundaries is determined by continuity (in dimension greater than 2). Standard results on the "null cone" initial value formulation then imply that $\psi$ is uniquely determined both in the past of p and in the future of q. Since the union of these sets includes all of Minkowski spacetime, we obtain the claimed stronger result. (This stronger result presumably also holds in the massive case, although I am not aware of a proof.) Note that in two-dimensional Minkowski spacetime—where the above argument breaks down—the null initial value formulation for intersecting null lines (combined with the fact that there is no mathematical distinction between "spacelike evolution" and "time-like evolution") implies that initial data can be freely specified on  $h_{A}$  and  $h_{B}$  independently. However, a solution still is uniquely determined by its restriction to  $h_{A} \cup h_{B}$ , in accord with the more general uniqueness result stated at the beginning of this paragraph.

The third observation is that on $h_A$, the relation between "inertial time" V and "Killing parameter time" v (determined by $b^a\nabla_a v = 1$) is given by

$$
\mathrm{v} = \frac {1}{a} \text {In} | \mathrm{V} |\tag{5.1.5}
$$

To see this, we note that in the coordinates U, V, Y, Z we have

$$
b ^ {a} = a \left[ - U (\partial / \partial U) ^ {a} + V (\partial / \partial V) ^ {a} \right]\tag{5.1.6}
$$

so that on the surface  $h_{A}$  defined by U = 0, we have

$$
a V \frac {\partial v}{\partial V} = 1\tag{5.1.7}
$$

from which eq. (5.1.5) follows immediately. Similarly, on $h_B$ we have

$$
\mathrm{u} = - \frac {1}{\mathrm{a}} \ln | \mathrm{U} |\tag{5.1.8}
$$

where u denotes Killing parameter time on  $h_{B}$ .

The main upshot of the above observations is that in order to decompose a solution $\psi \in \mathcal{S}$ into its positive and negative frequency parts with respect to "ordinary inertial time", it suffices to evaluate $\psi$ on $h_A$ and $h_B$ and take its Fourier transform there (with respect to V on $h_A$ and with respect to U on $h_B$). Similarly, in order to decompose $\psi$ into its positive and negative frequency parts with respect to "accelerating time", it suffices to evaluate $\psi$ on $h_A$ and $h_B$ and take its Fourier transform there (with respect to v on $h_A$ and with respect to u on  $h_{B}$ ). Hence, we can obtain the operators C, D needed to obtain the S-matrix simply by comparing the notions of "positive frequency part" of functions on  $h_{A}$  and  $h_{B}$  determined by the two types of time functions namely, "inertial time" (V or U) and "accelerating time" (v or u). In this manner, we can entirely avoid the necessity of solving the Klein-Gordon equation (3.1.2) to obtain the needed relationships.

Consider, now, a solution, $\psi_{\mathrm{I}\omega}$, to the Klein-Gordon equation (3.1.2) which vanishes in region II and oscillates harmonically with frequency $\omega > 0$ with respect to time defined by $b^a$ in region I. In analogy with the "plane waves" commonly used in ordinary field theory applications, such a solution will not have finite Klein-Gordon norm, i.e., it will not define a normalizable vector in $\mathfrak{H}_I$. Consequently, some of the integrals written down below will not converge absolutely. This difficulty can be cured by working instead with a basis of normalized "wavepackets" of positive frequency solutions, whose frequencies are peaked sharply about $\omega$ (see Hawking (1975) or Wald (1975) for an explicit construction of such an orthonormal basis). We will pass to such a basis in our final expressions, but in order to avoid the cumbersome aspects of using wavepackets, we will simply work directly with $\psi_{\mathrm{I}\omega}$ in our initial calculations.

Let $f_{I\omega}$ denote the restriction of $\psi_{I\omega}$ to $h_A$. Then $f_{I\omega}$ takes the form

$$
\mathsf {f} _ {\mathrm{I} \omega} (V, Y, Z) = \left\{ \begin{array}{c c} h (Y, Z) \exp (- \mathrm{i} \omega v) & V > 0 \\ 0 & V <   0 \end{array} \right.\tag{5.1.9}
$$

We wish to decompose $f_{I\omega}$ into its positive and negative frequency parts with respect to V. (This will directly yield the operators A and B of section 4.4; however, as we shall see, the relations we obtain will allow us to directly obtain $C^{-1}$ and $\hat{E} = \bar{D}\bar{C}^{-1}$, as needed to evaluate the right side of eq. (4.4.23).) Since we have already used the letter "ω" to denote the frequency with respect to v, we use "σ" to denote frequency with respect to V. The Fourier transform of $f_{I\omega}$ with respect to V is

$$
\hat {f} _ {\mathrm{I} \omega} (\sigma , Y, Z) = \frac {1}{\sqrt {2 \pi}} \int_ {- \infty} ^ {\infty} \exp (\mathrm{i} \sigma V) f _ {\mathrm{I} \omega} (V, Y, Z) d V
$$

$$
= \frac {1}{\sqrt {2 \pi}} h (Y, Z) I (\sigma)\tag{5.1.10}
$$

where

$$
\mathrm{I} (\sigma) = \int_ {0} ^ {\infty} \exp (\mathrm{i} \sigma \mathrm{V}) \exp (- \frac {\mathrm{i} \omega}{a} \ln \mathrm{V}) \mathrm{dV}\tag{5.1.11}
$$

where eqs. (5.1.9) and (5.1.5) were used. Note that this integral does not converge absolutely, but the corresponding integral with  $f_{I\omega}$  replaced by a suitable wavepacket would converge.

Now, let $\sigma > 0$. We wish to compare $I(\sigma)$ with $I(-\sigma)$. In order to do so, we extend the "In" function to the complex plane so that its branch cut lies on the negative real axis—and, hence, out of the way of the contour rotations we shall perform below. To evaluate $I(\sigma)$ for $\sigma > 0$, we substitute $V = iy$ and rotate the contour of integration so as to make $y$ real and positive. Using the relation

$$
\ln V = \ln (i y) = \frac {i \pi}{2} + \ln y\tag{5.1.12}
$$

we obtain

$$
\mathrm{I} (\sigma) = \mathrm{i} \exp (\pi \omega / 2 \mathrm{a}) \int_ {0} ^ {\infty} \exp (- \sigma \mathrm{y}) \exp (- \frac {\mathrm{i} \omega}{\mathrm{a}} \ln \mathrm{y}) \mathrm{d} \mathrm{y}\tag{5.1.13}
$$

To obtain a similar expression for  $I(-\sigma)$ , we substitute V = -iy and again rotate the contour to make y real and positive. We obtain

$$
\mathrm{I} (- \sigma) = - \mathrm{i} \exp (- \pi \omega / 2 \mathrm{a}) \int_ {0} ^ {\infty} \exp (- \sigma \mathrm{y}) \exp (- \frac {\mathrm{i} \omega}{\mathrm{a}} \ln \mathrm{y}) \mathrm{dy}\tag{5.1.14}
$$

Consequently, we have for all $\sigma > 0$,

$$
\hat {\mathsf {f}} _ {\mathrm{I} \omega} (- \sigma , \mathrm{Y}, \mathrm{Z}) = - \exp (- \pi \omega / \mathrm{a}) \hat {\mathsf {f}} _ {\mathrm{I} \omega} (\sigma , \mathrm{Y}, \mathrm{Z})\tag{5.1.15}
$$

Consider, now, the "wedge reflection" isometry of Minkowski spacetime given by $(T,X,Y,Z)\rightarrow (-T,-X,Y,Z)$. Under this isometry, regions I and II are interchanged. The induced action of this isometry on an element of $\mathfrak{K}_1$ — i.e., a solution which is purely positive frequency with respect to $b^a$ in region I and which vanishes in region II— maps it into a solution in $\overline{\mathfrak{H}}_{\mathrm{II}}$. We denote by $\overline{f}_{\mathrm{II}\omega}$ the restriction to $h_A$ of the image of $\psi_{\mathrm{I}\omega}$ under the induced action of this isometry. Clearly, we have

$$
\overline {{f}} _ {\mathrm{II} \omega} (V, Y, Z) = \left\{ \begin{array}{c c} 0 & V > 0 \\ h (Y, Z) \exp (- [ i \omega / a ] \ln | V |) & V <   0 \end{array} \right.\tag{5.1.16}
$$

The fact that  $\bar{f}_{II\omega}$  is the "time reflection" of  $f_{I\omega}$  immediately implies that for all  $\sigma$  (positive or negative) we have

$$
\hat {\widetilde {f}} _ {\Pi \omega} (\sigma , Y, Z) = \hat {f} _ {\mathrm{I} \omega} (- \sigma , Y, Z)\tag{5.1.17}
$$

Define the function $F_{\omega}$ on $\mathsf{h}_{\mathsf{A}}$ by

$$
F _ {\omega} = f _ {I \omega} + \exp (- \pi \omega / a) \overline {{f}} _ {I I \omega}\tag{5.1.18}
$$

Then, it follows from eqs. (5.1.15) and (5.1.17) that  $F_{\omega}$  has no negative frequency part with respect to V, i.e., for all  $\sigma > 0$  we have

$$
\hat {F} _ {\omega} (- \sigma , Y, Z) = 0\tag{5.1.19}
$$

Similar results hold, of course, on  $h_{B}$ .

As noted above, solutions of the form $\psi_{\mathrm{I}\omega}$ do not define normalizable elements of $\mathfrak{K}_{\mathrm{I}}$. However, as also noted above, we can choose an orthonormal basis $\{\psi_{\mathrm{iI}}\}$ of $\mathfrak{K}_{\mathrm{I}}$ such that each $\psi_{\mathrm{iI}}$ is sharply peaked about some frequency $\omega_{\mathrm{i}}$. Let $\{\psi_{\mathrm{iII}}\}$ denote the corresponding orthonormal basis of $\mathfrak{K}_{\mathrm{II}}$, obtained by applying the "wedge reflection" isometry to $\{\psi_{\mathrm{iI}}\}$, followed by complex conjugation. Then, to the extent that the peaking of $\psi_{\mathrm{iI}}$ about the frequency $\omega_{\mathrm{i}}$ is very sharp, it follows from eq. (5.1.19) that the solution

$$
\Psi_ {i} = \psi_ {i I} + \exp (- \pi \omega_ {i} / a) \overline {{\psi}} _ {i I I}\tag{5.1.20}
$$

is purely positive frequency with respect to inertial time, and thus defines an element of $\mathfrak{H}_1$. By exactly similar arguments, it follows that

$$
\Psi_ {i} ^ {\prime} = \psi_ {i I I} + \exp (- \pi \omega_ {i} / a) \overline {{\psi}} _ {i I}\tag{5.1.21}
$$

also is purely positive frequency with respect to inertial time.

These facts are precisely what we need to calculate the S-matrix, U. By inspection, we have

$$
\mathbf {C} \Psi_ {\mathrm{i}} = \psi_ {\mathrm{II}}, \mathbf {C} \Psi_ {\mathrm{i}} ^ {\prime} = \psi_ {\mathrm{III}}\tag{5.1.22}
$$

$$
\mathrm{D} \Psi_ {\mathrm{i}} = \exp (- \pi \omega_ {\mathrm{i}} / a) \overline {{\psi}} _ {\mathrm{III}}, \quad \mathrm{D} \Psi_ {\mathrm{i}} ^ {\prime} = \exp (- \pi \omega_ {\mathrm{i}} / a) \overline {{\psi}} _ {\mathrm{II}}\tag{5.1.23}
$$

where $C:\mathcal{H}_1\to \mathcal{H}_2$ and $D:\mathcal{H}_1\rightarrow \overline{\mathcal{H}}_2$ were defined in section 4.4. Hence, from eqs. (5.1.22) and (5.1.23), we obtain

$$
\mathrm{DC} ^ {- 1} \psi_ {\mathrm{iI}} = \exp (- \pi \omega_ {\mathrm{i}} / \mathrm{a}) \overline {{\psi}} _ {\mathrm{III}}\tag{5.1.24}
$$

$$
\mathrm{DC} ^ {- 1} \psi_ {\mathrm{iII}} = \exp (- \pi \omega_ {\mathrm{i}} / a) \overline {{\psi}} _ {\mathrm{iI}}\tag{5.1.25}
$$

Since $\{\psi_{\mathrm{ii}}\}$ and $\{\psi_{\mathrm{iii}}\}$ jointly span $\mathfrak{H}_2 = \mathfrak{H}_1 \oplus \mathfrak{H}_{\mathrm{II}}$, we thus have determined the operator $\mathfrak{E} = \overline{\mathrm{D}} \overline{\mathrm{C}}^{-1}$. The corresponding two-particle state is

$$
\varepsilon^ {\mathrm{ab}} = \prod_ {i} \exp (- \pi \omega_ {i} / a) 2 (\psi_ {i I}) ^ {(a} (\psi_ {i I I}) ^ {b)}\tag{5.1.26}
$$

This yields—in Dirac rather than index notation—

$$
\mathrm{U} \mid 0 > _ {1} = \prod_ {\mathrm{i}} \left\{\sum_ {\mathrm{n} = 0} ^ {\infty} \exp (- n \pi \omega_ {\mathrm{i}} / \mathrm{a}) \ln_ {\mathrm{iI}} > \otimes \ln_ {\mathrm{iII}} > \right\}\tag{5.1.27}
$$

where  $\ln_{ii}>\in\mathfrak{F}_{s}(\mathscr{H}_{I})$  denotes the state corresponding to having n particles in the mode  $\psi_{iI}$  and  $\ln_{iII}>$  denotes the state in  $\mathfrak{F}_{s}(\mathscr{H}_{II})$  with n particles in the mode  $\psi_{iii}$ . Equation (5.1.27) is the desired representation of the ordinary Minkowski vacuum state  $|0\rangle_{1}$  as a state in  $\mathfrak{F}_{s}(\mathscr{H}_{2})$ . The expression is formal in that the right side of eq. (5.1.27) does not define a normalizable element of  $\mathfrak{F}_{s}(\mathscr{H}_{2})$ , i.e., the two quantum field constructions are unitarily inequivalent (as was first shown by Fulling (1973)). Thus, as already mentioned above, eq. (5.1.27) should be interpreted in the manner discussed below theorem 4.5.2.

A striking feature of eq. (5.1.27) is the correlations occurring in the "particle content" of the Minkowski vacuum as seen by accelerating observers in regions I and II. We see that n particles in mode $\psi_{iI}$  will be present in region I if and only if exactly n particles in mode  $\psi_{iII}$  are present in region II. Of course, such correlations are not, in any sense, "new physics." In the standard formulation of the quantum field theory, they correspond to the fact that the correlation functions of the quantum field in the Minkowski vacuum state are nonvanishing at spacelike separated events. All of the correlations in physical observations made by accelerating observers in regions I and II can be derived without representing the Minkowski vacuum in the form (5.1.27). However, eq. (5.1.27) displays these correlations in a very graphic way.

To obtain the density matrix which formally represents the restriction of the Minkowski vacuum to region I, we take the tensor product of the right side of eq. (5.1.27) with its dual, and then take the partial trace of the result with respect to a basis of  $\mathfrak{F}_{s}(\mathfrak{H}_{2})$ . We immediately obtain

$$
\rho = \prod_ {i} \left\{\sum_ {n = 0} ^ {\infty} \exp (- 2 \pi n \omega_ {i} / a) \left| n _ {i I} > <   n _ {i I} \right| \right\}\tag{5.1.28}
$$

where, again, Dirac notation has been used. Now, $n\omega_i$ is precisely the energy of the state $|n_{iI}| >$ "as seen by the accelerating observers". More precisely, the notion of "time translation symmetry" defined by $b^a$ in region I defines a conjugate notion of energy in that region, and the value—above the ground state $|0\rangle_I$—of this energy in the state $|n_{iI}| >$ is $n\omega_i$. Hence, the right side of eq. (5.1.28) is precisely of the form of the thermal density matrix $\exp(-H_I/T)$, where $H_I$ is the Hamiltonian for region I (conjugate to the notion of time translation defined by $b^a$) and where

$$
T = a / 2 \pi\tag{5.1.29}
$$

Thus, the restriction of $|0\rangle_{M}$ to region I is precisely a thermal state with temperature given by eq. (5.1.29). This result—known as the "Unruh effect" (Unruh 1976)—can be interpreted as saying that an accelerating observer "feels himself immersed in a thermal bath of particles" at temperature (5.1.29). Note that in cgs units, eq. (5.1.29) becomes

$$
(T / 1 ^ {\circ} K) \approx (a / 1 0 ^ {2 1} c m / s e c ^ {2})\tag{5.1.30}
$$

so the effect is extremely small for accelerations achievable by macroscopic bodies.

The Unruh effect may appear paradoxical to readers who are used to thinking that quantum field theory is, fundamentally, a theory of "particles", and that the notion of "particles" has objective significance. How can an accelerating observer assert that "particles" are present in region I when any inertial observer would assert that, "in reality", all of Minkowski spacetime is devoid of particles? Which of these two observers is "correct" in his assertion? The answer, of course, is that both observers are correct: It simply happens that the natural notion of "particles" defined by accelerating observers (convenient for characterizing the behavior of "particle detectors"—like the model of section 3.3—which are "time translationally invariant" with respect to $b^{a}$) differs from the natural notion of particles defined by inertial observers (convenient for characterizing the behavior of detectors which are invariant under ordinary time translations). No paradox arises when one views quantum field theory as, fundamentally, being a theory of local field observables, with the notion of "particles" merely being introduced as a convenient way of labeling states in certain situations.

Nevertheless, the same physical predictions must be obtained whether one labels the states of the quantum field theory via the natural labeling of the accelerating observer or that of the inertial observer. Now, when the field is in the Minkowski vacuum state, $10 > _{1}$,—and, thus, is in the thermal density matrix (5.1.28) in the natural labeling given by the accelerating observer—there is a nonzero probability that a particle detector carried by the accelerating observer will make a transition to an excited state. The accelerating observer, of course, would describe this process as being simply the result of the absorption of a "particle" by his detector. The inertial observer must also see this transition in the state of the accelerating detector (as well as the accompanying change in the state of the field), and it is instructive to analyze how he would explain what has occurred. This can be worked out explicitly for the simple model particle detector considered in section 3.3. The result is that the inertial observer would describe this process as the emission of a "particle" by the "detector", accompanied by a change in the state of the detector due to "radiation reaction". Further details of the inertial description of this process can be found in Unruh and Wald (1984).

It should be emphasized that the detailed properties of the "thermal bath seen by accelerating observers" may, in principle, differ significantly from the corresponding properties of an ordinary (i.e., inertial) thermal bath at the same temperature. This point is well illustrated by the following example: Consider two ordinary boxes of gas, the first one undergoing inertial motion (i.e., freely falling in outer space) and the second one placed on a table in the gravitational field of the Earth. There is a well defined notion of a "thermal equilibrium state at temperature T" for each of these boxes. However, for the first box, the density of the gas is uniform throughout the box when it is in its thermal equilibrium state, whereas for the second box, the density of gas in thermal equilibrium is slightly higher at the bottom of the box. Many other properties of the thermal equilibrium states of the two boxes of gas are measurably different. In the same way, there is no reason why, for example, the two-point correlation function for the Minkowski vacuum evaluated along the world line of an accelerating observer need be equal to the two-point correlation function for an ordinary (inertial) thermal equilibrium state at temperature (5.1.29) evaluated along the world line of an inertial observer. In fact, for a scalar field, these two-point correlation functions happen to be equal, and this fact is sometimes (erroneously) regarded as a derivation of the Unruh effect. However, for higher spin fields, this equality of the correlation functions does not hold. We refer the reader to the comprehensive review of Takagi (1986) for further discussion of this issue and other aspects of the Unruh effect in Minkowski spacetime.

Finally, we comment that our demonstration that the restriction of the Minkowski vacuum state, $10 >_{\mathrm{M}}$, to region I is a thermal state (with respect to the notion of time translation defined by $\mathbf{b}^{\mathrm{a}}$) is rather unsatisfactory from the point of view of mathematical precision. What we showed is that the formal expression for the Minkowski vacuum as a density matrix on $\mathfrak{F}_{s}(\mathfrak{H}_{I})$ equals the formal expression for a thermal density matrix on $\mathfrak{F}_{s}(\mathfrak{H}_{I})$. In other words, we are claiming to show that two states are equal by attempting to express them in the folium of the "stationary vacuum state" for region I, but neither of these states actually belongs to that folium! To proceed more rigorously, one must properly define the notion of a "thermal state at temperature T" for a quantum system with a Hamiltonian having continuous spectrum; one cannot define it simply as being the density matrix  $\exp(-H/T)$  (viewed as an operator acting on the folium of the stationary vacuum state of section 4.3), since we do not thereby obtain a normalizable density matrix. What is needed is a characterization of what it means for an algebraic state,  $\omega$ , to be a thermal equilibrium state without presuming that  $\omega$  exists as a density matrix in any particular representation of the field algebra A. Such a characterization is provided by the KMS condition (see, e.g., Bratteli and Robinson (1981)). Thus, the statement that the restriction of the Minkowski vacuum to region I is a thermal state at temperature (5.1.29) can be formulated rigorously by saying that the algebraic state on  $A_{I}$  obtained by restriction of the Minkowski vacuum satisfies the KMS condition at temperature (5.1.29) with respect to the notion of "time translation" defined by  $b^{a}$ .

Remarkably, as pointed out by Sewell (1982), a proof of this mathematically rigorous formulation of the Unruh effect follows directly from results obtained by Bisognano and Wichmann (1976) in work done entirely independently of (and, essentially, simultaneously with) the analysis of Unruh (1976); see Kay (1985) for further discussion. Indeed, the Bisognano-Wichmann theorem holds in the much more general context of axiomatic quantum field theory, thus showing that the results we have obtained above are not restricted merely to the case of linear quantum fields; see also Unruh and Weiss (1984) for an argument for this latter conclusion based upon a path integral approach.

## 5.2 Killing Horizons

The geometrical structure which played the key role in the derivation of the Unruh effect in Minkowski spacetime was the pair of intersecting null planes,  $h_{A}$  and  $h_{B}$ , to which the Killing field,  $b^{a}$ , is normal. In this section, we shall generalize this structure to curved spacetime by defining the notion of a bifurcate Killing horizon and deriving some of its key properties. This will enable us to generalize the Unruh effect to curved spacetime in the next section.

Recall that an isometry, $i:M \to M$, on a spacetime, $(M, g_{ab})$, is a diffeomorphism which leaves the metric invariant. A Killing vector field, $\chi^a$, is the infinitesimal generator of a one-parameter group of isometries, $i_t$. It satisfies

$$
0 = \mathfrak {S} _ {\chi} \mathrm{g} _ {\mathrm{ab}} = 2 \nabla_ {(a \chi_ {\mathrm{b}})}\tag{5.2.1}
$$

where $\nabla_{a}$ is the derivative operator associated with $g_{ab}$ and $\mathfrak{B}$ denotes the Lie derivative.

An important property of an isometry is that its action on a connected spacetime,  $(M, g_{ab})$ , is uniquely determined by its action on a single point  $p \in M$  together with its induced action,  $i^{*}: V_{p} \to V_{i(p)}$ , on the tangent space,  $V_{p}$ , at p. To prove this, we note that isometries map geodesics to geodesics, and that a geodesic through p is uniquely determined by its tangent at p. Thus, the above information is sufficient to determine the action of i on all geodesics through p. More generally, we uniquely determine i on all "broken geodesics" through p, i.e., all curves through p which are piecewise geodesic. However, since any point  $q \in M$  can be connected to p by a broken geodesic, i is uniquely determined on M.

Applying this result to a one-parameter group of isometries, $i_t$, we see that a Killing vector field, $\chi^a$, is uniquely determined by its value and the value of its derivative $F_{ab} \equiv \nabla_a \chi_b = \nabla_{[a} \chi_b]$ at any point $p \in M$. This result may also be proven directly from the equation,

$$
\nabla_ {\mathsf {c}} \nabla_ {\mathsf {a}} \chi_ {\mathsf {b}} = - R _ {\mathsf {a b c d}} \chi^ {\mathsf {d}}\tag{5.2.2}
$$

which is satisfied by any Killing field (see, e.g., Appendix C of Wald (1984a)).

Consider, now, the case of a two-dimensional manifold, M, and suppose a Killing field, $\chi^{a}$, vanishes at a point $p \in M$, i.e., $\chi^{a}(p) = 0$. Then $\chi^{a}$ is determined by the value of the antisymmetric tensor $F_{ab} = \nabla_{a} \chi_{b}$ at p, which is unique up to scaling since is $V_{p}$ two-dimensional. The induced action, $i_{t}^{*}: V_{p} \to V_{i(p)} = V_{p}$ of the group of isometries, $i_{t}$, on the tangent space, $V_{p}$, at p is determined by its "infinitesimal action". However, the infinitesimal action of $i_{t}^{*}$ defines the Lie derivative with respect to $\chi^{a}$, i.e., for all $v^{a} \in V_{p}$, the infinitesimal action of $i_{t}^{*}$ takes $v^{a}$ into

$$
\mathfrak {F} _ {\chi} \mathsf {v} ^ {a} = \mathsf {F} ^ {a} _ {b} \mathsf {v} ^ {b}\tag{5.2.3}
$$

The nature of the map on $V_p$ defined by eq. (5.2.3) depends upon the signature of the metric. (The metric enters eq. (5.2.3) via the raising of an index of $F_{ab}$.) In the case of a metric of Riemannian signature, eq. (5.2.3) is identical to the action of an infinitesimal rotation in a flat, Euclidean space. It follows immediately that $i_t^*: V_p \to V_p$ is simply an ordinary rotation on a tangent space. In particular, when $t$ takes the value $t_0$ corresponding to a "2π-rotation", $i_t^*$ is the identity transformation on $V_p$. By the above uniqueness result, this implies that $i_t$ is the identity transformation on $M$. Consequently, all the orbits of $i_t$ on $M$ are closed (with period $t_0$), and, in a neighborhood of $p$, the orbits have the usual structure of rotations about the "axis" $p$.

On the other hand, for a metric of Lorentz signature, eq. (5.2.3) corresponds to the action of an infinitesimal Lorentz boost in a two-dimensional Minkowski spacetime. Thus, $i_t^*: V_p \to V_p$ is simply an ordinary Lorentz boost. It follows that the orbit structure of $i_t$ in a neighborhood of $p$ has the same structure as shown in fig. 5.1 above.

In n > 2 dimensions with a metric of either Riemannian or Lorentzian signature, exactly the same analysis applies for any Killing field $\chi^{a}$ which vanishes on an (n-2)-dimensional spacelike surface S. In the Lorentzian case, the pair of null surfaces $h_{A}$ and $h_{B}$ (intersecting at S) which are generated by the null geodesics orthogonal to S is called a bifurcate Killing horizon. A bifurcate Killing horizon locally divides the spacetime into four "wedges" I, II, III, IV in the manner shown in fig. 5.1. Note that since $i_{t}^{*}$ takes a null vector orthogonal to S at any $p \in S$ into a multiple of itself, it follows that $i_{t}$ takes null geodesics orthogonal to S into themselves (with a possibly different affine parametrization). Consequently, $\chi^{a}$ must be everywhere tangent to the null geodesics orthogonal to S, i.e., $\chi^{a}$ is normal to both $h_{A}$ and $h_{B}$.

Since bifurcate Killing horizons occur in Lorentzian spacetimes whenever a Killing field vanishes on an (n-2)-dimensional spacelike surface, they can be expected to arise commonly in spacetimes with a high degree of symmetry. An important additional reason for their physical relevance arises from the fact that, under suitable assumptions concerning matter fields and under the assumption of analyticity, it can be shown (Hawking and Ellis 1973) that the event horizon of a stationary black hole must be a Killing horizon, i.e., a null surface to which a Killing field is normal. As will be discussed further in section 6.2, this Killing horizon should comprise a portion of a bifurcate Killing horizon, except in the "degenerate case" of vanishing surface gravity (see below). Thus, bifurcate Killing horizons should arise in essentially all spacetimes representing a stationary black hole.

We now introduce the notion of the surface gravity of an arbitrary (i.e., not necessarily bifurcate) Killing horizon. Let h be a Killing horizon associated with the Killing field $\chi^{\mathrm{a}}$, i.e., $\mathfrak{h}$ is a null hypersurface to which $\chi^{\mathrm{a}}$ is normal. Since, by definition, we have $\chi^{\mathrm{a}}\chi_{\mathrm{a}} = 0$ on $\mathfrak{h}$, the vector $\nabla^{\mathrm{b}}(\chi^{\mathrm{a}}\chi_{\mathrm{a}})$ must be normal to $\mathfrak{h}$. Since $\chi^{\mathrm{a}}$ also is normal to $\mathfrak{h}$, these vectors must be proportional. Hence, there exists a function $\kappa$ on $\mathfrak{h}$—known as the surface gravity of $\mathfrak{h}$—which satisfies

$$
\nabla^ {b} \left(\chi^ {a} \chi_ {a}\right) = - 2 \kappa \chi^ {b}\tag{5.2.4}
$$

everywhere on $h$. By taking the Lie derivative of this equation with respect to $\chi^a$, it follows immediately that $\kappa$ must be constant along each orbit of $\chi^a$ on $h$.

A relatively straightforward calculation (see, e.g., Wald (1984a)) using Killing's equation together with the fact that $\chi_{[a}\nabla_b\chi_c = 0$ on $h$ (since $\chi^{\mathrm{a}}$ is hypersurface orthogonal on $h$) yields the formula

$$
\kappa^ {2} = - \frac {1}{2} \left(\nabla_ {a} \chi_ {b}\right) \left(\nabla a \chi b\right)\tag{5.2.5}
$$

where evaluation on h is understood. It follows from this equation that  $\kappa$  can be expressed as

$$
\kappa = \lim \left[ a (- \chi^ {a} \chi_ {a}) ^ {1 / 2} \right]\tag{5.2.6}
$$

(see, e.g., Wald (1984a) for a derivation), where $a$ denotes the magnitude of the (proper) acceleration of the orbits of $\chi^{a}$ in the region "outside" $h$ where $\chi^{a}$ is timelike, and the limit approaching the horizon is taken. (Note that $\chi^{a}\chi_{a} \to 0$ and $a \to \infty$ in this limit.) In the case of an asymptotically flat spacetime where $\chi^{a}$ approaches a time translation at infinity, it is natural to normalize $\chi^{a}$ so that $\chi^{a}\chi_{a} \to -1$ at infinity. Then $(- \chi^{a}\chi_{a})^{1/2}$ is the "gravitational redshift factor", so eq. (5.2.6) gives $\kappa$ the interpretation of being the "redshifted proper acceleration" of the orbits of $\chi^{a}$ near the horizon. The terminology "surface gravity" derives from this interpretation. If $\chi^{a}$ does not approach a time translation at infinity, a similar interpretation of $\kappa$ as the "redshifted proper acceleration of zero angular momentum observers" can be given; see, e.g., Jacobson and Kang (1993) for further discussion of the various equivalent notions of surface gravity.

Above, we mentioned that  $\kappa$  is constant along each generator of an arbitrary Killing horizon h. A remarkable property of bifurcate Killing horizons is that  $\kappa$  also does not vary from generator to generator, so that $\kappa$ is globally constant on $h$. To see this, we differentiate eq. (5.2.5) on the bifurcation surface $S$ in a direction, $s^a$, tangent to $S$. We obtain

$$
\begin{array}{r l} \kappa s ^ {a} \nabla_ {a} \kappa & = - \frac {1}{2} s ^ {c} (\nabla_ {c} \nabla_ {a} \chi_ {b}) (\nabla^ {a} \chi^ {b}) \\ & = \frac {1}{2} s ^ {c} R _ {a b c} ^ {d} \chi_ {d} \nabla^ {a} \chi^ {b} \\ & = 0 \end{array}\tag{5.2.7}
$$

where we used eq. (5.2.2) in the second line, and we used the fact that $\chi^{\mathrm{a}} = 0$ on S in the last line. Thus, $\kappa$ is constant on S. Since $\kappa$ also is constant along each generator of any Killing horizon, it follows that for any bifurcate Killing horizon, $\kappa$ is constant on $\mathsf{h}_{\mathsf{A}}\cup \mathsf{h}_{\mathsf{B}}$. Note that no use of Einstein's equation was made in this argument, i.e., the constancy of $\kappa$ holds for an arbitrary bifurcate Killing horizon in a spacetime of any dimension. As we shall discuss further in section 6.2, for four-dimensional spacetimes, Einstein's equation together with the dominant energy condition holding for matter implies the constancy of $\kappa$ on any (not necessarily bifurcate) Killing horizon.

We conclude this section by showing that the relationship between "Killing parameter time" and "affine parameter time" on any bifurcate Killing horizon corresponds exactly to the relationships (5.1.5) and (5.1.8) obtained in the particular case of Minkowski spacetime. Using Killing's equation $\nabla_{(a\chi b)} = 0$, we may rewrite eq. (5.2.4) as

$$
\chi^ {a} \nabla_ {a} \chi^ {b} = \kappa \chi^ {b}\tag{5.2.8}
$$

which is just the geodesic equation in nonaffinely parametrized form. It follows immediately that if $v$ is a Killing parameter on $h_A$ i.e., if the function $v$ on the portion of $h_A$ to the future of $S$ satisfies $\chi^a \nabla_a v = 1$, then

$$
\mathrm{V} = \exp (\kappa \mathrm{v})\tag{5.2.9}
$$

is an affine parameter along the null geodesics tangent to  $\chi^{a}$  which generate  $h_{A}$ . Continuing this affine parametrization to the past of S, we find that the relationship between "Killing time" and "affine time" on $h_A$ is given by

$$
v = \frac {1}{\kappa} \left| n | V \right|\tag{5.2.10}
$$

which is of the same form as eq. (5.1.5), as we desired to show. Similarly, on  $h_{B}$ , the relationship between "Killing time" u and "affine time" U is given by

$$
u = - \frac {1}{\kappa} \ln | U |\tag{5.2.11}
$$

## 5.3 The Unruh Effect in Curved Spacetime

Let (M,  $g_{ab}$ ) be a spacetime possessing a bifurcate Killing horizon. We assume, in addition that (M,  $g_{ab}$ ) is globally hyperbolic and possesses a Cauchy surface passing through the bifurcation surface, S. In that case, a global definition of the 4 "wedges" determined by the bifurcate Killing horizon (corresponding to the wedges of Minkowski spacetime shown in fig. 5.1 above) may be given as follows:

$$
\text {Region} \mathrm{I} \quad = \mathrm{I} ^ {-} (\boldsymbol {h} _ {\mathrm{A}}) \cap \mathrm{I} ^ {+} (\boldsymbol {h} _ {\mathrm{B}})\tag{5.3.1a}
$$

$$
\text {Region II} \quad = \mathrm{I} ^ {+} (\mathbf {h} _ {\mathrm{A}}) \cap \mathrm{I} ^ {-} (\mathbf {h} _ {\mathrm{B}})\tag{5.3.1b}
$$

$$
\text {Region III} = \mathrm{J} ^ {+} (\mathrm{S})\tag{5.3.1c}
$$

$$
\text {Region IV} = \mathrm{J} ^ {-} (\mathrm{S})\tag{5.3.1d}
$$

It follows that these regions are disjoint, except for the intersection of regions III and IV on S (see Kay and Wald (1991)). Furthermore, by the arguments given in the previous section (see the discussion below eq. (5.2.3)), $\chi^{\mathrm{a}}$ must be timelike in a neighborhood of the horizon in regions I and II. Note, however, that $\chi^{\mathrm{a}}$ need not be timelike everywhere in regions I and II. Without loss of generality, we may assume that $\chi^{\mathrm{a}}$ is future-directed timelike in region I near the horizon.

Suppose, now, that $\chi^{\mathrm{a}}$ is globally timelike in regions I and II. Then, we can perform the quantum field theory construction for a stationary spacetime (see section 4.3) in each of these two wedges separately. The essential features of this construction are the same as our "non-standard construction" of quantum field theory in Minkowski spacetime based upon the boost Killing field  $b^{a}$  (see section 5.1). As in that construction, states in the Fock spaces obtained thereby have a natural interpretation in terms of particles "seen" by observers in regions I and II who follow orbits of  $\chi^{a}$ .

In Minkowski spacetime, in addition to the one-parameter family of Lorentz boosts which generate the bifurcate Killing horizon, there exist the "ordinary time translation" isometries which are globally timelike over all of Minkowski spacetime and serve to define the standard quantum field theory construction and the usual Minkowski vacuum state $|0\rangle_{\mathrm{M}}$. However, in a general curved spacetime with bifurcate Killing horizon, there will not, in general, exist any globally timelike isometries which would enable us to perform a quantum field theory construction analogous to the standard construction for Minkowski spacetime. Nevertheless, we can proceed as follows. As discussed in section 5.1, in Minkowski spacetime, solutions in the one-particle Hilbert space, $\mathcal{H}_1$, associated with the standard construction are characterized by the fact that their restriction to $\mathsf{h}_{\mathsf{A}}$ is purely positive frequency with respect to "affine time" V and, similarly, their restriction to $\mathsf{h}_{\mathsf{B}}$ is purely positive frequency with respect to U. Now, suppose that in a curved spacetime with bifurcate horizon one had a vacuum state, $\omega$-characterized, say, by the real inner product $\mu:\delta\times\delta\to\mathbb{R}$ or, equivalently, by the one-particle Hilbert space, $\mathcal{H}$, together with a real, linear map, $\mathsf{K}:\delta\to\mathcal{H}$, with dense range—having the property that for all $\psi\in\delta$ the restriction of $\mathsf{K}\psi$ to $\mathsf{h}_{\mathsf{A}}\cup\mathsf{h}_{\mathsf{B}}$ is nonvanishing and is purely positive frequency with respect to V on $\mathsf{h}_{\mathsf{A}}$ and purely positive frequency with respect to U on $\mathsf{h}_{\mathsf{B}}$. Then an exact repetition of the analysis in Minkowski spacetime yields the following results: When $\omega$ is (formally) expressed as a state in $\mathfrak{F}_{s}(\mathfrak{H}_{I})\otimes\mathfrak{F}_{s}(\mathfrak{H}_{II})$, it is precisely of the form (5.1.27) with a replaced by $\kappa$. Furthermore, the restriction of $\omega$ to region I is a thermal equilibrium state (with respect to the notion of time translations determined by $\chi^{a}$) at the Hawking temperature, T, given by

$$
T = \frac {\kappa}{2 \pi}\tag{5.3.2}
$$

Note that the temperature measured locally by any observer following an orbit of $\chi^{\mathrm{a}}$ will differ from eq. (5.3.2) by the ratio of "Killing time" to "proper time" for that observer, so that the locally measured temperature is given by

$$
T = \frac {\kappa}{2 \pi \chi}\tag{5.3.3}
$$

where $\chi$ is the "redshift factor", i.e., $\chi = (-\chi^{\mathrm{a}}\chi_{\mathrm{a}})^{1/2}$. In particular, in view of eq. (5.2.6), this means that the temperature locally measured by a stationary observer very near the horizon will be given by the same formula, eq. (5.1.29), which holds for the Unruh effect in flat spacetime. This result could have been expected on the grounds that the state considered in the above argument corresponds closely to the Minkowski vacuum state, and one would not expect the (finite) spacetime curvature near the Killing horizon to have an important effect in the limit of arbitrarily large acceleration near the horizon.

The above discussion merely postulated the existence of a vacuum state, $\omega$, which satisfies the property that $K\psi$ is purely positive frequency with respect to affine parameter on $h_A$ and $h_B$. However, there is strong motivation for considering states which satisfy this positive frequency condition. As discussed in detail in section 4.6, the expected stress-energy tensor of the quantum field in a state $\omega$ is well defined and nonsingular only when its two-point distribution, $<\phi(x_1)\phi(x_2)>_{\omega}$, is of "Hadamard form" (see eq. (4.6.8)). It turns out that the Hadamard form of the two-point function of a vacuum state together with its invariance under the isometries generated by $\chi^a$ requires solutions in $\mathfrak{H}$ to be purely positive frequency with respect to affine parameter on $h_A$ and $h_B$ in the following sense: Consider a Cauchy surface, $\Sigma_A$, containing a portion of $h_A$ as depicted in fig. 5.2 and consider a solution $\psi_A$ whose restriction to $\Sigma_A$ has support on $h_A$. (As explained in the "note in proof" in Kay and Wald (1991), such solutions, $\psi_A$, are not, in general, smooth [even if their restriction to $\Sigma_A$ is smooth] and hence do not lie in $\delta$. However, states satisfying the Hadamard condition are sufficiently regular that their action can be extended to an enlargement of Weyl algebra containing elements associated with a wide class of such $\psi_A$'s.) Then, as shown by the detailed calculations given in Appendix B of Kay and Wald (1991), for any Hadamard vacuum state, $\omega$, which is invariant under the isometries generated by $\chi^a$, it follows that $\mu(\psi_A,\psi_A)$ must be equal to the Klein-Gordon norm of the positive frequency part of $\psi_A$ on $h_A$ with respect to affine parameter V. Similar results hold for the analogous solutions, $\psi_B$, associated with the horizon, $h_B$. Thus, the condition that solutions in $\mathfrak{H}$ be purely positive frequency with respect to affine parameter on $h_A$ and $h_B$ actually is a consequence of nonsingularity (i.e., Hadamard form) of the vacuum state and its invariance under isometries generated by $\chi^{\mathrm{a}}$. In this regard, it should be noted that the Rindler vacuum state $|0\rangle_{\mathrm{I}}\otimes |0\rangle_{\mathrm{II}}$ in Minkowski spacetime (or its curved spacetime analogs, such as the Boulware vacuum of extended Schwarzschild spacetime) is not of Hadamard form on the horizon, and, indeed, its stress-energy tensor is divergent in the limit as the horizon is approached.

![](chapters/05_ch5_unruh/images/page_141_image_2.webp)

Figure 5.2. A spacetime diagram showing the Cauchy surface $\Sigma_{\mathrm{A}}$.

A mathematically precise and strengthened version of the above results may be stated as follows: Let $\mathcal{A}_0$ denote the subalgebra of the (enlarged) Weyl algebra generated by solutions of the form $\psi_{\mathrm{A}} + \psi_{\mathrm{B}}$. Let $\mathcal{A}_{0\mathrm{I}}$ denote the subalgebra of $\mathcal{A}_0$ generated by solutions of the form $\psi_{\mathrm{AI}} + \psi_{\mathrm{BI}}$, where $\psi_{\mathrm{AI}}$ and $\psi_{\mathrm{BI}}$ vanish in region II. Let $\omega$ be any (not necessarily vacuum or even quasi-free) state which satisfies the Hadamard condition and is invariant under the isometries generated by $\chi^{\mathrm{a}}$. Then the restriction of $\omega$ to $\mathcal{A}_0$ is a (pure) vacuum state, and its restriction to $\mathcal{A}_{0\mathrm{I}}$ is a thermal (i.e., KMS) state at the Hawking temperature (5.3.2). Furthermore, under an additional hypothesis (concerning the absence of "zero modes") $\omega$ is unique (if it exists) on the entire (enlarged) Weyl algebra. A complete proof of these results when $\omega$ is assumed to be quasi-free is given in Kay and Wald (1991). The strengthening of the result to drop the quasi-free assumption is given in Kay (1993).

The above results generalize the Unruh effect to curved spacetimes with a bifurcate Killing horizon. Indeed, these results strengthen the results of section 5.1 in that they show that the thermality of a state in regions I and II of Minkowski spacetime follows merely from its nonsingularity and its isometry invariance under  $b^{a}$ ; the myriad of other special properties of the Minkowski vacuum state  $10 >_{M}$  (such as invariance under the full Poincaré group) are not essential for its thermal nature with respect to  $b^{a}$ .

However, note that the curved spacetime results obtained above are weaker than the results we obtained for Minkowski spacetime in the following two ways: First, thermality is proven only on the ("large") subalgebra $\mathcal{A}_{01}$ rather than on the full Weyl algebra for region I. Second, while uniqueness results are obtained, existence is not proven. Indeed, it is not difficult to show that if $\chi^{\mathrm{a}}$ fails to be globally timelike throughout regions I and II—as occurs, for example, in Kerr spacetime—then no nonsingular, isometry invariant state, $\omega$, can exist (see Kay and Wald (1991)). However, if $\chi^{\mathrm{a}}$ is globally timelike in regions I and II and M is the union of the four "wedges" defined by the bifurcate Killing horizon (so that, in particular, there are no additional horizons), it seems plausible that existence will generally hold. In particular, as will be explained further below, if $\chi^{\mathrm{a}}$ is hypersurface orthogonal (i.e., in the static case) and M is the union of the four "wedges", there is good reason to expect existence to hold unless "infra-red divergences" occur.

An interesting application of the generalization of the Unruh effect to curved spacetime is provided by deSitter spacetime. Suppose we have a nonsingular (i.e., Hadamard) state $\omega$ which is invariant under the full deSitter group. (As shown by Allen (1985), no such state exists for the massless Klein-Gordon field, but such a state was explicitly constructed by Allen in the massive case.) Then $\omega$ is a thermal state (in the appropriate "wedges" of deSitter spacetime) at temperature (5.3.2) for each Killing field in deSitter spacetime which generates a bifurcate Killing horizon. Now, given any timelike geodesic, $\gamma$, in deSitter spacetime, there exists a Killing field $\chi^{\mathrm{a}}$ which is everywhere tangent to $\gamma$ and which generates a bifurcate Killing horizon. We normalize $\chi^{\mathrm{a}}$ so that $\chi^{\mathrm{a}}\chi_{\mathrm{a}} = -1$ on $\gamma$. Then the surface gravity of $\chi^{\mathrm{a}}$ is readily computed to be

$$
\kappa = \sqrt {\Lambda / 3}\tag{5.3.4}
$$

where $\Lambda$ is the cosmological constant. Thus, the result (5.3.2) implies that for the nonsingular deSitter invariant vacuum state, $\omega$, every inertial observer "feels himself to be immersed" in a thermal bath (and located in the "rest frame" of the bath) at temperature

$$
T = \frac {1}{2 \pi} \sqrt {\Lambda / 3}\tag{5.3.5}
$$

(Gibbons and Hawking 1977a).

Another good illustration of the curved spacetime Unruh effect is provided by extended Schwarzschild spacetime, depicted in fig. 5.3. The static Killing field $\chi^{\mathrm{a}}$ of extended Schwarzschild spacetime generates a bifurcate Killing horizon. If we normalize $\chi^{\mathrm{a}}$ so that $\chi^{\mathrm{a}}\chi_{\mathrm{a}} = -1$ at infinity, the surface gravity of $\chi^{\mathrm{a}}$ is calculated to be

$$
\kappa = \frac {1}{4 M}\tag{5.3.6}
$$

where M is the mass of the Schwarzschild spacetime. The analog in extended Schwarzschild spacetime of the Rindler vacuum state  $10>_{I}\otimes10>_{II}$  (for which static observers detect no particles) is known as the Boulware vacuum. As with the Rindler vacuum, the expected stress-energy tensor in the Boulware vacuum is singular on both  $h_{A}$  and  $h_{B}$ . The nonsingular vacuum state on extended Schwarzschild spacetime which is invariant under the isometries generated by  $\chi^{a}$  is known as the Hartle-Hawking vacuum (Hartle and Hawking 1976; Israel 1976). By our results above, such a state will be a thermal state with respect to the notion of time translations generated by  $\chi^{a}$  at temperature

$$
T = \frac {1}{8 \pi M} = \frac {\hbar c ^ {3}}{8 \pi k G M} = 6 \times 1 0 ^ {- 8} \left(\frac {M _ {\odot}}{M}\right) ^ {\circ} K\tag{5.3.7}
$$

![](chapters/05_ch5_unruh/images/page_143_image_9.webp)

Figure 5.3. A conformal diagram of extended Schwarzschild spacetime.

Note that on account of our normalization of $\chi^{\mathrm{a}}$, eq. (5.3.7) corresponds to the temperature measured locally by static observers near infinity.

This thermal property of the Hartle-Hawking vacuum state often is presented as though it were a derivation of the effect of particle creation by a Schwarzschild black hole. This viewpoint is not correct. In a spacetime describing physical gravitational collapse to a black hole, only a portion of regions I and III of fig. 5.3 will be present; regions II and IV will be entirely absent. Hence, in a spacetime describing gravitational collapse, there is no motivation to impose a condition corresponding to nonsingularity of the state on the "past horizon" $h_B$. Indeed, when considered from the point of view of how it might be produced, the Hartle-Hawking vacuum state is highly unphysical, since it corresponds to having incoming thermal radiation from infinity in region I which is correlated with similar incoming radiation from infinity in region II, as well as with radiation emerging from the "white hole" singularity. In fact, as we shall see in chapter 7, the state corresponding to particle creation by a black hole at asymptotically late times after its formation by collapse is a thermal state at temperature (5.3.7) for modes which appear to emerge from the direction of the black hole, but is a vacuum state with respect to modes which are incoming from infinity. In extended Schwarzschild spacetime, this state corresponds to the "Unruh vacuum", which is singular on $h_B$.

The difference in nature between the "Unruh effect" we have been discussing here and the "Hawking effect" of particle creation by black holes (to be discussed in chapter 7) is dramatically illustrated by considering the case of the Kerr metric. As already noted above, it has been proven (Kay and Wald, 1991) that no analog of the Hartle-Hawking vacuum state exists in Kerr spacetime. Thus, there is no analog of the "Unruh effect" in Kerr spacetime. In essence, this is because there is no analog of incoming thermal radiation from infinity with respect to the notion of time translations defined by the Killing field which generates the horizon, since this Killing field has spacelike orbits near infinity. However, there is no corresponding difficulty with the derivation of particle creation in the case where gravitational collapse produces a Kerr black hole.

We conclude this section by giving an alternative "Euclidean derivation" of the Unruh effect which gives considerable insight into why the existence of a nonsingular thermal state at the temperature (5.3.2) should be expected. However, this derivation is applicable only in the static case, i.e., when $\chi^{\mathrm{a}}$ is hypersurface orthogonal.

First, we note that if a choice of $\mu$ has been made satisfying eq. (4.2.7) (or, more generally, eq. (4.5.11))—and a vacuum (or quasi-free) state $10>$ thereby has been defined—the Feynman propagator $\Delta_{F}:\mathfrak{T}\times\mathfrak{T}\to\mathbb{C}$ may be defined as the bi-distribution,

$$
\mathrm{i} \Delta_ {F} (f, g) = \mu (E f, E g) + \frac {\mathrm{i}}{2} [ A (f, g) + R (f, g) ]\tag{5.3.8}
$$

where, as before, A denotes the advanced Green's function, R denotes the retarded Green's function, and $E = A - R$ (see eq. (3.2.22)). It can be seen from eq. (3.2.32) that eq. (5.3.8) corresponds to the formula

$$
\mathrm{i} \Delta_ {F} (\mathbf {x}, \mathbf {x} ^ {\prime}) = <   0 \mid T [ \hat {\phi} (\mathbf {x}) \hat {\phi} (\mathbf {x} ^ {\prime}) ] \mid 0 >\tag{5.3.9}
$$

where T denotes the "time ordered product." It also follows immediately from eq. (5.3.8) that  $\Delta_{F}(x,x')$  is a Green's function for the Klein-Gordon equation, which is symmetric in x and  $x'$  and whose real part is  $(A+R)/2$ .

Conversely, given any symmetric Green's function whose real part is  $(A+R)/2$ , we may reverse the above procedure and use eq. (5.3.8) to define  $\mu$ . If this  $\mu$  satisfies eq. (4.2.7) (or more generally, eq. (4.5.11)), the vacuum (or, respectively, quasi-free) state defined by  $\mu$  will give rise to  $\Delta_{F}$  via eq. (5.3.8)—or, equivalently, eq. (5.3.9)—as its associated Feynman propagator. Thus, the specification of a vacuum (or, more generally, quasi-free) state is equivalent to the specification of a suitable Green's function to serve as a Feynman propagator.

In the case of static spacetimes, the following "Euclidean procedure" is available for constructing a Feynman propagator: Let $t$ denote the Killing parameter in the Lorentzian spacetime such that the level surfaces of $t$ are orthogonal to the static Killing field $\chi^a$. Then the formal substitution $t \to it$ will produce a Riemannian metric. The Riemannian space, $M'$, thereby obtained together with the original Lorentzian spacetime, $M$, may then be viewed as different "real sections" of a single four-complex-dimensional manifold with complex metric. Now, if the Riemannian space is complete, the Klein-Gordon operator (which is elliptic in the Riemannian space) will be essentially self-adjoint on the Hilbert space $L^2(M')$ and therefore—in the absence of "zero modes"—a unique inverse can be defined. One thereby obtains a unique Green's function in the Riemannian space. One may then attempt to define a Feynman propagator in the Lorentzian spacetime by analytic continuation of this Green's function. In the case where $\chi^{\mathrm{a}}$ is globally timelike, it can be shown (Wald 1979b) that this Euclidean construction of a Feynman propagator can indeed be carried out, and it coincides with the Feynman propagator obtained from the static vacuum state constructed by the procedure described in section 4.3.

In the case of interest here—where there is a bifurcate Killing horizon associated with $\chi^{\mathrm{a}}$ and thus, in particular, $\chi^{\mathrm{a}}$ fails to be globally timelike on M—the following interesting phenomenon occurs: The bifurcation surface, S, of the Lorentzian spacetime also lies on the "Euclidean section", so the analytically continued Killing field $\chi^{\mathrm{a}}$ on the Riemannian manifold M' has the property of vanishing on the two-dimensional surface, S. As discussed in section 5.2, this corresponds to S being a "rotation axis" of the isometries generated by $\chi^{\mathrm{a}}$ on M'. Hence, the only way for the Riemannian space M' to be nonsingular in a neighborhood of S is for the orbits of $\chi^{\mathrm{a}}$ on M' to be periodic, with period, P, given by

$$
P = 2 \pi / \kappa\tag{5.3.10}
$$

In other words, one will have a "conical singularity" at S unless such a periodic identification of the "imaginary time coordinate" is made.

If the Riemannian space, M', thereby obtained is complete, a unique Green's function on M' again can be defined. This Green's function obviously will have the periodicity (5.3.10) in "imaginary time". I am not aware of any theorems guaranteeing that such a Green's function on M' can be analytically continued to M so as to yield a Feynman propagator associated with a nonsingular (i.e., Hadamard) vacuum (or quasi-free) state, but it seems plausible that this will be the case except in circumstances where "infra-red divergences" occur (such as for a massless Klein-Gordon field in two-dimensional Minkowski spacetime). If so, then the resulting Feynman propagator clearly will have the property of being "periodic in imaginary time", with period given by eq. (5.3.10).

Now, it is well known that the property of a Feynman propagator being periodic in imaginary time is characteristic of a thermal state at temperature $T = 1 / P$ (see Fulling and Ruijsenaars (1987)).

Thus, assuming that the "Euclidean prescription" does define a nonsingular vacuum state, it will be a thermal state (with respect to the notion of time translations generated by $\chi^{\mathrm{a}}$) at temperature (5.3.2). Note that this "derivation" of the Unruh effect has a weaker status than the derivation previously described above in that a rigorous proof of existence of a nonsingular state has not been given (even on a subalgebra of the Weyl algebra). Furthermore, the properties of the state which make it unique (if it exists) concern the Riemannian Green's function rather than properties of the state in the physical Lorentzian spacetime. In addition, as noted above, this derivation is applicable only in the static case; if $\chi^{\mathrm{a}}$ is not hypersurface orthogonal, analytic continuation in Killing parameter time $t$ would not produce a real Riemannian metric. Nevertheless, this derivation relates in a very simple and clear way the existence of a thermal state at temperature (5.3.2) with geometrical properties of the (analytically continued) spacetime. Indeed, the basic argument does not depend upon the linearity of the quantum field (Gibbons and Perry 1978). For the case of a nonlinear field, it seems reasonable to presume that a nonsingular state could be defined on the Lorentzian spacetime by analytic continuation of n-point correlation functions defined on the Riemannian section. Such a state would then be a thermal equilibrium state at temperature (5.3.2). Thus, this derivation strongly suggests that the Unruh effect in curved spacetime will continue to hold for the case of nonlinear fields.


<!-- ===== 06_ch6_classical_bh | PDF pages 149-166 | Chapter 6: Classical Black Hole Thermodynamics (133-150) ===== -->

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


<!-- ===== 07_ch7_hawking | PDF pages 167-203 | Chapter 7: The Hawking Effect (151-187) ===== -->

## 7 The Hawking Effect

In chapter 5, we saw that in extended Schwarzschild spacetime, the Hartle-Hawking vacuum state—which is uniquely characterized by being everywhere nonsingular (i.e., of Hadamard form) and invariant under the Schwarzschild time translation isometries—is a thermal state at the "Hawking temperature" $\kappa /2\pi$. However, we also noted there that the Hartle-Hawking state has the rather unphysical feature of having incoming thermal radiation in region I of extended Schwarzschild spacetime correlated with similar incoming radiation in region II, as well as with radiation emerging from the "white hole" singularity. It is far from clear, a priori, what the relationship is between the mathematical properties of the Hartle-Hawking state in extended Schwarzschild spacetime and the physical effects that would occur when a black hole is produced in nature by the gravitational collapse of a body. Nevertheless, we shall see in section 7.1 that the analysis of the behavior of a quantum field at sufficiently late times following gravitational collapse to a black hole is closely related mathematically to the analysis of the Unruh effect given in chapter 5. The result of the analysis is the Hawking effect: A black hole will radiate exactly like a blackbody at temperature $\kappa /2\pi$.

One immediate ramification of the Hawking effect is that it solidifies the relationship between black holes and thermodynamics presented in the previous chapter. The surface gravity,  $\kappa$ , is not merely a mathematical analog of temperature, it literally is the physical temperature of a black hole. This strongly suggests that one-fourth of the area of a black hole should be interpreted as its physical entropy. These ideas are discussed in section 7.2.

A further major ramification of the Hawking effect arises when one considers the back-reaction of the quantum field on the black hole. As a result of back-reaction effects, an isolated black hole should completely "evaporate" within a finite time. Although a complete analysis of this phenomenon will have to await a quantum theory of gravity, it would seem difficult to avoid the conclusion that, in this process, an initially pure quantum state will evolve to a mixed state, i.e., "loss of quantum coherence" should occur. This ramification of the Hawking effect is explored in section 7.3.

## 7.1 Particle Creation by Black Holes

We wish to consider quantum field effects in a spacetime corresponding to the gravitational collapse of a body to form a black hole. For simplicity, we shall restrict attention to the case of spherically symmetric collapse to a Schwarzschild black hole. As we shall argue later, the behavior of the quantum field at asymptotically late times depends only upon the asymptotic final state of the black hole, so a nonspherical collapse producing a black hole which merely "settles down" to a Schwarzschild black hole at late times would yield the same results. The modifications to the analysis occurring for the case of collapse to a Kerr black hole (where the phenomenon of "superradiance" occurs) will not be discussed here, but can be found in Hawking (1975) and Wald (1975).

The spacetime geometry corresponding to the gravitational collapse of an initially static, spherical body to a Schwarzschild black hole is shown in fig. 7.1. Since the spacetime geometry is (by assumption) spherically symmetric, by Birkhoff's theorem, the region exterior to the body is isometric to a portion of extended Schwarzschild spacetime. Note, however, that this exterior region corresponds to only a part of regions I and III of fig. 5.3, and analogs of regions II and IV of that figure are entirely absent from fig. 7.1. In particular, no analog of the past horizon, $h_B$, appears in fig. 7.1.

![](chapters/07_ch7_hawking/images/page_167_image_6.webp)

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

![](chapters/07_ch7_hawking/images/page_193_image_2.webp)

Figure 7.2. A conformal diagram of a spacetime in which black hole formation and evaporation occurs. Below the contour labeled "M=M0" the region exterior to the collapsing body is well approximated by the Schwarzschild geometry of the initial mass M0. In a neighborhood of each of the other contours, the spacetime geometry also is well approximated by the Schwarzschild metric, but with a smaller value of mass. The contour labeled "M=0" lies at the retarded time corresponding to the final instant of black hole evaporation. If, for simplicity, we assume that all of the Hawking radiation emerges in the form of massless particles, then the spacetime geometry will be flat above this contour.

The idea that black holes can "evaporate" gives rise to another striking ramification of the Hawking effect: the "loss of quantum coherence." To explain this phenomenon, consider, first, the behavior of the quantum field in the spacetime of fig. 7.1, in which backreaction effects are not taken into account. Our analysis in section 7.1 showed that the state of the field at late times in region I—and, in particular, the particle flux reaching infinity—must be described by a density matrix. In the S-matrix analysis, this occurred because the particles present in region I at late times are strongly correlated with particles which entered the black hole at early times. (As seen from our analysis, these correlations are closely analogous to the correlations occurring between particles in region I and II of fig. 5.1 in the Unruh effect, as described in section 5.1.) In the algebraic viewpoint, this effect may be readily understood in the following manner. Consider a Cauchy surface for the spacetime of fig. 7.1 (such as the Cauchy surface $\Sigma$ shown there) which intersects the black hole event horizon. Break up $\Sigma$ into the portions $\Sigma_{\mathrm{I}}$ and $\Sigma_{\mathrm{III}}$, which, respectively, lie outside and inside the black hole. Consider the globally hyperbolic spacetime regions int $D(\Sigma_{\mathrm{I}})$ and int $D(\Sigma_{\mathrm{III}})$, where D denotes the domain of dependence (see eq. (4.1.3)) and "int" denotes the interior of a set. (Note that $I^{+}(\Sigma_{\mathrm{I}}) \cap \text{int } D(\Sigma_{\mathrm{I}})$ consists precisely of all of region I to the chronological future of $\Sigma$.) Then the fact that in the S-matrix calculation a density matrix must be used to describe the state of the field in region I at late times corresponds simply to the fact that the restriction of the state of the field to the subalgebra associated with the region int $D(\Sigma_{\mathrm{I}})$ yields a mixed state. As discussed near the end of section 4.5, this is to be expected since the domain of determinacy of int $D(\Sigma_{\mathrm{I}})$ is not the entire spacetime. Even if the state on the entire Weyl algebra is taken to be pure, correlations of the field should occur between the regions int $D(\Sigma_{\mathrm{I}})$ and int $D(\Sigma_{\mathrm{III}})$—i.e., between the regions outside and inside the black hole at "time" $\Sigma$.

Consider, now, the spacetime of fig. 7.3, in which back-reaction causes the black hole to "evaporate." In the S-matrix approach, the particles propagating out to infinity again will be described by a density matrix for the same reason as in the spacetime of fig. 7.1: The particles propagating to infinity are correlated with particles which enter the black hole. As in the previous case, particle creation and scattering will be described by an ordinary S-matrix, provided that the particles which propagate into the black hole are represented in the "out" Hilbert space. However, an important difference occurs in the spacetime of fig. 7.3: The black hole disappears from the spacetime, so at late times, the "entire" state of the field is mixed. Thus, if one takes the "out"

![](chapters/07_ch7_hawking/images/page_195_image_2.webp)

Figure 7.3. A conformal diagram illustrating the phenomenon of loss of quantum coherence in a spacetime in which black hole evaporation occurs.

Hilbert space to be the Fock space associated with particles propagating out to infinity at late times, one cannot describe particle creation and scattering by an ordinary S-matrix, since an initial pure state will evolve to a final density matrix. (However, a "superscattering matrix" can be used to describe this scattering; see Hawking (1976) and Wald (1980) for further discussion.) This is the phenomenon of "loss of quantum coherence."

In the algebraic viewpoint, this phenomenon can be understood as follows. Consider the hypersurface, $\Sigma_{2}$, of fig. 7.3, corresponding to a "time" after which the black hole has evaporated. Then int $D(\Sigma_{2})$ includes the "entire future" of the spacetime. However, the domain of determinacy, $\mathfrak{D}$ (int $D(\Sigma_{2})$), of int $D(\Sigma_{2})$ fails to be the entire spacetime, since, in particular, it does not include any portion of the black hole region. Hence, as discussed above, it should not be surprising that the restriction of a pure state, $\omega$, to the subalgebra associated with the region int $D(\Sigma_{2})$ should be mixed, since correlations of the field will occur between this region and the interior of the black hole. On the other hand, the domain of determinacy of the hypersurface $\Sigma_{1}$ plausibly will be the entire spacetime (see Wald (1984b)). In that case, the "evolution" of the state from "time" $\Sigma_{1}$ to "time" $\Sigma_{2}$ will correspond to the restriction of the state from the Weyl algebra of the entire spacetime to the Weyl algebra for int $D(\Sigma_{2})$. Hence, one will obtain evolution from a pure state to a mixed state.

This evolution from a pure state to a mixed state is commonly regarded as corresponding to a serious breakdown of quantum theory. I do not share this view. Exactly the same sort of phenomenon occurs for a massless quantum field in flat spacetime if one considers its evolution from an initial Cauchy hypersurface, $\Sigma_{1}$, (such as a hyperplane) to a final hypersurface, $\Sigma_{2}$, (such as a hyperboloid) which fails to be a Cauchy surface for Minkowski spacetime (see fig. 7.4). In this case, the field in int $D(\Sigma_{2})$ will be correlated with radiation propagating out to infinity rather than radiation propagating into a black hole but the consequence is the same: the final state will be mixed even if the initial state is pure. Thus, again there is a "loss of quantum coherence." Scattering cannot be described using an ordinary S-matrix, and a superscattering matrix must be employed. In both this case and the case of the evaporating black hole, this phenomenon is entirely attributable to the failure of the "final" hypersurface, $\Sigma_{2}$, to be a Cauchy surface, so that the "final state" does not provide a complete description of the "full state" of the field. Thus, in both cases the "breakdown" of ordinary S-matrix scattering is directly attributable to the incompleteness of the characterization of the field in terms of its final state. It should be emphasized that there is no corresponding "breakdown" in any of the local laws governing the behavior of the quantum field. In particular, in both cases all local conservation laws will continue to hold and no qualitatively new phenomena will be seen by any family of observers making measurements over a compact region of spacetime.

![](chapters/07_ch7_hawking/images/page_196_image_4.webp)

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


<!-- ===== 08_appendix | PDF pages 204-210 | Appendix: Hilbert Spaces (188-194) ===== -->

# Appendix: Some Basic Definitions and Constructions Pertaining to Hilbert Spaces

The main purpose of this Appendix is to review some basic definitions and constructions relevant to Hilbert spaces and to introduce an index notation, which is very useful for representing operations in Fock space in a basis independent manner. The definition of a C\*-algebra also will be given.

## A.1 Some Basic Definitions

First, we recall that a vector space, V, over the complex numbers, C, is a set on which is defined an operation of "addition" (which is a map $+:V \times V \to V$) and an operation of "scalar multiplication" (which is a map $×:C \times V \to V$) such that (1) V is an abelian group with respect to addition, with identity element denoted 0. (The bar under 0 will be dropped when there is no danger of confusion with $0 \in \mathbb{C}$.) (2) The scalar multiplication and addition operations satisfy

$$
c _ {1} \times (c _ {2} \times \psi) = (c _ {1} c _ {2}) \times \psi\tag{A.1.1}
$$

$$
\mathrm{C} \times (\psi_ {1} + \psi_ {2}) = \mathrm{C} \times \psi_ {1} + \mathrm{C} \times \psi_ {2}\tag{A.1.2}
$$

$$
(c _ {1} + c _ {2}) \times \psi = c _ {1} \times \psi + c _ {2} \times \psi\tag{A.1.3}
$$

$$
1 \times \psi = \psi\tag{A.1.4}
$$

for all $c, c_1, c_2 \in \mathbb{C}$ and $\psi, \psi_1, \psi_2 \in V$. (Hereafter, the "x" generally will be dropped.)

If $V$ and $W$ are vector spaces, a map $f: V \to W$ is said to be linear if $f(c_1 \psi_1 + c_2 \psi_2) = c_1 f(\psi_1) + c_2 f(\psi_2)$ for all $c_1, c_2 \in \mathbb{C}$ and $\psi_1, \psi_2 \in V$. Similarly, $f$ is said to be antilinear if $f(c_1 \psi_1 + c_2 \psi_2) = \overline{c}_1 f(\psi_1) + \overline{c}_2 f(\psi_2)$, where the bar denotes complex conjugation on $\mathbb{C}$.

A normed vector space consists of a vector space, V, together with a map || || : V→C (called a norm) satisfying

$$
\| c \psi \| = | c | \| \psi \|\tag{A.1.5}
$$

$$
\| \psi_ {1} + \psi_ {2} \| \leq \| \psi_ {1} \| + \| \psi_ {2} \|\tag{A.1.6}
$$

for all $c \in \mathbb{C}$ and $\psi, \psi_1, \psi_2 \in V$. If $V, W$ are normed vector spaces, a map $f: V \to W$ is said to be bounded if there exists $C \in \mathbb{R}$ such that $||f(\psi)||_W \leq C||\psi||_V$ for all $\psi \in V$.

An inner product on a vector space V is a map $<, >: \mathsf{V} \times \mathsf{V} \to \mathbb{C}$ which is linear in its second argument and satisfies $<\overline{\psi_1, \overline{\psi_2}}> = <\psi_2, \psi_1>$ for all $\psi_1, \psi_2 \in \mathsf{V}$ (so that $<, >$ is antilinear in its first argument) and $<\psi, \psi> > 0$ for all $\psi \neq 0$. If $<, >$ is an inner product on V, then an associated norm on V can be defined by $\|\psi\| = (<\psi, \psi>)^{1/2}$.

If $V$ is a normed vector space, a sequence $\{\psi_n\}$ of elements of $V$ is said to be a Cauchy sequence if given $\varepsilon > 0$ there exists $N \in \mathbb{Z}$ such that $||\psi_n - \psi_m|| < \varepsilon$ for all $n, m > N$. If every Cauchy sequence in $V$ converges then $V$ is said to be complete and $V$ is called a Banach space. An inner product space which is complete in the associated norm defined above is called a Hilbert space.

If V is an inner product space which is not necessarily complete, we can construct the metric space completion, $\mathfrak{H}$, of V by taking equivalence classes of Cauchy sequences in V (see, e.g., Reed and Simon (1980)). The inner product space structure of V naturally extends to $\mathfrak{H}$ in such a way as to provide $\mathfrak{H}$ with the structure of a Hilbert space, with V naturally identified with a dense subspace of $\mathfrak{H}$. $\mathfrak{H}$ is called the Hilbert space completion of V.

An algebra, $\mathcal{A}$, over $\mathbb{C}$ is a vector space over $\mathbb{C}$ with an additional "multiplication map" $\mathcal{A} \times \mathcal{A} \to \mathcal{A}$ which is bilinear (i.e., linear in each variable) and satisfies the associative law. We will denote the action of this map on $(\mathrm{A}_1, \mathrm{A}_2) \in \mathcal{A} \times \mathcal{A}$ by $\mathrm{A}_1\mathrm{A}_2$, so the associative law can be expressed as $\mathrm{A}_1(\mathrm{A}_2\mathrm{A}_3) = (\mathrm{A}_1\mathrm{A}_2)\mathrm{A}_3$. An element $I \in \mathcal{A}$ will be said to be an identity element of $\mathcal{A}$ if $\mathrm{AI} = \mathrm{IA} = \mathrm{A}$ for all $A \in \mathcal{A}$.

An algebra, $\mathcal{A}$, will be said to be a $*$-algebra if it possesses an antilinear map $*:\mathcal{A} \to \mathcal{A}$ satisfying $A^{**} = A$ and $(A_1 A_2)^* = A_2^* A_1^*$ for all $A, A_1, A_2 \in \mathcal{A}$.

An algebra, $\mathcal{A}$, will be called a normed algebra if it possesses a vector space norm, $\| \cdot \|$, (defined above) which, in addition, satisfies $\| A_1 A_2 \| \leq \| A_1 \| \| A_2 \|$ for all $A_1, A_2 \in \mathcal{A}$. A normed algebra which also is complete is called a Banach algebra.

If an algebra $A$ has the structure of both a $*$-algebra and a Banach algebra and if, in addition, we have $||A^{*}|| = ||All$ for all $A \in \mathcal{A}$, then $\mathcal{A}$ is called a Banach \*-algebra. Finally, a $C^{*}$-algebra, $\mathcal{A}$, is a Banach \*-algebra which also satisfies $||A^{*}All = ||All^{2}$ for all $A \in \mathcal{A}$.

## A.2 Some Basic Constructions

Let $(V, +, \times)$ denote a set, V, together with an "addition map", +, and "scalar multiplication map", ×, which satisfy the vector space axioms given above. Define a new "scalar multiplication map" $\overline{x} : \mathbb{C} \times V \to V$ by

$$
\mathbf {c} \bar {\times} \psi = \overline {{\mathbf {c}}} \times \psi\tag{A.2.1}
$$

Then it is easily checked that $(\mathsf{V}, +, \overline{\mathsf{x}})$ also satisfies the vector space axioms. The resulting vector space is called the complex conjugate space to the original vector space. If the original vector space is denoted simply as $\mathsf{V}$, the complex conjugate space usually is denoted as $\overline{\mathsf{V}}$. (Note, however, that the notation is potentially confusing since the two vector spaces differ in their scalar multiplication maps rather than their underlying sets. Note, also, that the natural one-to-one, onto correspondence between $\mathsf{V}$ and $\overline{\mathsf{V}}$—resulting from their being constructed from the same underlying set—is anti-linear.) If $\psi \in \mathsf{V}$, we denote the vector in $\overline{\mathsf{V}}$ associated with $\psi$ via this correspondence by $\overline{\psi}$. If $A: \mathsf{V} \to \mathsf{W}$ is a linear map, we denote by $\overline{A}$ the corresponding linear map from $\overline{\mathsf{V}}$ to $\overline{\mathsf{W}}$. Finally, if $<, >$ is an inner product on $\mathsf{V}$, then an inner product on $\overline{\mathsf{V}}$ can be defined by

$$
<   \overline {{\psi}} _ {1}, \overline {{\psi}} _ {2} > \overline {{v}} = <   \psi_ {2}, \psi_ {1} > v\tag{A.2.2}
$$

Let V be a normed vector space. The dual space to V—denoted as  $V^{*}$ —is defined as the set of all bounded linear maps from V into C. The natural notion of addition and scalar multiplication of linear maps gives  $V^{*}$  a natural vector space structure.

Now, let $\mathfrak{H}$ be a Hilbert space. A key result in the theory of Hilbert spaces is the Riesz lemma (see, e.g., Reed and Simon (1980)), which states that every element of $\mathfrak{H}^*$ can be uniquely expressed in the form $<\psi, \cdot>$ for some $\psi \in \mathfrak{H}$, i.e. every bounded linear map from $\mathfrak{H}$ into $\mathbb{C}$ is of the form of "take the inner product with some fixed vector in $\mathfrak{H}$." The Riesz lemma thereby provides a one-to-one, onto, antilinear correspondence between $\mathfrak{H}$ and $\mathfrak{H}^*$. Consequently, we obtain a natural isomorphism (i.e., a one-to-one, onto, linear map)

between $\mathfrak{H}^*$ and the complex conjugate space $\overline{\mathfrak{H}}$. Similarly, $\mathfrak{H}$ and $\overline{\mathfrak{H}}^*$ are naturally isomorphic. The Riesz lemma also guarantees that if $A:\mathfrak{H}_1\to \mathfrak{H}_2$ is a bounded linear map between Hilbert spaces $\mathfrak{H}_1$ and $\mathfrak{H}_2$, then there exists a bounded linear map $A^\dagger :\mathfrak{H}_2\to \mathfrak{H}_1$, called the adjoint of $A$, such that

$$
<   \psi_ {2}, \mathsf {A} \psi_ {1} > _ {2} = <   \mathsf {A} ^ {\dagger} \psi_ {2}, \psi_ {1} > _ {1}\tag{A.2.3}
$$

for all $\psi_{1}\in\mathcal{H}_{1},\psi_{2}\in\mathcal{H}_{2}$.

Next, we define the direct sum of Hilbert spaces. Let $\{\mathfrak{H}_{\alpha}\}$ be an arbitrary collection of Hilbert spaces, indexed by $\alpha$. (We will be interested only with the case where there are at most a countable number of Hilbert spaces, but no such restriction need be made for this construction.) The elements of the Cartesian product, $\times_{\alpha} \mathfrak{H}_{\alpha}$, consist of collections of vectors $\{\psi_{\alpha}\}$ with each $\psi_{\alpha} \in \mathfrak{H}_{\alpha}$. Consider, now, the subset, $V \subset \times_{\alpha} \mathfrak{H}_{\alpha}$, composed of elements for which all but finitely many of the $\psi_{\alpha}$ vanish. Then $V$ has the natural structure of an inner product space. We define the direct sum Hilbert space—denoted $\oplus_{\alpha} \mathfrak{H}_{\alpha}$—to be the Hilbert space completion of $V$. It follows that in the case of a countably infinite collection of Hilbert spaces $\{\mathfrak{H}_i\}$, each $\Psi \in \oplus_{i} \mathfrak{H}_i$ consists of arbitrary sequences $\{\psi_i\}$ such that each $\psi_i \in \mathfrak{H}_i$ and $\sum_{i} ||\psi_i||_i^2 < \infty$.

The tensor product, $\mathfrak{H}_1\otimes \mathfrak{H}_2$, of two Hilbert spaces, $\mathfrak{H}_1$ and $\mathfrak{H}_2$, may be defined as follows. Let V denote the set of linear maps $A:\overline{\mathfrak{H}}_1\to \mathfrak{H}_2$ which have finite rank, i.e., such that the range of A is a finite dimensional subspace of $\mathfrak{H}_2$. Then V has a natural vector space structure. Define an inner product on V by

$$
<   A, B > _ {V} = \operatorname{tr} (A ^ {\dagger} B)\tag{A.2.4}
$$

(The right side of eq. (A.2.4) is well defined, since $A^{\dagger}B:\overline{\mathcal{H}}_{1}\to\overline{\mathcal{H}}_{1}$ has finite rank.) We define $\mathcal{H}_{1}\otimes\mathcal{H}_{2}$ to be the Hilbert space completion of V. It follows that $\mathcal{H}_{1}\otimes\mathcal{H}_{2}$ consists of all linear maps, $A:\overline{\mathcal{H}}_{1}\to\mathcal{H}_{2}$, which satisfy the Hilbert-Schmidt condition, tr $A^{\dagger}A<\infty$. Equivalently, by the Riesz lemma, $\mathcal{H}_{1}\otimes\mathcal{H}_{2}$ consists of all bilinear maps $\alpha:\overline{\mathcal{H}}_{1}\times\overline{\mathcal{H}}_{2}\to\mathbb{C}$ such that

$$
\sum_ {i j} | \alpha (\overline {{e}} _ {1 i}, \overline {{e}} _ {2 j}) | ^ {2} <   \infty\tag{A.2.5}
$$

where  $\{\bar{e}_{1i}\}$  and  $\{\bar{e}_{2j}\}$  are orthonormal bases of  $\overline{K}_{1}$  and  $\overline{K}_{2}$ , respectively.

By induction, the above construction can be extended to define the tensor product, $\mathcal{H}_1\otimes\cdots\otimes\mathcal{H}_n$, of finitely many Hilbert spaces, $\mathcal{H}_1,\ldots,\mathcal{H}_n$. It follows that $\mathcal{H}_1\otimes\cdots\otimes\mathcal{H}_n$ consists of all multilinear maps $\alpha:\overline{\mathcal{H}}_1\times\cdots\times\overline{\mathcal{H}}_n\to\mathbb{C}$ satisfying

$$
\sum | \alpha (\bar {\mathrm{e}} _ {1 i _ {1}}, \dots , \bar {\mathrm{e}} _ {n i _ {n}}) | ^ {2} <   \infty\tag{A.2.6}
$$

If $\mathfrak{H}_1 = \mathfrak{H}_2 = \dots = \mathfrak{H}_n = \mathfrak{H}$, we define the symmetrized tensor product—denoted $\otimes_s\mathfrak{H}$—to be the subspace of the n-fold tensor product space, $\otimes\mathfrak{H}$, consisting of the maps, $\alpha$, which are totally symmetric in the n-variables. The antisymmetrized tensor product—denoted $\otimes_a\mathfrak{H}$—is defined similarly. A notion of tensor product applicable to infinitely many Hilbert spaces has been given by von Neumann (1938).

An important application of the above direct sum and tensor product constructions is the definition of Fock spaces. Let $\mathfrak{K}$ be a Hilbert space. Then the Fock space associated with $\mathfrak{K}$ is defined to be the Hilbert space

$$
\mathfrak {F} (\mathfrak {H}) = \bigoplus_ {n = 0} ^ {\infty} \left(\stackrel {{n}} {{\otimes}} \mathfrak {H}\right)\tag{A.2.7}
$$

where we define $\otimes \mathfrak{K} = \mathbb{C}$. The symmetric Fock space, $\mathfrak{F}_{\mathrm{s}}(\mathfrak{H})$, and antisymmetric Fock space, $\mathfrak{F}_{\mathrm{a}}(\mathfrak{H})$, associated with $\mathfrak{H}$ are defined by

$$
\mathfrak {F} _ {s} (\mathscr {H}) = \bigoplus_ {n = 0} ^ {\infty} \left(\overset {n} {\otimes} _ {s} \mathscr {H}\right)\tag{A.2.8}
$$

$$
\mathfrak {F} _ {a} (\mathfrak {H}) = \bigoplus_ {n = 0} ^ {\infty} \left(\otimes_ {a} ^ {n} \mathfrak {H}\right)\tag{A.2.9}
$$

## A.3 Index Notation

In analyses involving tensors over a finite dimensional vector space, it is very useful at times to employ an abstract index notation. The same is true for analyses involving tensors over an infinite dimensional Hilbert space (Geroch, unpublished) and the purpose of this section is to introduce this notation. It is assumed that the reader is familiar with the abstract index notation in the finite dimensional case (see, e.g., Wald (1984a)).

Given a Hilbert space $\mathfrak{H}$, we can construct the associated Hilbert spaces $\overline{\mathfrak{H}}$, $\mathfrak{H}^*$, and $\overline{\mathfrak{H}}^*$ as in the previous section. In analogy with the index notation commonly employed for spinors (see, e.g., Wald (1984a)), it is natural to use an index notation wherein elements of $\mathfrak{H}$ are denoted as $\psi^{a}$, elements of $\overline{\mathfrak{H}}$ are denoted as $\phi^{a'}$, elements of $\mathfrak{H}^*$ are denoted as $\lambda_{a}$, and elements of $\overline{\mathfrak{H}}^*$ are denoted as $\xi_{a'}$. However, as noted above, using the Riesz lemma, we may identify $\overline{\mathfrak{H}}$ with $\mathfrak{H}^*$ and we may identify $\mathfrak{H}$ with $\overline{\mathfrak{H}}^*$. We shall make these identifications, and thereby eliminate the need for the introduction of primed indices. Thus, in particular, if $\psi^{a} \in \mathfrak{H}$, we shall denote the corresponding element of $\overline{\mathfrak{H}}$ as $\overline{\psi}_{a}$.

In analogy with the finite dimensional case, an element $\psi \in \mathbb{H}^n$ will be denoted as $\psi^{a_1\ldots a_n}$. The subspace $\otimes_{s}\mathcal{H}$ then consists of those elements satisfying

$$
\psi^ {a _ {1} \dots a _ {n}} = \psi^ {(a _ {1} \dots a _ {n})}\tag{A.3.1}
$$

where the round brackets denote symmetrization. An element $\phi \in \mathbb{X}^{\overline{\mathcal{H}}}$ will be denoted as $\phi_{a_1\cdots a_n}$. Similarly, if, for example, $\chi \in \mathcal{H} \otimes \mathcal{H}^*$, then $\chi$ will be denoted as $\chi^{a_b}$. Outer products and contractions of tensors over $\mathcal{H}$ are denoted as in the finite dimensional case. Thus, in particular, the inner product of vectors $\phi, \psi \in \mathcal{H}$ may be denoted as

$$
<   \phi , \psi > = \overline {{\phi}} _ {a} \psi^ {a}\tag{A.3.2}
$$

It should be noted that in the finite dimensional case, $\mathfrak{H} \otimes \mathfrak{H}^*$ is isomorphic to the space of linear maps from $\mathfrak{H}$ into $\mathfrak{H}$, so in that case any linear map $A:\mathfrak{H} \to \mathfrak{H}$ can be represented in the index notation as $A^{a_b}$. However, in the infinite dimensional case, only the Hilbert-Schmidt linear maps (satisfying $\mathrm{trA}^\dagger A < \infty$) define tensors, so index notation will be used only for such Hilbert-Schmidt maps.

An important difference occurring in the infinite dimensional case is that contractions over an upper and lower index involve infinite sums and thus need not always exist. In particular, even if $A: \mathfrak{H} \to \mathfrak{H}$ is Hilbert-Schmidt—and thus defines a tensor, $A^{a_b}$—its trace need not exist. However, the condition (A.2.6) guarantees that compositions of tensors—i.e., contractions over upper and lower indices occurring on different tensors—always is well defined. Thus, for example, although $A^{a_a}$ need not exist, a contraction of the form $A^{a}_{bc}B^{bd}$ or $A^{a}_{bc}B^{bc}$ always is well defined for any $A \in \mathcal{H} \otimes \mathcal{H}^* \otimes \mathcal{H}^*$, $B \in \mathcal{H} \otimes \mathcal{H}$.

We conclude this Appendix by giving the general definition of annihilation and creation operators on a symmetric Fock space, thereby providing a good illustration of the use of the index notation. Let $\mathfrak{H}$ be a Hilbert space and let $\mathfrak{F}_s(\mathfrak{H})$ be its associated symmetric Fock space, as defined at the end of the previous section. In the index notation, a vector $\Psi \in \mathfrak{F}_s(\mathfrak{H})$ can be represented as

$$
\Psi = (\psi , \psi^ {a _ {1}}, \psi^ {a _ {1} a _ {2}}, \dots , \psi^ {a _ {1} \dots a _ {n}}, \dots)\tag{A.3.3}
$$

where, for all $n$, we have $\psi^{a_1 \ldots a_n} = \psi^{(a_1 \ldots a_n)}$. Now, let $\xi^a \in \mathcal{H}$ and let $\bar{\xi}_a$ denote the corresponding element of $\bar{\mathcal{H}}$. The annihilation operator $a(\bar{\xi}) : \mathfrak{F}_s(\mathcal{H}) \to \mathfrak{F}_s(\mathcal{H})$ associated with $\bar{\xi}$ is defined by

$$
\mathsf {a} (\overline {{\xi}}) \Psi = (\overline {{\xi}} _ {a} \psi^ {a}, \sqrt {2} \overline {{\xi}} _ {a} \psi^ {a a _ {1}}, \sqrt {3} \overline {{\xi}} _ {a} \psi^ {a a _ {1} a _ {2}}, \dots)\tag{A.3.4}
$$

(Note that we chose to view the annihilation operator as a function of vectors in $\overline{\mathcal{H}}$ rather than $\mathcal{H}$ in order to make its dependence upon these vectors be linear rather than antilinear. Note also that we dropped the index on $\bar{\xi}_{\mathrm{a}}$ when writing $a(\bar{\xi})$ since its presence in that expression could cause confusion.) Similarly, the creation operator $a^{\dagger}(\xi): \mathcal{F}_{s}(\mathcal{H}) \to \mathcal{F}_{s}(\mathcal{H})$ associated with $\xi^{a}$ is defined by

$$
\mathsf {a} ^ {\dagger} (\xi) \Psi = (0, \psi \xi^ {\mathsf {a} _ {1}}, \sqrt {2} \xi^ (\mathsf {a} _ {1} \psi^ {\mathsf {a} _ {2})}, \sqrt {3} \xi^ {(\mathsf {a} _ {1} \psi^ {\mathsf {a} _ {2} \mathsf {a} _ {3})}, \dots})\tag{A.3.5}
$$

If the domains of $a(\xi)$ and $a^{\dagger}(\xi)$ are defined to be the subspaces of $\mathfrak{F}_s(\mathscr{H})$ such that the norms of the right sides of eqs. (A.3.4) and (A.3.5), respectively, are finite, then it may be verified that $a^{\dagger}(\xi)$ is, indeed, the adjoint of $a(\bar{\xi})$ (see, e.g., Reed and Simon (1980) for the definition of the adjoint of an unbounded operator). It also may be readily verified that $a(\bar{\xi})$ and $a^{\dagger}(\eta)$ satisfy the commutation relation,

$$
[ \mathsf {a} (\overline {{\xi}}), \mathsf {a} ^ {\dagger} (\eta) ] = \overline {{\xi}} _ {\mathsf {a}} \eta^ {\mathsf {a}} \texttt {I}\tag{A.3.6}
$$


<!-- ===== 09_refs_index | PDF pages 211-215,217-221 | References, Notation Index, General Index (195-205) ===== -->

Allen, B. (1985), "Vacuum States in deSitter Space", Phys. Rev. D32, 3136.

Arnold, V.I. (1989), Mathematical Methods of Classical Mechanics (Springer-Verlag, New York).

Ashtekar, A. (1991), Lectures on Non-Perturbative Canonical Gravity (World Scientific Press, Singapore).

Ashtekar, A., and Magnon, A. (1975), "Quantum Fields in Curved Space-Times", Proc. Roy. Soc. Lond. A346, 375.

Banks, T. Susskind, L., and Peskin, M.E. (1984), "Difficulties for the Evolution of Pure States into Mixed States", Nucl. Phys. B244, 125.

Bardeen, J.M., Carter, B., and Hawking, S.W. (1973), "The Four Laws of Black Hole Mechanics", Commun. Math. Phys. 31, 161.

Bekenstein, J.D. (1974), "Generalized Second Law of Thermodynamics in Black Hole Physics", Phys. Rev. D9, 3292.

Bekenstein, J.D. (1981), "Universal Upper Bound on the Entropy-to-Energy Ratio for Bounded Systems", Phys. Rev. D23, 287.

Bombelli, L., Koul, R.K., Lee, J., and Sorkin, R.D.(1986), "Quantum Source of Entropy for Black Holes", Phys. Rev. D34, 373.

Birrell, N.D., and Davies, P.C.W. (1982), Quantum Fields in Curved Space (Cambridge University Press, Cambridge)

Bisognano, J.J., and Wichmann, E.H. (1976), "On the Duality Condition for Quantum Fields", J. Math. Phys. 17, 303.

Braden, H.W., Whiting, B.F., and York, J.W. (1987), "Density of States for the Gravitational Field in Black Hole Topologies", Phys. Rev. D36, 3614.

Bratteli, O., and Robinson, D.W. (1981) Operator Algebras and Quantum Statistical Mechanics II (Springer-Verlag, New York).

Brown, J.D., Comer, G.L., Martinez, E.A., Melmed, J., Whiting, B.F., and York, J.W. (1990), "Thermodynamic Ensembles and Gravitation", Class. Quantum Grav. 7, 1433.

Brown, J.D., and York, J.W. (1993a), "Quasilocal Energy and Conserved Charges Derived from the Gravitational Action", Phys. Rev. D47, 1407.

Brown, J.D., and York, J.W. (1993b), "Microcanonical Functional Integral for the Gravitational Field", Phys. Rev. D47, 1420.

Callen, C.G., Giddings, S.B, Harvey, J.A., and Strominger, A. (1992), "Evanescent Black Holes", Phys. Rev. D45, 1005.

Chernoff, P.R. (1981), "Mathematical Obstructions to Quantization", Hadronic Journal 4, 879.

Chmielowski, P. (1994), "States of a Scalar Field on Spacetimes with Two Isometries with Timelike Orbits", Class. Quant. Grav. 11, 41.

Christodoulou, D. (1994), "Examples of Naked Singularity Formation in the Gravitational Collapse of a Scalar Field", Ann. Math. (in press).

DeWitt, B.S. (1975), "Quantum Field Theory in Curved Spacetime", Phys. Rep. 19, 295.

Dieckmann, J. (1988), "Cauchy Surfaces in Globally Hyperbolic Spacetimes", J. Math. Phys. 29, 578.

Dimock, J. (1980), "Algebras of Local Observables on a Manifold", Commun. Math. Phys. 77, 219.

Dimock, J. (1982), "Dirac Quantum Fields on a Manifold", Trans. Amer. Math. Soc. 269, 133.

Dimock, J. (1985), "Scattering for the Wave Equation on the Schwarzschild Metric", Gen. Rel. and Grav. 17, 353.

Dimock, J. (1992), "Quantized Electromagnetic Field on a Manifold", Rev. Math. Phys. 4, 223.

Dimock, J., and Kay, B.S. (1987), "Classical and Quantum Scattering Theory for Linear Scalar Fields on the Schwarzschild Metric. I", Ann. Phys. 175, 366.

Fell, J.M. (1960), "The Dual Spaces of C\*-Algebras", Trans. Am. Math. Soc. 94, 365.

Fredenhagen, K., and Haag, R. (1990), "On the Derivation of the Hawking Radiation Associated with the Formation of a Black Hole", Commun. Math. Phys. 127, 273.

Frolov, V.P. (1992), "Two-Dimensional Black Hole Physics", Phys. Rev. D46, 5383.

Frolov, V.P., and Page, D.N. (1993), "Proof of the Generalized Second Law for Quasistationary Semiclassical Black Holes", Phys. Rev. Lett. 71, 3902.

Fulling, S.A. (1973), "Nonuniqueness of Canonical Field Quantization in Riemannian Space-Time", Phys Rev. D7, 2850.

Fulling, S.A. (1989), Aspects of Quantum Field Theory in Curved Spacetime (Cambridge University Press, Cambridge).

Fulling, S.A., Narcowich, F., and Wald, R.M. (1981), "Singularity Structure of the Two-Point Function in Quantum Field Theory in Curved Spacetime. II", Ann. Phys. 136, 243.

Fulling, S.A., and Ruijsenaars (1987), "Temperature, Periodicity, and Horizons", Phys. Rep. 152, 135.

Fulling, S.A., Sweeny, M., and Wald, R.M. (1978), "Singularity Structure of the Two-Point Function in Quantum Field Theory in Curved Spacetime", Commun. Math. Phys. 63, 257.

Garabedian, P.R. (1964), Partial Differential Equations (Wiley, New York).

Geroch, R. (1970), "Domain of Dependence", J. Math. Phys. 11, 437.

Gibbons, G.W., and Hawking, S.W. (1977a), "Cosmological Event Horizons, Thermodynamics, and Particle Creation", Phys. Rev. D15, 2738.

Gibbons, G.W., and Hawking, S.W. (1977b), "Action Integrals and Partition Functions in Quantum Gravity", Phys. Rev. D15, 2752.

Gibbons, G.W., and Perry, M.J. (1978), "Black Holes and Thermal Green's Functions", Proc. Roy. Soc. Lond. A358, 467.

Gotay, M.J. (1980), "Functorial Geometric Quantization and Van Hove's Theorem", Int. J. Theor. Phys. 19, 139.

Haag, R. (1992), Local Quantum Physics (Springer-Verlag, Berlin).

Haag, R., and Kastler, D. (1964), "An Algebraic Approach to Quantum Field Theory", J. Math. Phys. 5, 848.

Hadamard, J. (1923), Lectures on Cauchy's Problem in Linear Partial Differential Equations (Yale University Press, New Haven).

Hartle, J.B., and Hawking, S.W. (1976), "Path-Integral Derivation of Black Hole Radiance", Phys. Rev. D13, 2188.

Hawking, S. (1971), "Gravitational Radiation From Colliding Black Holes", Phys. Rev. Lett. 26, 1344.

Hawking, S.W. (1975), "Particle Creation by Black Holes", Commun. Math. Phys. 43, 199.

Hawking, S.W. (1976), "Breakdown of Predictability in Gravitational Collapse", Phys. Rev. D14, 2460.

Hawking, S.W., and Ellis. G.F.R. (1973), The Large Scale Structure of Space-Time (Cambridge University Press, Cambridge).

Hawking, S.W., and Hartle, J. (1972), "Energy and Angular Momentum Flow into a Black Hole", Commun. Math. Phys. 27, 283.

Huang, K. (1963), Statistical Mechanics (Wiley, New York).

Isham, C.J. (1984), "Topological and Global Aspects of Quantum Theory", in Relativity, Groups, and Topology II, ed. B.S. DeWitt and R. Stora (North-Holland, Amsterdam).

Israel, W. (1976), "Thermo-Field Dynamics of Black Holes", Phys. Lett. 57A, 107.

Israel, W. (1986), "Third Law of Black Hole Dynamics: A Formulation and Proof", Phys. Rev. Lett. 57, 397.

Iyer, V. and Wald, R.M. (1994), "Some Properties of Noether Charge and a Proposal for Dynamical Black Hole Entropy", Phys. Rev. D (in press).

Jacobson, T.A. (1993), "Black Hole Radiation in the Presence of a Short Distance Cutoff", Phys. Rev. D48, 728.

Jacobson, T.A., and Kang, G. (1993), "Conformal Invariance of Black Hole Temperature", Class. Quant. Grav. 10, L1.

Kay, B.S. (1978), "Linear Spin-Zero Quantum Fields in External Gravitational and Scalar Fields", Commun. Math. Phys. 62, 55.

Kay, B.S. (1985), "The Double-Wedge Algebra for Quantum Fields on Schwarzschild and Minkowski Spacetimes", Commun. Math. Phys. 100, 57.

Kay, B.S. (1988), "Quantum Field Theory in Curved Spacetime", in Differential Geometrical Methods in Theoretical Physics, ed. K. Bleuler and M. Werner (Reidel, Dordrecht).

Kay, B.S. (1992), "The Principle of Locality and Quantum Field Theory on (Non Globally Hyperbolic) Curved Spacetimes", Reviews in Mathematical Physics (Special Issue), 167.

Kay, B.S. (1993), "Sufficient Conditions for Quasifree States and an Improved Uniqueness Theorem for Quantum Fields on Spacetimes with Horizons", J. Math. Phys. 34, 4519.

Kay, B.S., and Wald, R.M. (1991), "Theorems on the Uniqueness and Thermal Properties of Stationary, Nonsingular, Quasifree States on Spacetimes with a Bifurcate Killing Horizon", Phys. Rep. 207, 49.

Lansford, O.E. (1971), "Selected Topics in Functional Analysis", in Statistical Mechanics and Quantum Field Theory, ed. C. DeWitt and R. Stora (Gordon and Breach, New York).

Lee, J., and Wald, R.M. (1990), "Local Symmetries and Constraints", J. Math. Phys. 31, 725.

Parker, L. (1969), "Quantized Fields and Particle Creation in Expanding Universes", Phys. Rev. 183, 1057.

Racz, I., and Wald, R.M. (1992), "Extensions of Spacetimes with Killing Horizons", Class. Quant. Grav. 9, 2643.

Radzikowski, M. (1992), "The Hadamard Condition and Kay's Conjecture in (Axiomatic) Quantum Field Theory in Curved Spacetime", Ph. D. thesis, Princeton University.

Reed, M., and Simon, B. (1980), Functional Analysis (Academic Press, London).

Russo, J.G., Susskind, L., and Thorlacius, L. (1992), "End Point of Hawking Radiation", Phys. Rev. D46, 3444.

Schoen, R., and Yau, S.-T. (1983), "The Existence of a Black Hole due to Condensation of Matter", Commun. Math, Phys. 90, 575.

Segal, I.E. (1963), Mathematical Problems of Relativistic Physics (Am. Math. Soc., Providence).

Segal, I.E. (1967), "Representations of the Canonical Commutation Relations", in Applications of Mathematics to Problems in Theoretical Physics, ed. F. Lurcat (Gordon and Breach, New York).

Sewell, G.L. (1982), "Quantum Fields on Manifolds: PCT and Gravitationally Induced Thermal States", Ann. Phys. 141, 201.

Shale, D. (1962), "Linear Symmetries of Free Boson Fields", Trans. Am. Math. Soc. 103, 149.

Simon, B. (1972), "Topics in Functional Analysis", in Mathematics of Contemporary Physics, ed. R.F. Streater (Academic Press, London).

Simon, J.Z. (1990), "Higher Derivative Lagrangians, Nonlocality, Problems, and Solutions", Phys. Rev. D41, 3720.

Slawny, J. (1972), "On Factor Representations and the C\*-Algebra of the Canonical Commutation Relations", Commun. Math. Phys. 24, 151.

Streater, R.F., and Wightman, A.S. (1964), PCT, Spin and Statistics, and All That (Benjamin, New York).

Sudarsky, D., and Wald, R.M. (1992), "Extrema of Mass, Stationarity and Staticity, and Solutions to the Einstein-Yang-Mills Equations", Phys. Rev. D46, 1453.

't Hooft, G. (1991), "The Black Hole Horizon as a Quantum Surface", Physica Scripta T36, 247.

't Hooft, G. (1992), "Scattering Matrix for a Quantized Black Hole", in Black Hole Physics., ed. V. DeSabbata and Z. Zhang, (Kluwer Academic Publishers, Dordrecht).

Tagaki, S. (1986), "Vacuum Noise and Stress Induced by Uniform Acceleration", Prog. Theor. Phys. Suppl. 88, 1.

Thorne, K.S., Zurek, W.H., and Price, R.H. (1986), "The Thermal Atmosphere of a Black Hole", in Black Holes: The Membrane Paradigm, ed. K. S. Thorne, R. H. Price, and D. A. MacDonald (Yale University Press, New Haven).

Unruh, W.G. (1976), "Notes on Black Hole Evaporation", Phys. Rev. D14, 870.

Unruh, W.G., and Wald, R.M. (1984), "What Happens When an Accelerating Observer Detects a Rindler Particle", Phys. Rev. D29, 1047.

Verch, R. (1994), "Local Definiteness, Primarity, and Quasiequivalence of Quasi-free Hadamard Quantum States in Curved Spacetime", Commun. Math. Phys. 160, 507.

von Neumann, J. (1938), "On Infinite Direct Products", Composito Mathematica 6, 1.

Wald, R.M. (1975), "On Particle Creation by Black Holes", Commun. Math. Phys. 45, 9.

Wald, R.M. (1976), "Stimulated Emission Effects in Particle Creation near Black Holes", Phys. Rev. D13, 3176.

Wald, R.M. (1977), "The Back Reaction Effect in Particle Creation in Curved Spacetime", Commun. Math. Phys. 54, 1.

Wald, R.M. (1978a), "Trace Anomaly of a Conformally Invariant Quantum Field in Curved Spacetime", Phys. Rev. D17, 1477.

Wald, R.M. (1978b), "Axiomatic Renormalization of the Stress Tensor of a Conformally Invariant Field in Conformally Flat Spacetimes", Ann. Phys. 110, 472.

Wald, R.M. (1979a), "Existence of the S-Matrix in Quantum Field Theory in Curved Spacetime", Ann. Phys. 118, 490.

Wald, R.M. (1979b), "On the Euclidean Approach to Quantum Field Theory in Curved Spacetime", Commun. Math. Phys. 70, 221.

Wald, R.M. (1980), "Quantum Gravity and Time Reversibility", Phys. Rev. D21, 2742.

Wald, R.M. (1984a), General Relativity (University of Chicago Press, Chicago).

Wald, R.M. (1984b), "Black Holes, Singularities, and Predictability", in Quantum Theory of Gravity, ed. S.M. Christensen (Adam Hilger Press, Bristol).

Wald, R.M. (1986), "Black Holes and Quantum Coherence", Found. of Phys. 16, 501.

Wald, R.M. (1988), "Black Hole Thermodynamics", in Highlights in Gravitation and Cosmology, ed. B. R. Iyer, A. Kembhavi, J. V. Narlikar, and C. V. Vishveshwara, (Cambridge University Press, Cambridge).

Wald, R.M. (1992), "Black Holes and Thermodynamics", in Black Hole Physics., ed. V. DeSabbata and Z. Zhang, (Kluwer Academic Publishers, Dordrecht)

Wald, R.M. (1993a), "The First Law of Black Hole Mechanics", in Directions in General Relativity, Vol.1, ed. B.L. Hu, M.P. Ryan, and C.V. Vishveshwara, (Cambridge University Press, Cambridge).

Wald, R.M. (1993b), "Weak' Cosmic Censorship", in PSA 1992, volume 2, ed. by M. Forbes D. Hull and K. Okruhlik, Philosophy of Science Association (East Lansing, 1993).

Wald, R.M. (1993c), "Black Hole Entropy is the Noether Charge", Phys. Rev. D48, R3427.

Woodhouse, N. (1980) Geometric Quantization (Clarendon Press, Oxford).

Zurek, W.H., and Thorne, K.S. (1986), "Statistical Mechanical Origin of the Entropy of a Rotating, Charged Black Hole", Phys. Rev. Lett. 54, 2171.

a, a† annihilation and creation operators 22, 194
A Weyl algebra 74
A⊙ subalgebra of A associated with spacetime region ⊙ 84
C,D operators arising in solving for the S-matrix 68
D(⊙) domain of determinacy of ⊙ 84
D(Σ) domain of dependence of Σ 55
E advanced minus retarted Green's function 43
Fs(H) symmetric Fock space 192
φ Klein-Gordon scalar field 32, 54
ˆf(f) Klein-Gordon (smeared) field operator 45, 59
gab spacetime metric 1
H one-particle Hilbert space 25, 27, 33, 38, 40–42, 58, 63
Hin "in" one-particle Hilbert space 64
Hout "out" one-particle Hilbert space 64
H complex conjugate space to H 190–91
hA, hB portions of a bifurcate Killing horizon 120
h+ future horizon 134
j+, j- null infinity 133
K "projection map" from ♂ to H 28, 38, 42
κ surface gravity 121
M spacetime manifold 1
M phase space 11, 36, 57
μ inner product on ♂ used for the construction of H 29, 41, 58
π momentum density 36, 57
δ vector space of (real) classical solutions 13, 36–37, 57–58
δC complexification of ♂ 24
δμ Cauchy completion of ♂ in the inner product μ 41
δ⊙ subspace of classical solutions associated with spacetime region ⊙ 84
T space of "test functions" 43, 58
Tab stress-energy tensor of φ 85
U S-matrix 64, 66 (also used as affine parameter on hB 109, 123)
v Killing parameter on hA 110, 122
V affine parameter on hA 109, 122–23
Ω symplectic structure on M or ♂ 14–15, 37, 58 (also used for

angular velocity of the horizon 140)

$\Omega (y,\cdot)$ function (or corresponding quantum observable) on $\mathfrak{M}$ or $\delta$ obtained from $\Omega$ 15

$\hat{\Omega} (\psi ,\cdot)$ quantum observable corresponding to $\Omega (\psi ,\cdot)$ 26,39,59

Italic page numbers denote definitions.

adjoint 191

ADM Hamiltonian 144

algebra 189; C\*- 190; von Neumann 79; Weyl 74

algebraic formulation 73–85; for fermion fields 104

angular velocity of horizon 140

annihilation operator 22, 194

antilinear map 188

area theorem 137-39

asymptotic completeness 153, 154–55

back-reaction 86, 98–100; for black holes 175–77, 186–87

baryon nonconservation 177–78

bifurcate Killing horizon 120, 120–23, 140–41

black holes 6–8, 133–34; area theorem 137–39; classical properties of 133–50; evaporation of 175–87; particle creation by 152–63; predictable 137; thermodynamic laws of 7–8, 139–50, 163–75

Bogoliubov transformation 69

Boulware vacuum 126, 128, 160–61

buoyancy force 168–71

C\*-algebra 190; net of 84

Cauchy surface 55–56

charged scalar field 101-3

coherence, quantum: loss of 178–85, 187

commutation relations: of annihilation and creation operators 22, 194; of fundamental quantum observables 18, 37, 45–46

complex conjugate space 190

complex structure 41

cosmic censorship 135–37 creation operator 194  
cyclic vector 76  
density matrix: in Hawking effect 179–80; in Unruh effect 115  
deSitter spacetime 127–28  
DeWitt-Schwinger expansion 93  
dilaton gravity 185–87  
direct sum 191  
domain of dependence 55  
domain of determinacy 84  
dual space 190  
electromagnetic field, quantum theory of 101  
entropy, of black hole 163–64; in general theory of gravity 145–47; generalized 166  
Euclidean methods 129–32, 164–66  
event horizon 134, 137–39, 140–41  
Fell's theorem 81  
fermion fields 103–4  
Feynmann propagator 130, 130–32  
field operator 45, 59  
first law 141–47  
Fock space 192  
folium 76  
fundamental observables 74  
generalized second law 166, 166–75  
global hyperbolicity 56  
GNS construction 76  
Green's functions 43–46, 56, 58, 93, 130–32  
Hadamard bi-distribution 92  
Hadamard state 95, 95–97, 125–26, 161–62  
Hamiltonian: in classical mechanics 11–13; for field-particle detector system 47; for general relativity 144; for harmonic oscillator 21–22;

Hamiltonian diagonalization 65

harmonic oscillator 21–30

Hartle-Hawking vacuum 128, 128–29, 151, 155, 161

Hawking effect 8–9, 151–63, 157

Hawking temperature 124

Hilbert space 189; completion 189; direct sums of 191; for quantum field 33–34, 38, 40–43, 46, 58, 102–4; in stationary spacetimes 63; tensor products of 191–92. See also "in" representation; one-particle Hilbert space; "out" representation horizon 134, 134–35. See also event horizon; Killing horizon

"in" representation 64; for black hole 153

index notation 192–94

infra-red divergences 38, 61, 83, 93, 97, 131

inner product 189; Klein-Gordon 38

interacting fields: See nonlinear fields

irreducible representation 19, 83–84

isometry 118

Kerr black hole 127, 129, 141, 149, 152

Killing horizon 120, 120–23, 140–41; degenerate 141

Killing vector field 118

Klein-Gordon inner product 38

KMS condition 118, 126

lapse function 57, 144

lifetime, of black hole 177

linear dynamical system 14

linear map 188

Maxwell field, quantum theory of 101

measurement theory, in algebraic approach 78–81

mixed state 83, 84–85

momentum density 36, 57

Noether charge 146

nonlinear fields 118, 132, 162–63

norm 188-89

normal ordering 87–88

null energy condition 138

one-particle Hilbert space 25, 27–30, 33–34, 38, 40–43, 46, 51, 58, 63, 103

"out" representation 64; for black hole 153–54, 157, 179–80

particle creation 71; by black holes 152–63

particle, definition of 2–4, 46–52, 59–60, 63–64, 116, 159

particle detector 47–51, 63, 116

partition function 164

phase space 11, 36, 57

"point-splitting" regularization 87–88, 91–94, 99

Poisson bracket 13–14, 15, 37; relationship with commutators 17–18, 20

positive frequency 23, 25, 27, 33–34, 38, 40, 61, 63, 71

positivity condition 74, 75

propagator: See Feynmann propagator; Green's functions; two-point function

pure state 83, 84–85

quasi-free state 77,84

Reeh-Schlieder theorem 85

regularization, of stress-energy tensor: See "point-splitting" regularization

remnant, of black hole 183–84

Riesz lemma 190

Rindler vacuum 107, 126

runaway solution 99–100

S-matrix 64, 66–71, 83; in Hawking effect 154–59; in Unruh effect, 114

second law: area theorem 137–39; generalized 166–75

semiclassical approximation: See back-reaction

shift vector 57, 144

solution space 17, 36–37, 57–58, 101

spontaneous emission 51, 71

squeezed vacuum state 29, 71

state, algebraic 74

stationary spacetimes, quantum field

theory in 61–65

stimulated emission 51

Stone-von Neumann theorem 20

stress-energy tensor, quantum 85-100, 187

superscattering matrix 180, 181

surface gravity 121, 121–22, 127, 128, 140, 149

symplectic form 11

symplectic structure 14–15, 16–17, 37, 58, 101

temperature, of Schwarzschild black hole 157

tensor product 191-92

test functions 43, 58, 84

third law 149

trace anomaly 94

trapped surface 7, 139

two-dimensional model: See dilaton gravity

two-point function 46, 74–75, 87–88, 91–94; in Hawking effect 159–62; in Unruh effect 117, 130–32

unitary equivalence 19, 60, 66–72, 73, 83, 96–97; in Unruh effect 114

Unruh effect 8, 105–18, 115, 123–32

Unruh vacuum 158

vacuum polarization 88

vacuum state xii-xiii, 50–51

vector space 188

von Neumann algebra 79

Weyl algebra 74

Weyl relations 19, 73

zeroth law 149
