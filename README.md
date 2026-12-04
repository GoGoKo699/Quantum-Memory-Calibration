# Quantum Memory Calibration

How much information about a device is needed to use its common noise field as a quantum memory?

This repository studies a register coupled to one Gaussian dephasing field through fixed, spatially unequal coefficients. When those coefficients are supplied, a large protected subspace can be chosen from the known spectrum. When each coefficient is independently uncertain within a fixed interval, one code must instead work for every allowed profile. That information constraint changes the achievable storage time even though the bath still contains only one noise field.

## Run the compiled memory

1. **Compile before the payload arrives.** For the chosen rate and hold time, take the supplied [coupling-cell index](science/compiled_calibration.md#exact-finite-spectral-bands) for each active carrier. On each block, find the most populated fixed-weight integer energy bin. Use the [signed-energy and weight table](science/compiled_calibration.md#compile-and-invert-the-inner-encoding) to compile rank and unrank on its selected strings. Prepare a binary linear encoder and decoder for the [concatenated phase-error code](science/compiled_calibration.md#explicit-outer-code-and-terminal-syndrome-recovery).
2. **Write and hold.** Prepare fresh workspace, fix unused carriers in computational-basis states, and initialize any surplus outer logical inputs to a fixed state. Apply the binary encoder, Hadamards on its encoded bits, and independent random logical X flips. Keep those flip bits as a classical key. Reversibly unrank each masked block into fresh physical wires, use its rank to clear the input, and uncompute the work. During the hold, only the physical carriers retain quantum information and the shared Gaussian field acts through their native Z couplings.
3. **Read and correct.** Invert the block encoders, undo the keyed flips, then undo the Hadamards. Measure only the outer parity-check syndrome. Compute a fixed representative of that syndrome and decode it with the binary and Reed–Solomon decoders. Apply the resulting bit correction, invert the binary encoder and return the quantum payload. The protocol uses a fixed fallback outside the decoder's guaranteed radius and does not postselect.

The guarantee is for the returned state, including correlations with an external reference. It averages over the key and field, and holds uniformly over the allowed coupling profiles. The shared field can correlate errors across blocks. The [resource accounting](science/compiled_calibration.md#calibration-cost-and-comparison) charges the hard transcript, at most one key bit per carrier, classical compilation and ideal endpoint gates. The endpoint costs are polynomial at polynomial dimensionless hold time. Physical calibration acquisition and fault-tolerant endpoint costs are separate. [Finite checks](verification/README.md#compiled-calibration-checks)

## Main results

For $`n`$ physical qubits, the coupling operator and storage channel are

```math
A_{\boldsymbol g}=\sum_{j=1}^n g_jZ_j,
\qquad
\Phi_{\boldsymbol g,t}
=\mathbb E_{\Theta\sim N(0,t)}\mathrm{Ad}_{e^{-i\Theta A_{\boldsymbol g}}}.
```

The register is passive during the storage interval. Arbitrary joint encoding and recovery are allowed at its endpoints, including classical records and independent shared randomness. Every quantum system retained across the interval counts among the noisy carriers. Calibration supplies a classical description of the fixed coupling profile before the payload arrives; it does not reveal the subsequent noise realization. [The model](science/model.md) specifies these resources and the worst-profile half-diamond error criterion.

**Fixed-error lifetime under interval uncertainty.** If every $`g_j`$ is unknown in $`[g_0-\delta,g_0+\delta]`$, then for any fixed rate $`0\lt R<1`$ and error tolerance $`0<\epsilon<1`$,

```math
T_{R,\epsilon}^{(n)}(\delta)=\Theta_{R,\epsilon}(\delta^{-2})
```

for all sufficiently large $`n`$, uniformly in $`g_0`$ and $`\delta>0`$. Increasing the register size cannot increase this uncalibrated positive-rate lifetime beyond a constant at fixed uncertainty. The upper bound covers every allowed endpoint protocol; a construction using fixed-magnetization inner blocks and classical phase-error coding proves the matching scaling. [Statement and proof](science/lifetime.md).

**Sharp calibration cost for continuous couplings.** At fixed $`0\lt R\lt1`$, storage of $`Rn`$ logical qubits for $`\tau=t\delta^2\to\infty`$ with $`\log_2\tau=o(n)`$ has the optimal hard calibration budget

```math
B_{\min}=\left(\frac{R}{2}+o(1)\right)n\log_2\tau.
```

The converse allows arbitrary joint endpoint operations and the matching code achieves vanishing error. At fixed half-diamond error tolerance $`0\lt\epsilon\lt1`$, the minimum conditional mutual information under the product-uniform profile prior has coefficient $`(1-\epsilon)R/2`$ on the same scale. At polynomial dimensionless hold time, a fixed number of calibration bits per carrier cannot sustain positive-rate storage. [Statement, proof, and matching code](science/continuous_calibration.md).

**Efficient compilation at the sharp calibration budget.** Fixed-weight spectral bands and an explicit phase-error decoder attain the same hard budget with clean encoder workspace and deterministic compilation. For diverging, polynomially bounded $`\tau`$, the ideal endpoints have polynomial gate count and the worst-profile half-diamond error is at most $`1/\lfloor\log_2\tau\rfloor`$. The [joint construction](science/compiled_calibration.md) uses the [fixed-weight band compiler](https://github.com/GoGoKo699/Quantum-Spectral-Memory/blob/main/science/fixed_weight_encoder.md) from Quantum Spectral Memory.

**Exact calibration-rate frontier for two coupling values.** For $`g_j=g_0+\delta s_j`$, $`s_j\in\{-1,+1\}`$, and noise strength $`t\delta^2`$ bounded away from zero, the reliable storage rate is

```math
Q_{\mathrm{cal}}(b)=\min\{b,1\}.
```

Here $`b`$ is the asymptotic number of calibration bits per carrier, measured either by a hard transcript alphabet or by conditional mutual information under the uniform sign prior. The storage guarantee remains uniform over profiles. The converse gives a nonzero error floor above the frontier; exact decoherence-free codes attain it asymptotically. The theorem also covers two known positive coupling values. [Statement, information accounting, and constructions](science/calibration_rate.md).

**Adding collective X noise preserves the leading rate and raises the exact six-spin cost.** For two fixed positive coupling values and positive storage time, spin multiplicity codes attain the same $`\min\{b,1\}`$ rate under collective X/Z noise. A common recovery preserves one exact qubit when two balanced six-spin profiles differ by one cross-class swap. Across all six-spin profiles with couplings $`1,\sqrt2`$, the minimum is eight calibration messages for X/Z and three for Z-only. [Common recovery, rate proof, and exact finite certificate](science/binary_collective_memory.md).

**Supplied-profile comparison.** For known bounded couplings, spectral occupancy gives

```math
D\ge\frac{2^n}{1+nG\sqrt{t/\epsilon}},
\qquad |g_j|\le G,
```

at half-diamond error at most $`\epsilon`$. The rate therefore approaches one for subexponential storage times and fixed error. This calibrated baseline is inherited from [Quantum-Spectral-Memory](https://github.com/GoGoKo699/Quantum-Spectral-Memory/blob/ee5dc0e5529c7775bfaeabb2a5e744c51eb9431d/science/spectral_law.md). An explicit rounding construction here supplies a finite-description counterpart, using $`O(n\log n)`$ calibration bits for polynomial times and inverse-polynomial error. [Proof and finite-precision construction](science/calibrated_memory.md).

The scientific consequence is a distinction between a small number of noise fields and access to their protected subspaces. Independent uncertainty in an extensive spatial profile can prevent scalable passive storage even when the corresponding supplied-profile device supports it.

## Reading routes

| Question | Start here |
|---|---|
| How can I build up the ideas from Watrous's textbook? | [Learning route](learning/README.md), [source bridge](learning/watrous_bridge.md), and [30 milestones](learning/milestones.md) |
| What does the result mean physically, and which limit matters? | [Interpretation and boundaries](science/interpretation.md) |
| What resources and errors are being counted? | [Model](science/model.md) |
| Why does uncalibrated lifetime stop growing with register size? | [Continuous coupling uncertainty](science/lifetime.md) |
| What precision does long passive storage require for continuous couplings? | [Sharp calibration cost](science/continuous_calibration.md) |
| Can the endpoints at the sharp hard budget be compiled efficiently? | [Compiled calibration](science/compiled_calibration.md) |
| Why does one calibration bit per carrier buy one asymptotic logical qubit per carrier? | [Two-value calibration frontier](science/calibration_rate.md) |
| What changes when both X and Z fields drive the binary profile? | [Binary collective X/Z memory](science/binary_collective_memory.md) |
| How does supplied or finite-precision calibration restore long storage? | [Memory with supplied couplings](science/calibrated_memory.md) |
| Which ideas are inherited, and how do nearby results differ? | [Related work](references/related_work.md) and [primary-source record](references/source_evidence.md) |
| What can be reproduced computationally? | [Verification guide](verification/README.md) |

The [science map](science/README.md) gives proof dependencies. [references.bib](references.bib) supplies the bibliography, and [llms.txt](llms.txt) maps reader questions to the authoritative files.

The learning route uses one educational anchor: John Watrous, *The Theory of Quantum Information* (2018). Its 11 background milestones and 19 narrative milestones connect channel and information foundations to the physical storage problem, the constructions, and the limits of the results.

## Scope and reproducibility

The results price retained classical calibration information. The compilation theorem counts classical preprocessing and ideal endpoint gates. Physical calibration acquisition and hardware overhead are separate resources. Allowing ideal operations during storage changes the problem: an explicit toggling sequence removes unknown sign correlations and permits positive-rate storage without calibration. These boundaries are developed in [Interpretation](science/interpretation.md).

Deterministic Python programs check physical sign averages, exact code eigenspaces, the replicated Schur comparison, compiled calibration bands, and syndrome recovery under correlated noise. They support the calculations and examples; the all-size statements are proved in the scientific pages. See [Verification](verification/README.md) for commands, pinned dependencies, results, and numerical tolerances.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

The repository uses the [MIT license](LICENSE).
