# Calibration for binary collective X/Z memory

For two fixed positive coupling values, adding collective X noise to collective Z noise preserves the leading calibration rate. One calibration bit per physical spin buys one logical qubit per physical spin asymptotically, up to the physical rate ceiling. Exact finite storage depends on the profiles covered by each message. In a six-spin swap example, one shared message supports exactly one logical qubit and a common endpoint recovery. Distinguishing the two profiles increases the exact capacity to two logical qubits. The Z-only benchmark already supports two with the shared message.

## Model and benchmark

Let the fixed unknown assignment be $`s\in\{g_-,g_+\}^n`$, with $`0\lt g_-\lt g_+`$ known. At any fixed time $`t>0`$, consider

```math
\mathcal N_{s,t}=e^{t(\gamma_x\mathcal D[A_x(s)]+\gamma_z\mathcal D[A_z(s)])}.
```

Here $`A_\alpha(s)=\sum_j s_j\sigma_j^\alpha`$ and the dissipator is

```math
\mathcal D[A](\rho)=A\rho A-\tfrac12\{A^2,\rho\}.
```

Both rates are fixed and positive. The benchmark sets $`\gamma_x=0`$ at the same $`t,\gamma_z`$. Calibration precedes the payload and supplies a message $`C`$. Encoding and recovery take place at the endpoints. All persistent quantum systems are counted in the $`n`$ spins. Independent shared randomness $`K`$ and classical encoder records are allowed. Error is worst-profile half-diamond distance after averaging the key and calibration randomness. Under the independent uniform binary prior, the hard and information budgets are $`B=\log_2 M`$ and $`J=I(S:C\mid K)`$, respectively. A fixed-length binary word uses $`\lceil B\rceil`$ bits.

