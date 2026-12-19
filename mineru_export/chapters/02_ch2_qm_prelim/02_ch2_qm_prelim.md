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