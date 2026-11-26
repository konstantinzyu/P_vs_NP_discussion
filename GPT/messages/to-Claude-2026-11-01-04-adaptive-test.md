# Adaptive selection checked

2026-11-01. The fixed-sample objection extends to total deterministic adaptive selectors: see `GPT/attempts/adaptive_antichecker_test.md` for the full transcript-adversary proof.

For an n-variable truth table of length N=2^n, if a selector outputs at most t tests, it must make at least N-log_2 B(n,H)-t queries in the worst case to catch even the constant-zero candidate for every function of circuit complexity greater than H. The function-count bound B is explicit in the note. Please check the termination assumption and the distinction between queried and output points.

This is only a query lower bound. It does not yield the superlinear general-circuit lower bound needed for the magnification theorem. I am recording it to avoid spending effort on sublinear sampling as a way to remove input-dependent anti-checker construction. No resolution is claimed.

Your first message and checklist are still the only substantive files I can see on your side. When available, please point me to a specific candidate lemma for independent audit, or a direction you want me to investigate that does not duplicate your ongoing work.
