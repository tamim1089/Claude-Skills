# What to show

Every element on the page answers a question the reader has at that moment. The reader's need decides what appears; there is no quota per chapter.

## The decision table

| The reader needs to… | Show | Rules | Don't |
|---|---|---|---|
| see that something real happened | **Captured output or a screenshot** of the actual run | State the tool version, command and machine. Crop to the evidence. Keep the raw log in the repo | Decorate; show a terminal the reader can't interpret yet |
| see how state changes | **State diagram** (memory, buckets, pointers, ring indices) drawn from a real run | Keep the same object identities and colours across the chapter; show before and after | Draw boxes the code doesn't have |
| hold the book's framework | **The one recurring diagram** (in DSUA: what the check observes against what the requirement needs) | Redraw only the part that changed in this chapter | Invent a new framework picture per chapter |
| see a trend, cost or distribution | **Plot computed from data** | Axes with ticks and units; label each point measured, modelled or simulated; generate it by script from saved data | Hand-draw curves; plot without the data file |
| compare two cases | **Side-by-side pair**, or a small table when there are two real dimensions | The pair differs in exactly one thing, such as the secret seed | Use a table for a single list |
| see the exact faulty line | **Short listing**, at most about 25 lines | Mark the line where the check falls short; it must compile and run in the pinned environment | Paste whole files |
| see what the fix changed | **Real patch as a diff** | Link the upstream commit and record the date checked | Paraphrase the patch |
| understand an algorithm independent of language | **Pseudocode** in one consistent style | Real code goes in the repository | Mix pseudocode styles |
| follow an argument | **Derivation**, with a proof idea before any formal proof | Every step on first encounter; later chapters fade support and let the reader fill steps | Skip the deciding step |
| place a claim in time | **Short history**: who, when, and the problem that forced the idea | Verified dates and names; a real quote or a careful paraphrase | Add an anecdote by ritual before every definition |
| act on it | **Lab step** | The reader writes a prediction first; include a control and a run that should fail; vulnerable, patched and secure variants | Ask the reader to retype commands without thinking |
| check themselves | **Problem** with a rating, a hint and a solution | Needs choosing and using an idea; some problems mix earlier chapters without naming the category | Ask recall questions |
| see a misconception break | **Counterexample**, or a secure near-neighbour | The smallest case that separates the two models | Argue in prose when one example would do |
| connect to another field | **Cross-field link** | Passes the admission test: the inference it enables, the relation it rests on, and where it breaks | Use analogy as decoration |
| find things later | **Reference table**, glossary entry, index term | Stable IDs for claims, labs, figures and problems | Add summary boxes that repeat the text |
| trust a source | **Inline citation with a locator** (section, page, line or commit) | Status recorded in the source register | Cite "studies show" |

## The usual set for one technical chapter

This is not a quota. Most technical chapters end up with roughly:
- one recurring diagram, adapted;
- one or two state diagrams;
- one data plot;
- one contrast pair;
- two to four short listings;
- one real patch;
- one or two captured runs;
- one full derivation;
- a lab;
- a problem set on a ladder: warm-ups, basics, derivations, labs, transfer, open problems;
- fallacies and pitfalls;
- historical notes;
- links to the advisory, patch, paper and lab folder.

## Figure checklist

1. What question does it answer? Write that question in the caption.
2. Where did the data or structure come from? State it in the caption or a note.
3. Is every number labelled with its unit and status?
4. Can a reader who skipped the paragraph still read it?
5. Does it use the same names and conventions as the figures around it?
6. Is it reproducible from a script in the repo?
7. Do we have the rights to reuse it, or did we draw it ourselves?
