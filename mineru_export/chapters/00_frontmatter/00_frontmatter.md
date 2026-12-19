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