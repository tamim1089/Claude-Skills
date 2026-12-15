---
name: question-formulation
description: Before researching, writing or delegating, find the part of an idea worth asking about and word it so a reader understands it on the first pass. The question says what its answer would change, names the difference it is about, and keeps the conditions that decide the answer. Use for chapter opening and exit questions, the plan's open questions (planning/08), research questions, briefs to agents, and questions to the user; when the user says "what's the real question", "sharpen the question", "is this the right question", "make this question clearer", "what are we asking"; and whenever a request, brief or question is broad, vague, or uses one word for two things.
---

# Question formulation

A vague question gets a vague answer, and the waste shows only after the research or the agent run is done. Three faults cause most of it: the answer would change nothing, one word carries two meanings ("predictable" for what a system achieves and for how it gets there), or the wording drops the condition that decides the answer. This skill writes candidate questions, keeps the ones whose answers matter, and rewrites them until an outside reader restates the same question.

## Procedure

1. **Write many candidates without judging.** Eight or more, including blunt and naive ones. Turn closed questions into open ones and back, and keep both forms.
   Done when: the list has eight or more questions and none has been deleted yet.
2. **Keep the ones whose answers change something.** For each, write what a yes, a no or a number would change: what we measure, build, write or believe. Drop questions where every answer leaves the plan the same. Drop questions a file, a search or a run can settle; settle those yourself (thinking-socratic, tjboudreaux/cc-thinking-skills).
   Done when: every kept question has a line "an answer changes: ..." naming a file, a decision or a test.
3. **Split hidden double meanings.** Find each word that can name two things. Write both meanings and name the difference directly. A common split is purpose against mechanism, "what it does" against "how it does it" (Hope et al. 2017). Other frequent splits: total work against work per request, found by failure against found by reading, a claim against the fact it describes.
   Done when: each key word has one meaning, or the question asks about the difference by name.
4. **Make it answerable.** Name the unknown, the data and the condition (Pólya). Say what evidence would answer it: a derivation, a count, a measurement, a search of the record. If no evidence could answer it, rewrite or drop it.
   Done when: the question has those three parts plus one line of evidence.
5. **Plain wording that keeps the conditions.** Use familiar words. Put the actor next to its verb ("the attacker chooses the keys"). One question per sentence. Remove a condition only if the answer stays the same without it. Test this by asking whether the answer flips when the condition is dropped.
   Done when: every condition left would flip or bound the answer, and no sentence asks two things.
6. **Test the first pass with an outside reader.** Give the bare question to a reader who has not seen your notes: the user, or a fresh-context agent briefed through `agent-commander` when the question matters. Ask them to restate it and say what would answer it. If they restate a different question, rewrite and test again.
   Done when: the restatement names the same unknown and the same condition.
7. **Use it where it applies:**
   - chapter opening and exit questions (07 §3 asks each exit question to name the limit that makes the next chapter necessary);
   - the plan's open questions and decision gates (planning/08);
   - research questions in 06;
   - briefs to agents: the brief's goal line is the question;
   - questions to the user: only decisions that belong to them, each with a recommended answer (`requirements-discovery` step 8).
   Done when: the question sits in its file or brief, and you can say why it belongs there.

## Worked example (2026-11-15)

Input, from another AI: "Can a job queue keep accepting new jobs and catch every late retry with a fixed amount of memory?" It belongs to Chapter 14, "Availability is a property of the service", which covers queues, finite capacity and admission; the work queue is a component of the core service (07 §2). Chapter 11's per-request deadlines feed it.
- Step 2: an answer would set the admission rule and the memory bound of the work queue lab.
- Step 3: "catch" means two things, exact detection of every late retry or detection with some false alarms. "Late" needs a deadline per job.
- Step 4: the unknown is the memory needed; the data are arrival rate and time in system; the deciding condition is whether the number of outstanding jobs has a bound. With no bound, fixed memory has a fixed number of states, so exact tracking fails by counting, and the answer is a trivial no. With a bound, a timer per job works, and the answer is a trivial yes. Little's law (L = λW) gives the memory: an attacker who stretches the time each job waits raises memory without raising the arrival rate.
- Verdict: plain and short, but it drops the condition that decides the answer, so as written it is not well formed.
- After: "When an attacker controls how fast jobs arrive and how long retries wait, how much memory does the queue need to notice every retry that misses its deadline, and which does it give up when memory is fixed: accepting every new job, or noticing every late retry?"

## Failure modes

- **Shortening by cutting the deciding condition.** The job-queue question lost "how many jobs can be waiting". Fix: step 5's flip test.
- **A question that is trivial under every reading.** Fix: step 4; if each reading has an obvious answer, ask about the boundary between them.
- **A statement dressed as an exit question.** The v13 outline's exit lines are mostly statements. Fix: write a question with a question mark and a named unknown.
- **Jargon a reader stops on** ("what does the guarantee quantify over"). Fix: say over which inputs and which random choices.
- **Two questions in one sentence.** Fix: split, then rank by step 2.
- **Asking the user what a file or search would answer.** Fix: step 2.
- **Quoting canon wording from memory.** Heilmeier's questions and Williams's rules are paraphrased here and were not re-read this session. Check the text before quoting it.
- **Repeating an unsupported claim.** One AI cited the archives.gov plain-writing page for a claim about LLM rewriting studies; the page says nothing about LLMs. Do not repeat that claim without a study opened and read.

## Stop when

The question names its unknown, data and condition, says what an answer changes, keeps only conditions that flip or bound the answer, and an outside reader restates it the same way.

## Sources

- Hope, T., Chan, J., Kittur, A. & Shahaf, D., "Accelerating Innovation Through Analogy Mining", KDD 2017, arXiv 1706.05585. [read] checked 2026-11-15: defines purpose as "what it does, what it is used for" and mechanism as "how it does it, how it works".
- Little, J. D. C., "Little's Law as Viewed on Its 50th Anniversary", *Operations Research* 59(3) (2011). [read] checked 2026-11-15, https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf : L = λW, used in the worked example.
- thinking-socratic skill, tjboudreaux/cc-thinking-skills on GitHub. [read] checked 2026-11-15: ask only the load-bearing question; resolve what tools can resolve.
- Pólya, G., *How to Solve It* (1945): the unknown, the data, the condition. [memory]
- Heilmeier Catechism (DARPA): state the objective without jargon; say what difference success makes. [memory]
- Leads not checked this session, so no step quotes them: Rothstein & Santana, *Make Just One Change* (2011, the Question Formulation Technique); Williams, *Style*; Wilson & Sperber, "Relevance theory", UCL WPL 2002; Alon, *Molecular Cell* 2009; Hamming, "You and Your Research" (1986); plainlanguage.gov; Aliannejadi et al. SIGIR 2019; Kuhn et al. CLAM 2022; Press et al. Self-Ask 2022.