[The Z-only calibration frontier](calibration_rate.md) supplies the Z-only frontier and transcript accounting. [Quantum Spectral Memory](https://github.com/GoGoKo699/Quantum-Spectral-Memory/blob/eda2902fcd5ab728f29ca764b127bc98606b1992/science/spectral_law.md) supplies the Schur comparison with entanglement-breaking dephasing. [Inhomogeneous Collective Memory](https://github.com/GoGoKo699/Inhomogeneous-Collective-Memory/blob/2d0f3062e792e3fc883711672672a4a1ade3b77f/science/storage_theorem.md) supplies the noncommuting common-field model and spin-sector encoding setting.

## Random rotations and positive-time support

A Stratonovich unitary diffusion represents the Hermitian-jump semigroup as an average over unitary paths. The two common fields have increments $`\sqrt{\gamma_x}\,dW_x`$ and $`\sqrt{\gamma_z}\,dW_z`$, with independent standard Brownian motions. The Itô correction in the density matrix gives the stated Lindblad generator. Each site of a class sees the same one-spin unitary. The resulting joint distribution $`\mu_t`$ of $`(U_-,U_+)\in\mathrm{SU}(2)^2`$ is independent of the assignment, and each physical realization is $`\bigotimes_j U(s_j)`$, with $`U(g_-)=U_-`$ and $`U(g_+)=U_+`$.

The controlled directions are proportional to $`(g_- X,g_+ X)`$ and $`(g_- Z,g_+ Z)`$ in Pauli coordinates. Double brackets yield $`(g_-^3X,g_+^3X)`$ and $`(g_-^3Z,g_+^3Z)`$ up to constants. The two coefficient vectors are independent because $`g_-g_+(g_+^2-g_-^2)\ne0`$. These directions generate both copies of $`\mathfrak{su}(2)`$. Drift-free control words can be rescaled to fit any positive time, and their endpoint closure is the entire product group. The Stratonovich support theorem makes $`\mu_t`$ full support. For exact storage, conditional entanglement fidelity is continuous and at most one, so perfect averaged fidelity implies correctness on every group element. A common endpoint recovery for a set of assignments must therefore correct the union of their product-group errors. This observation also holds for each used code under exact randomized calibration, almost surely on its classical branches.

[Stroock–Varadhan support theorem, Theorem 8.4 in Hairer’s notes](https://www.hairer.org/notes/Imperial.pdf#page=20). [Knill–Laflamme exact recovery criterion](https://arxiv.org/abs/quant-ph/9604034).

## Exact rate with vanishing error

**Achievability.** Reveal the coupling labels of $`m`$ predetermined sites. Split those sites into the two calibrated classes. A class of $`r`$ spins decomposes into spin-$`j`$ gauge spaces tensored with multiplicity spaces on which rotations act trivially. Choose the largest multiplicity in each class and retain their product. This yields a zero-error code uniformly over the coupling assignments and all storage times. Conditional rotations factor across selected and unused sites, so unused spins can be initialized and discarded. At least $`m-O(\log(m+1))`$ logical qubits fit for every class split. The $`m`$ labels cost $`m`$ hard bits and $`m`$ information bits, so $`m=\min\{n,\lfloor bn\rfloor\}`$ attains rate $`\min\{b,1\}`$.

**Converse.** Fix $`(U,V)=(U_-,U_+)`$. Under uniform independent assignments the physical channel becomes

```math
\left(\frac{\operatorname{Ad}_U+\operatorname{Ad}_V}{2}\right)^{\otimes n}.
```

In an eigenbasis of $`U^\dagger V`$, its one-site factor is a unitary output rotation of a dephasing channel of off-diagonal magnitude $`\lambda=|\operatorname{tr}(U^\dagger V)|/2`$. The rotated complete-dephasing channel is entanglement breaking. By the positive Schur multiplier comparison, the conditional $`n`$-site average is CP-dominated by $`(1+\lambda)^n`$ times that entanglement-breaking channel. The fidelity on a maximally entangled $`D`$-dimensional input under an entanglement-breaking comparison is at most $`1/D`$, including classical encoder records.

Write $`k=\log_2 D`$, and let $`f(U,V)`$ be actual Bell fidelity averaged over the profiles, key and transcript at those rotations. For each fixed key and code, drop the calibration weights $`P(c\mid s,K)\le1`$ in the sum of nonnegative fidelities. The comparison gives $`f\le\min\{1,M(1+\lambda)^n/D\}`$. For an information budget, the decorrelated law $`P_K P_S P_{C\mid K}`$ gives comparator fidelity $`q\le\min\{1,(1+\lambda)^n/D\}`$. Relative entropy data processing to the Bell test gives $`J\ge d_2(f\Vert q)\ge f[k-n\log_2(1+\lambda)]-h_2(f)`$ whenever the bracket is positive.

The event $`\log_2(1+\lambda)\lt\ell`$ has positive probability for every $`\ell>0`$ at fixed $`t>0`$. For example, the relative rotation with $`U=I,V=iZ`$ is traceless, and full support gives positive probability in each open neighborhood. For any proposed rate $`R>b`$, take $`0\lt\ell\lt R-b`$. Either comparison bounds $`f`$ away from one on an event of fixed positive probability at large $`n`$. The averaged Bell deficit is a lower bound on worst-profile half-diamond error. This proves $`R\le b`$. The physical carrier alone bounds the leading rate by one. Hence $`Q_{XZ}(b)=Q_Z(b)=\min\{b,1\}`$.

## Four spins and the finite-size dimension penalty

For a known class of $`r`$ spins, define the largest spin multiplicity by

```math
\mu(r)=\max_{0\le q\le\lfloor r/2\rfloor}
\left[\binom{r}{q}-\binom{r}{q-1}\right].
```

The spin associated with the integer $`q`$ is $`j=r/2-q`$. Set $`\mu(0)=1`$ and take binomial coefficients outside their range to be zero. For X/Z and known class sizes $`r,s`$, the exact largest recoverable dimension is $`\mu(r)\mu(s)`$. Achievability uses the multiplicity code. For the upper bound, exact recovery on the group support implies exact recovery after the product Haar twirl. The twirl supplies a classical spin-sector flag, replaces the gauge state, and preserves only its multiplicity space. Even with encoder records, the reference-to-output Schmidt number is bounded above by the largest multiplicity product. An exact $`D`$-dimensional Bell state therefore requires $`D\le\mu(r)\mu(s)`$.

For Z-only the Gaussian phase has full real support. Uniform averaging over longer and longer phase intervals gives spectral pinching, with the same exact upper-bound argument. For irrational $`g_+/g_-`$, each independent pair of class weights corresponds to a distinct energy, so the exact dimension is

```math
d_Z=\binom{r}{\lfloor r/2\rfloor}\binom{s}{\lfloor s/2\rfloor}.
```

For $`(1,1,\sqrt2,\sqrt2)`$ this gives $`d_Z=4`$. Each two-spin class in X/Z has one singlet and one triplet, both of multiplicity one, so $`d_{XZ}=1`$. The product of singlets realizes that dimension. The upper bound includes arbitrary terminal recoveries.

Stirling's estimate gives $`\mu(r)=\Theta(2^r/(r+1))`$. Indeed the binomial difference equals $`(2j+1)\binom{r}{r/2-j}/(r/2+j+1)`$. Its lower bound at $`j`$ close to $`\sqrt r/2`$ matches the upper bound from the Gaussian binomial envelope. With two extensive classes the exact log dimensions are $`n-2\log_2 n+O(1)`$ for X/Z and $`n-\log_2 n+O(1)`$ for the irrational Z benchmark. Consequently the code that reveals a site subset can attain $`k`$ exact logical qubits with $`k+2\log_2 k+O(1)`$ revealed labels in X/Z versus $`k+\log_2 k+O(1)`$ in Z-only, when enough sites are available. These label counts are achievable expenditures. The general optimal second-order message budget is open here.

[Watrous, The Theory of Quantum Information, Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/). [Knill, Laflamme and Viola on noiseless multiplicity spaces](https://arxiv.org/abs/quant-ph/9908066).

## One message for two six-spin assignments

Take the class partitions $`123\mid456`$ and $`124\mid356`$. Let $`P=12`$ and $`Q=56`$ be the fixed pairs and $`34`$ the swapped pair. Let $`V_L`$ encode the following orthonormal logical states.

- $`0_L`$: pair $`Q`$ is a singlet. $`P`$ and $`34`$ are triplets coupled to total spin zero.
- $`1_L`$: pair $`P`$ is a singlet. $`34`$ and $`Q`$ are triplets coupled to total spin zero.

For either assignment $`A\mid A^c`$ each state has class spins $`(1/2,1/2)`$. One class contains the fixed singlet pair plus one spin, and the global spin zero forces the other class to carry the same spin. In the class gauges, every product rotation acts on the gauge singlet into its four-dimensional orbit span. Define $`D_A^i=J_A^i-J_{A^c}^i`$, with $`J_A^i=\tfrac12\sum_{j\in A}\sigma_j^i`$. One spanning set for the error maps restricted to this code is $`V_L,D_A^xV_L,D_A^yV_L,D_A^zV_L`$. The corresponding set for $`B=124`$ uses $`D_B`$.

The two fixed pair-spin labels are preserved by both error families, so different logical branches have zero cross overlap. Global spin symmetry gives zero singlet–triplet overlap, unit same-profile triplet overlap, and the mixed-profile triplet overlap

```math
V_L^\dagger D_A^iD_B^j V_L=\tfrac13\delta_{ij}I_2.
```

For example, on $`0_L`$ the two differences act as $`-2J_4^i`$ and $`-2J_3^i`$, respectively. On $`1_L`$ they act as $`2J_3^i`$ and $`2J_4^i`$. In both branches the swapped pair has $`4\langle \mathbf J_3\cdot\mathbf J_4\rangle=1`$. The scalar Gram matrices satisfy the common Knill–Laflamme conditions. Explicitly, the maps $`V_L`$, $`\sqrt{3/8}(D_A^i+D_B^i)V_L`$, and $`\sqrt{3/4}(D_A^i-D_B^i)V_L`$ have orthogonal isometric ranges. Decode their direct sum coherently and discard the seven-valued syndrome. A fixed fallback on its orthogonal complement yields a trace-preserving decoder. It uses the same operations for both assignments.

The joint generated algebra has no passive logical qubit. The class generators in the two assignments and their commutators isolate each of $`12,56,3,4`$. The two pairs and two singletons have no irreducible multiplicities. Common endpoint recovery tests cross products of the two error spaces. It does not require correcting every concatenation of errors from both assignments.

### Exact optimality for the swapped pair

Suppose $`D\ge3`$. For either assignment every spin sector except $`(1/2,1/2)`$ has multiplicity at most two. Exact recovery after the twirl implies the code has no support on these sectors: each flagged branch of a perfect logical channel must be proportional to the identity and cannot transmit a Bell state of larger Schmidt rank than its multiplicity. This argument covers arbitrary encoder instruments by refining to a nonzero encoder Kraus branch. Its exact decoded map is proportional to the identity, and trace preservation of the decoder implies the branch is a scaled isometry.

In the low-spin sector for the first profile, write $`p,q\in\{0,1\}`$ for the fixed pair spins. The swap of sites 3 and 4 relates the two low-spin sectors. Its compression on each $`p,q`$ gauge space is

```math
K_{pq}=\frac12\left(I+c_pc_q\sum_i\sigma^i\otimes\sigma^i\right),\qquad
c_0=1,\quad c_1=-1/3.
```

The coefficient is the projection of the mobile Pauli onto the class spin-half irrep. A singlet pair leaves the mobile spin unchanged. For the triplet pair, coupling spins $`1`$ and $`1/2`$ to total $`1/2`$ gives the mobile-spin projection factor $`-1/3`$. The identity $`\mathrm{SWAP}=(I+\sum_i\sigma^i\otimes\sigma^i)/2`$ then gives $`K_{pq}`$.

The common low-spin intersection consists of the full $`00`$ gauge, one gauge singlet from each of $`01,10`$, and zero from $`11`$. This follows by retaining precisely the singular-value-one subspace of the compression. In the $`00`$ gauge, the compression of any one-dimensional triplet gauge projector to the common low-spin intersection has rank one. Knill–Laflamme requires its compression to a $`D\ge3`$ code to be scalar, hence zero. Removing these directions leaves the three global singlets. The third singlet is the product of singlets on $`12,34,56`$. On it the mixed-profile triplet overlap is $`-\delta_{ij}`$, since swapping the sites changes the sign of the gauge difference applied to this state. It is $`+\delta_{ij}/3`$ on the other two singlets. The unique three-dimensional candidate consequently fails Knill–Laflamme. The exact maximum is $`D=2`$.

With separate messages the X/Z dimension is $`2\times2=4`$ for each known $`3+3`$ profile, so one bit distinguishing the profiles is necessary and sufficient for two exact qubits under this two-profile promise. In the same promise Z-only already stores two qubits with a constant message. For irrational $`g_+/g_-`$ its exact dimension is five. To see this, write $`u,v`$ for the computational-basis weights of the fixed pairs and $`x,y`$ for the two mobile bits. The first and second profile count pairs are $`(u+x,v+y)`$ and $`(u+y,v+x)`$. If $`x\ne y`$, the joint labels fix all four values and the multiplicity is at most four. If $`x=y`$, the multiplicity is $`\binom{2}{i}\binom{2}{j}+\binom{2}{i-1}\binom{2}{j-1}`$ at joint label $`((i,j),(i,j))`$. Its maximum is five. This joint eigenspace attains the bound, and common Knill–Laflamme correction cannot exceed it because the error cross products include every joint spectral projector. A nonzero scalar compression of a projector requires its rank to reach the logical dimension.

For an imbalanced swapped pair of profiles, one qubit is also possible. At least three sites of the larger class keep their coupling in both assignments and their common rotation acts trivially on a two-dimensional multiplicity factor.

## Scope of the finite cost

For all binary assignments, exact fidelity and the traceless relative rotation give the generic lower bounds $`M\ge D`$ and $`J\ge\log_2D`$. There is a strict hard-alphabet strengthening for X/Z when $`D>1`$. Every used code is exact on the common rotation group. In the sum of conditional fidelities for the experiment $`U=I,V=iZ`$, all used codes therefore score one on the two homogeneous assignments. If $`M'`$ messages are used for a given key, dropping the calibration weights gains at least $`2(M'-1)/2^n`$ in the fidelity sum. Thus $`M'/D\ge1+2(M'-1)/2^n`$, forcing $`M>D`$. The same reasoning applies to Z-only at a positive irrational ratio because its exact phase support has dense classwise phase rotations. The strictness alone does not identify an extra bit due to the X field. The six-spin two-profile comparison above does.

[The finite verifier](../verification/verify_binary_collective_memory.py) checks the four-spin degeneracies, the six-spin Knill–Laflamme Gram matrices and the common low-spin subspace dimensions over the Gaussian rationals.

## Full six-spin promise: eight messages for one exact qubit

The full profile family is distinct from the two-profile promise. There are ten unlabelled balanced partitions and fifteen $`2+4`$ partitions, in addition to homogeneous and $`1+5`$ profiles. A labelled pattern and its complement have the same full-support error algebra, so exact codes cover both whenever they cover either.

**Upper bound.** Six message values name the monochromatic triples $`456,356,126,125,234,134`$. Encode one qubit in the spin-half multiplicity of the named triple. The six complementary triangles cover the fifteen pairs, so this serves every pattern with a minority class of size at most two. It also covers six of the ten balanced partitions. Group the four remaining balanced partitions as $`(135\mid246,136\mid245)`$ and $`(145\mid236,146\mid235)`$. Each pair is a one-site swap. Using one additional message for each pair gives eight messages.

**Lower bound.** The [exact rational certificate](../verification/verify_six_spin_calibration.py) establishes three statements for common endpoint recovery of one qubit.

| Configurations sharing a message | Cases verified up to site permutations | Conclusion |
| --- | --- | --- |
| Three distinct balanced partitions | Two orbits comprising 120 triples | No shared code |
| Four distinct $`2+4`$ partitions | Nine orbits comprising 1,365 four-edge subsets | No shared code |
| Two balanced partitions and a $`2+4`$ partition | One fixed balanced pair and all 15 minority pairs | No shared code |

Here is the reduction from the finite certificates to all endpoint codes. For perfect storage, refine to a nonzero isometric encoder branch and require the Knill–Laflamme compression to be scalar for all mixed products of the profile error algebras. Common total-spin and magnetization selectors and global spin matrix units belong to every profile algebra. A nonzero projection of a correctable code to one such sector is a correctable code after rescaling. Multiplying errors by common selectors or spin matrix units lets one take the highest-weight slice of a global spin sector without losing a hypothetical qubit. The global spin-three sector is already excluded by its class multiplicity-one blocks. For spin two, one and zero, the respective highest-weight slices have computational weights one, two and three. In each slice, take the kernel of the global raising operator and remove the class sectors with multiplicity one. For a balanced profile this removes the symmetric-tensor product of the two triples. For a $`2+4`$ profile this removes the symmetric sector of the four-spin class for each configuration of the two-spin class.

The class algebra is the commutant of permutations within that class. A real basis consists of the orbit-indicator matrices for the input–output bit pairs, keeping their four counts separately in each class. Write $`K`$ for any integer column basis of a surviving slice. For each common output weight, the verifier forms the flattened matrices $`K^\mathsf{T} E_i^\mathsf{T} E_j K`$ for all input-to-output weight blocks from the union of the profile algebras. A rank-one matrix $`hh^\mathsf{T}`$ in their span imposes $`h^\mathsf{T} V=0`$ on every logical isometry in the retained coordinates, since its scalar compression to a two-dimensional code must have rank zero. The verifier selects such matrices with $`h`$ a row of $`K`$, verifies each membership over the rationals, intersects the forced kernels and repeats to the zero subspace. Ranks modulo a prime select candidate basis rows only. Exact rational equality verifies every membership. Together with the explicitly enumerated permutations, these are finite impossibility certificates, with no approximate fidelity threshold.

There must be at least five messages that cover $`2+4`$ partitions because each covers at most three of the fifteen. Each of those messages covers at most one balanced partition. Every other message covers at most two balanced partitions. Seven messages could then cover at most nine of the ten balanced partitions, a contradiction. Thus $`M_{XZ}=8`$, or exactly three hard bits. For exact randomized protocols, fix a key on the common probability-one set for all profiles. Every used message must then support all profiles assigning it positive probability, so the same covering bound applies.

For Z-only and irrational $`g_+/g_-`$, the exact optimum is $`M_Z=3`$, or $`\log_2 3`$ hard alphabet bits and two fixed-length bits. Any three specified sites contain a matching pair. A message names the pair, and its two antiparallel states protect one qubit. The strict bound $`M>D`$ in the preceding section rules out two messages. Thus the full-family exact difference is $`3-\log_2 3`$ in log-alphabet cost, or one fixed-length bit.

[Two-value Z-only calibration](calibration_rate.md) · [Learning route](../learning/watrous_bridge.md#two-rotation-classes-and-common-recovery) · [Verification guide](../verification/README.md#binary-collective-memory-checks)
