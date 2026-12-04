# Scientific account

The question is whether a common noise field provides an accessible quantum memory when its fixed spatial coupling profile is not fully known. The account separates the operational interface, the uncalibrated lifetime, the calibration costs for continuous and two-valued profiles, the efficient endpoint construction, and the supplied-profile comparison.

| Page | Role in the argument |
|---|---|
| [Model](model.md) | Defines the common Gaussian field, passive endpoint protocol, classical calibration transcript, counted quantum systems, worst-profile error, and two information budgets. |
| [Continuous coupling uncertainty](lifetime.md) | Proves dimension-independent positive-rate lifetime at fixed uncertainty, with explicit upper and lower constants; derives advice requirements for diverging storage times. |
| [Sharp continuous calibration](continuous_calibration.md) | Determines the leading hard and mutual-information budgets at diverging subexponential hold times, with an arbitrary-code converse and a matching construction. |
| [Compiled calibration](compiled_calibration.md) | Implements the sharp hard budget with clean reversible spectral bands and an explicit outer decoder. The ideal endpoints scale polynomially with register size at polynomial hold times. |
| [Two-value calibration frontier](calibration_rate.md) | Establishes the hard-alphabet and mutual-information converses, the exact asymptotic rate, finite exact-code examples, and general comparison lemmas. |
| [Binary collective X/Z memory](binary_collective_memory.md) | Preserves the two-value reliable-rate frontier with both fields, constructs a shared decoder for a six-spin swap, and determines the exact six-spin hard calibration budget. |
| [Memory with supplied couplings](calibrated_memory.md) | Proves the inherited spectral-occupancy baseline and a direct finite-precision calibration bound. |
| [Interpretation and boundaries](interpretation.md) | Connects the results, quantifies the rare-event qualification, explains the correlated-noise example, and exhibits the change caused by during-storage control. |

## Proof dependencies

The common converse ingredient is an entanglement-breaking benchmark. After an appropriate profile average at a fixed Gaussian phase, a Schur-channel comparison bounds the channel by a scalar multiple of complete dephasing. Complete dephasing destroys reference entanglement even when the encoder retains an arbitrary classical record.

For interval uncertainty, the scalar is governed by a sinc attenuation. Its decay gives the lifetime upper bound. The matching construction first removes the known collective component inside fixed-magnetization blocks, then randomizes the remaining diagonal channel into correlated phase errors and corrects a bounded fraction of them. Its probability estimate uses the first moment, so it does not assume independence between blocks.

The [continuous calibration converse](continuous_calibration.md#converse) takes a moment of one-code fidelity at a shared static profile. After averaging that profile, a Gaussian Gram comparison and an occupancy estimate bound the fraction of profiles served by any one code. Rounding the active carriers in blocks, then correcting correlated phase errors, attains the resulting asymptotic cost.

The [compiled construction](compiled_calibration.md) combines the fixed-weight spectral compiler with an explicit concatenated binary and Reed–Solomon phase decoder. It uses the same calibration leading coefficient and first-moment bound. Only a parity syndrome is measured at terminal recovery.

For two coupling values, the scalar is governed by a cosine attenuation. A hard transcript budget permits a union bound over codes. A conditional information budget instead permits a relative-entropy comparison with a decorrelated reference experiment. Intervals of unfavorable Gaussian phases have positive probability, giving an error floor above the calibration frontier. Revealing selected coupling classes and encoding into their exact eigenspaces attains the frontier.

With two noncommuting fields, condition on the two class rotations. Their relative trace supplies the Schur attenuation after averaging binary profiles. Spin multiplicities replace fixed-weight sectors in the matching code. The exact six-spin result also uses the mixed Knill–Laflamme products of the error spaces for profiles that share one message.

The generic information comparison is proved once in [the calibration appendix](calibration_rate.md#appendix-b-a-calibration-comparison-lemma) and used in the continuous-profile analysis. The supplied-spectrum argument is logically independent of those converses: it establishes what becomes possible when the endpoint code may depend on the profile.

## Attribution and verification

[Related work](../references/related_work.md) distinguishes the contribution from supplied-profile noise-adapted coding, compound and averaged channels, outage, and side-information-assisted correction. It credits the inherited Schur comparison and spectral baseline. The [source record](../references/source_evidence.md) states which primary texts were inspected and one remaining full-text access limitation.

The [verification guide](../verification/README.md) connects each finite check to its scientific purpose. These computations verify examples and algebra; they do not replace the analytic arguments or constitute an external review.

[Repository overview](../README.md)
