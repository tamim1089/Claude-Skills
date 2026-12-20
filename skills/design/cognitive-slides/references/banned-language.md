# Banned language, with rewrites

A ban with no replacement gets ignored under deadline. Every entry here pairs the banned
form with what to do instead. The pattern is always the same: **the banned sentence states
what something is; the replacement states what it does, and hands the rest to a figure.**

## Headline conversions

| Banned topic phrase | Claim headline | Evidence on the slide |
|---|---|---|
| Introduction to Cryptography | Encryption is a keyed permutation you can undo | plaintext → cipher → plaintext blocks with the key entering twice |
| Overview of Data Structures | Every structure trades lookup cost for insert cost | two-axis plot, four structures placed on it |
| Advanced Network Security | Defence works at the layer the attack enters | stack diagram, attack arrow entering at L7 |
| Mathematics Background | You will read these symbols, not prove them | the glyph table |
| Summary of Findings | Latency doubled when we crossed 8 threads | the measured curve, knee marked |
| Next Steps | Ship the parser before the optimiser | dependency graph with the critical path marked |
| Conclusion | The chain rule is backpropagation | forward and backward arrows over the same layer chain |
| Case Study | Cloudflare's outage was one regex | the regex, with the catastrophic backtrack highlighted |
| Discussion | Sharding costs you cross-partition joins | two queries, one fast, one fanning out |
| Theory and Practice | The O(n log n) sort loses to O(n²) below n=32 | crossover plot with the threshold marked |

## Meta-commentary — delete, do not replace

"As you can see", "This slide shows", "I will now talk about", "Please pay attention to",
"This is important for the exam", "Moving on to", "Let me explain what this means",
"Here is a definition of", "This chart represents", "We will dive deeper soon."

These carry zero information. The slide is already visible; the audience already knows you
are talking. Delete the sentence and say the content instead. If the point genuinely needs
signposting, direct attention visually — flash a border, dim the rest.

## Generated-prose tells — rewrite as a claim with a number

| Banned | Why it fails | Replacement shape |
|---|---|---|
| It is essential to understand that… | announces importance instead of demonstrating it | state the fact: "Misaligned reads cost 2 cycles" |
| In today's fast-paced digital landscape… | contentless throat-clearing | delete; open on the mechanism |
| Crucial factors to keep in mind include… | list-of-lists preamble | name the one factor that dominates |
| A deeper look reveals unique insights… | promises depth, delivers none | show the measurement |
| Let's explore how this impacts operations… | vague verb, vague object | "This adds 40ms to every write" |
| Furthermore, it is worth noting that… | filler connective | start the sentence at the noun |
| …plays a pivotal role in security | unfalsifiable | "…is the only check on the auth path" |
| An array of complex elements governs this | evasive | name the three elements |
| To better appreciate this concept… | condescending scaffold | give the example directly |
| We must harness the power of… | marketing register | "Use `mmap` here because…" |

## Passive textbook explanations — the ten canonical offenders

Each of these is a real sentence that reads as authoritative and teaches almost nothing.
The replacement is always *headline + figure*, never a better sentence.

1. ~~"The function below executes a loop to find prime numbers efficiently."~~
   → **"Sieving beats trial division past n=1000"** + the two loops side by side with
   operation counts.
2. ~~"This system design ensures that data loss is minimised during server crashes."~~
   → **"A write is durable only after fsync returns"** + timeline of the crash window.
3. ~~"Encryption algorithms are applied to sensitive files to maintain data privacy."~~
   → **"AES-GCM gives you secrecy and tamper detection in one pass"** + block diagram
   showing the tag output.
4. ~~"A hash function maps arbitrary size data into fixed-size string values."~~
   → **"Collisions are guaranteed; the question is how hard they are to find"** +
   pigeonhole picture with input and output cardinalities.
5. ~~"Network packets are routed through multiple nodes to prevent interception."~~
   → **"Every hop is a machine that can read your plaintext"** + the hop chain, one node
   marked hostile.
6. ~~"The derivative represents the instantaneous rate of change over time."~~
   → **"The derivative is the slope of the tangent"** + curve with tangent drawn.
7. ~~"SQL injection attacks are executed when malicious code is inserted into input."~~
   → **"Concatenation is the vulnerability; the payload is just proof"** + the built query
   string with the injected fragment in the accent colour.
8. ~~"Buffer overflows happen when data exceeds the buffer's storage capacity."~~
   → **"Byte 65 lands on the saved return address"** + the byte column with the overflow
   crossing the boundary.
9. ~~"The fundamental theorem connects differentiation with integration."~~
   → **"Integrating then differentiating returns the original function"** + the two
   operations as inverse arrows over one curve.
10. ~~"Phishing campaigns use social engineering to trick operators into leaking
    credentials."~~ → **"The attack is a login page you already trust"** + the two URLs
    side by side with the differing character marked.

## Definitional crutches — replace the definition with the mechanism

1. Pointer → **"A pointer is an integer with a promise"** + byte column, address vs value.
2. Public-key crypto → **"You publish the lock and keep the key"** + two-key diagram with
   the one-way arrow.
3. Firewall → **"A firewall is a list of allowed tuples"** + the actual rule table, five rows.
4. Matrix → **"A matrix is a transformation of space"** + grid before and after.
5. Malware → **"Malware is code that runs with your privileges"** + process tree with the
   inherited token marked.
6. Algorithm → **"An algorithm is a cost you can predict"** + input size against operations.
7. Risk assessment → **"Risk is likelihood times blast radius"** + the 2×2 with your
   systems plotted on it.
8. Zero-day → **"The window is patch date minus discovery date"** + timeline with the
   exposure interval shaded.
9. Linear regression → **"Regression picks the line minimising squared vertical distance"**
   + scatter with residual segments drawn.
10. Big-O → **"Big-O throws away everything except the growth"** + two curves crossing,
    constants annotated.

## Weak words

Cut on sight: *generally, typically, arguably, somewhat, fairly, quite possibly, it could
be argued, in some sense, more or less.* Either the claim holds under stated conditions —
state the conditions — or it does not belong on a slide.

The exception worth honouring: genuine uncertainty is not hedging. "We do not know why this
regresses above 8 cores" is a strong sentence. "This generally regresses" is a weak one.
The difference is that the first names the boundary of your knowledge and the second blurs it.
