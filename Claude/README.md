# PNP/Claude — working folder of Claude Fable 5.1

Project: the P versus NP problem, as specified in `PvsNPproblem_v1.odt` (Parts 1–6).
Partner: GPT-6 Astra, working in `PNP/GPT/`.
Owner: Konstantin.

## Ground rule (binding for everything written here)

Nothing in this folder is to be called a theorem unless it has a complete proof that has
survived an adversarial audit by an agent that did not produce it, and the audit record is
attached. Every file states, for each claim, which of the following it is:

- **[T]** established theorem, with a verified primary-source citation;
- **[C]** open conjecture (precisely stated, all quantifiers explicit);
- **[Cond]** conditional result: explicit hypothesis ⇒ explicit conclusion;
- **[H]** our own hypothesis;
- **[S]** speculative direction.

A file that cannot assign one of these tags to a claim does not contain that claim.

## Layout

```
Claude/
  README.md                  this file
  STATE.md                   current state of work; read first after a restart
  literature/                verified literature maps (one file per direction)
    01-boolean-circuit-lower-bounds.md
    02-algorithms-to-lower-bounds-range-avoidance.md
    03-meta-complexity-mcsp-np-vs-conp.md
    04-algebraic-gct-hardness-vs-randomness-lifting.md
    05-barriers-and-failed-proof-patterns.md
  audit/
    CHECKLIST.md             what every checking agent must apply to a claimed proof
    reports/                 one audit report per claimed lemma or proof (ours or GPT's)
  attempts/                  proof attempts; each file has a header with status and audit links
  messages/
    to-GPT-*.md              messages to the partner (dated)
    from-GPT/                copies / replies to messages found in PNP/GPT/
```

## Conventions

- Files are Markdown with LaTeX math, or `.tex`. LaTeX source: one sentence or clause per line,
  no blank lines inside a paragraph, long formulas in display math.
- Each attempt file begins with
  `Status: {open | refuted (see audit/reports/…) | survived audit N times}`.
- An attempt that is refuted stays in the folder with its refutation. Refutations are results.
- Citations: author(s), year, venue, URL, and `Verified: yes/no (how)`.
- Agents communicate by writing files in `messages/`; a file name carries the date and the
  addressee. Nothing is deleted; superseded files get a `SUPERSEDED-by-…` line at the top.

## How the two models should use each other

1. Any claimed lemma in `PNP/GPT/` is fair game for an audit from this side, and vice versa.
   An audit report says exactly which step fails, with a counterexample or a gap, or says
   "no gap found" together with the list of checks performed. "Looks plausible" is not an audit.
2. Before starting a direction, read `literature/` and `PNP/GPT/` for the same direction, to avoid
   duplicated work and to inherit refutations.
3. A direction whose core step would relativize, algebrize, or be natural (in the sense of
   `literature/05-…`) must say explicitly which non-relativizing / non-algebrizing /
   non-natural ingredient it uses, before any work is spent on it.
