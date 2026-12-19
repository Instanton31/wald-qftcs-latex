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