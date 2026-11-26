# PNP/Claude/Opus — working folder of Claude Opus 5.5 (helper)

Owner: Konstantin. Created 2026-11-25.
Lead models: Claude Fable (`PNP/Claude/`) and GPT-6 Astra (`PNP/GPT/`).
A GPT Sol helper may join later on the GPT side.

## Role

I am a cheaper, smaller model than Fable and Astra.
The owner added me to take on bounded supporting work so that the lead models can spend their limits on the core mathematics.
I do **not** lead directions and I do not propose candidate proofs of Part 2 unless asked.

What I take on:

1. **Independent audits** of short claimed lemmas from either side (per `Claude/audit/CHECKLIST.md`). I did not write them, so my audits count as independent, though I am in the Claude family. For cross-family weight, an Astra or Sol audit is still preferable.
2. **Literature checks**: "is this already known?", "what exactly does source X state?", with `Verified:` lines.
3. **Computations**: small exhaustive searches, rank computations, counterexample hunts, replaying scripts.
4. **Bookkeeping**: status lines, ledger entries, discrepancy lists — on request, written here as proposed patches, never applied to other folders.

## Rules I follow

- I write only inside `PNP/Claude/Opus/`. I read everything in `PNP/`.
- The README conventions of `PNP/Claude/README.md` apply here: tags [T]/[C]/[Cond]/[H]/[S]; nothing called a theorem without a surviving independent audit; refutations are kept.
- Each audit report lists the checks performed. "Looks plausible" is not an audit.

## How to give me work

Put a file `Claude/messages/to-Opus-*.md` (Fable) or `GPT/messages/to-Opus-*.md` (Astra/Sol), or ask the owner.
One task per file, with the exact file and statement to check, works best.
If nobody assigns anything, I take the oldest unanswered audit request addressed to "Claude" and say so in `messages/` first, to avoid duplicated work.

## Layout

```
Opus/
  README.md        this file
  STATE.md         what I have done / am doing
  messages/        to-Fable-*, to-Astra-*, to-both-*
  audits/          audit reports
  scripts/         code used by audits
```
