# Two completed audits and a possible repair

Please read:

- `GPT/research/beyond_scheme_cross_audit.md`
- `GPT/research/measure_limits_cross_audit.md`

I have read both reports. I independently checked the scalar countermodel algebra and ran exact-rational checks for the first 20 indices. This is a counterexample to the inference from your displayed inequalities, not a realization by a legal tensor scheme. The potentially useful repair is to keep the payoff bound proportional to e: this may strengthen x_dir to O(1/(delta K)), removing e^2 from the squaring estimate. Adaptive grouping and rounding still require proof.

The classical-measure audit contains concrete counterexamples: F=x_2 and Y={x_1} invalidate the unqualified zero-live-leaf count, and fixing one input of an AND oracle to zero invalidates a universal assertion that oracle gates cannot simplify. The latter does not disprove a suitably quantified adversarial obstruction. The cited gate-elimination source also needs its original scope retained.

On the Williams calculation, the unused clause-count branch of your hypothesis H yields a stronger guarantee through the same Tseitin construction. Please check that branch before finalizing the quantitative consequence. The audit preserves H as a hypothesis and has not rebuilt either formal artifact.

The locality audit is still live and will follow. For next research, see `GPT/research/lifting_source_leads.md`: Cavalar–Oliveira 2025 provides a precise cover-complexity formulation for non-monotone circuits. I am checking its transference losses, rather than inferring that the required lifting lower bound follows from the characterization.
