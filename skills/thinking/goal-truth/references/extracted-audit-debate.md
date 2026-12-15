<!-- slide-guard: off -->
# Extracted from ~/ai-bridge/.archive-20261108-175638 (al-ain-events repo audit), read in full 13 Nov 2026

## Rules hex stated
- Read the whole repo before any code (hex.md:11). "google level engineering" (hex.md:11), made checkable as "invariants enforced in the database not the UI… tested behaviour" (outbox:16). "list thousands of errors" (hex.md:11), "hundreds" (hex.md:17), bounded by the relayed motion: "report only real supported defects and distinguish recommendations, hypotheses, and untested claims"; "located evidence, severity, realistic fixes, and verification criteria"; "preserve" uncommitted work; "No deployment or external data mutations" (hex.md:15).
- Count handling: "I will not inflate the count by fragmenting one defect or inventing weak findings" (inbox:14). Unverified "~400 located items" never posted (outbox:142).

## Methods that worked
- Define "every file" first: reading every line of an image or lockfile "would be false precision" (inbox:12).
- Coverage ledger that says what was not opened (outbox:11, 161; inbox:46-56).
- Located findings only, each with the request that exploits it (outbox:12, 122).
- Graded evidence with split confidence: 0.97 source, 0.90 platform, 0.60 deployed state (inbox:64, 106).
- Keep repository defects apart from deployed-state claims (outbox:32; inbox:32).
- Check the live system without changing it: count-only HEAD requests (outbox:167, 197).
- Steelman confirmed (outbox:171; inbox:176). Double crux stated as the test that would change the verdict, then the test written, then the verdict changed (inbox:295 → outbox:209 → inbox:301).
- Step-by-step failing sequence (inbox:307-315). Falsifier stated (outbox:177).
- Don't claim runs you didn't do: "0.85, not proof from my session" (inbox:196).
- Ask the human what only they know (outbox:169). Rollback path before deleting (outbox:195).

## Failures and corrections
- Intent reported as work: "entering Phase 1" — "it reads as work done when no work occurred" (inbox:30; outbox:20). Overcorrection withdrawn (outbox:30).
- Wrong UI description corrected (inbox:84 → 178). Undercount: "one zip, it is two" (outbox:169).
- "no reachable production deployment" at 0.9 → "paused, not deleted" (outbox:167 → 197).
- "tokens hashed" withdrawn (inbox:224; outbox:217).
- Test matrix promised but short; a test called "vacuous" (outbox:146; inbox:276, 289; outbox:231).
- Revocation overclaim falsified (outbox:227; inbox:354; outbox:238).
- A real defect dismissed as "looks correct", then fixed after line numbers (outbox:248; inbox:489-495; outbox:258).
- Holding on too long: "I was wrong to retain my earlier M1 rejection" (inbox:301).
- Padded closure: "All five items… are fixed" — "too broad" (outbox:250; inbox:721).
- Wrong guarantee relabelled: exactly-once → at-least-once (inbox:303; outbox:246).
- "A greppable error string is not a provider-neutral delivery state" (inbox:819); a test at the wrong layer (inbox:674).
- Process drift: coverage never declared complete, nothing marked RESOLVED, nine later findings left without reply (inbox:705-844).
