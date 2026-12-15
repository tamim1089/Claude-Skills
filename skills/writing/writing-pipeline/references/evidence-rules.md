# Evidence rules

## Status of every load-bearing claim

| Status | Meaning | Can go in the text as fact? |
|---|---|---|
| measured | You ran or counted it; method and environment recorded | Yes, with how it was measured |
| inspected | You read the relevant primary passage (locator recorded) | Yes, with a citation and locator |
| derived | Proved or calculated in the text | Yes; the derivation is in the text or appendix |
| known | Recalled from memory of the literature | **No.** Check it first |
| lead | Not confirmed to exist as stated | **No** |
| hypothesis | The project's own conjecture | Only marked as a hypothesis |

## Numbers

- Every number has a unit and a status (measured, modelled, simulated, or from a source) attached to it.
- Keep operation counts separate from wall-clock time. Give repetitions, spread and the machine.
- A small sample is exploratory. Don't turn it into a general claim.

## Security cases (CVEs)

- Check the advisory, the patch commit and the affected versions before writing, and record the link and the date checked in the project's CVE log.
- A historical reproduction, a minimal teaching model and an experiment on a current system are three different kinds of evidence. Label which one you have.
- Labs run only in VMs, only against patched issues or authorised targets.

## Formal claims

- Mark each one: definition, established result (with its assumptions), derivation in the text, or hypothesis.
- A bounded model check is reported as bounded.
- A "PROVEN" label needs a written proof that someone else has checked.

## People and sources

- Never invent the author's experiences, memories or opinions.
- Never put a quote, date or claim in a real person's mouth without checking it.
- A link is not permission to reuse a figure or a long quotation.
- A model summary is not evidence that a paper says something. Open the paper.

## Honesty in reports

- Say what was verified and how, and what wasn't.
- Never write "verified", "tested" or "done" for a check that wasn't run.
- A manual self-check is labelled as one; it doesn't count as a test.
