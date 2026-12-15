# Gates: <document name>

OWNS: <document directory>/**

Scope: <one sentence: the document, its reader, and what it must let them do>

- [ ] G1: the PDF builds with no errors, overfull boxes or undefined references
  CHECK: python3 <skill-dir>/scripts/check_document.py . build
  EXPECT: PASS-build
  EVIDENCE: pending

- [ ] G2: every citation has an entry and every entry is cited
  CHECK: python3 <skill-dir>/scripts/check_document.py . cites
  EXPECT: PASS-cites
  EVIDENCE: pending

- [ ] G3: every figure file exists and every figure is referenced in the text
  CHECK: python3 <skill-dir>/scripts/check_document.py . figures
  EXPECT: PASS-figures
  EVIDENCE: pending

- [ ] G4: no banned or performative wording in the rendered text
  CHECK: python3 <skill-dir>/scripts/check_document.py . language
  EXPECT: PASS-language
  EVIDENCE: pending

- [ ] G5: every required derivation is present
  CHECK: python3 <skill-dir>/scripts/check_document.py . derivations
  EXPECT: PASS-derivations
  EVIDENCE: pending

- [ ] G6: every quoted number matches its result file
  CHECK: python3 <skill-dir>/scripts/check_document.py . numbers
  EXPECT: PASS-numbers
  EVIDENCE: pending

- [ ] G7: novelty is stated no stronger than the full reads support (known / not found / ours, unread sources named)
  EVIDENCE: pending

- [ ] G8: the document reads as one argument; papers support steps rather than being listed
  EVIDENCE: pending

- [ ] G9: layout reviewed on the contact sheet (no stub page, orphan line, covered legend, unreadable figure)
  EVIDENCE: pending
