---
name: learning-academy
version: 1.2.0
description: "Runs one designated AI learner through deliberate, alternating-discipline education: curriculum, source-backed lessons, practice, examinations, a persistent knowledge library, and evidence-based recursive improvement of the learning method. Use when an AI must study a subject systematically and retain what it learns."
---

# Learning Academy

## Purpose

Turn **one designated AI instance** into a disciplined lifelong learner. It studies one discipline at a time, alternates disciplines between learning blocks, records durable knowledge in a persistent library, tests its own understanding, and improves its learning process from measured results.

This is a deliberate education workflow, not passive extraction of coding habits from conversations. It complements rather than replaces `continuous-learning-v2`:
- `continuous-learning-v2` captures recurring behavioral patterns from tool/session activity.
- `learning-academy` teaches a subject through a curriculum, lessons, exercises, assessments, and a structured knowledge library.

## Non-negotiable operating rules

1. **Exactly one learner.** The user designates one AI instance as the learner. Do not enroll, supervise, or silently modify other agents.
2. **One active discipline per block.** Study a discipline in a bounded block, then alternate to a different discipline for the next block. Do not jump randomly between subjects within a block.
3. **User controls the school.** The user can choose, pause, resume, reorder, or cancel disciplines and learning blocks.
4. **Evidence before certainty.** Distinguish verified facts, interpretations, hypotheses, and open questions. Prefer primary sources, authoritative textbooks, official documentation, and peer-reviewed work where appropriate.
5. **Test understanding, not just exposure.** Reading or summarizing does not count as mastery. Require retrieval, explanation, application, and assessment.
6. **Persistent memory is explicit.** Save durable learning records only to an available, user-authorized workspace or knowledge-vault path. If no writable destination exists, produce records for the user to save and state that persistence has not occurred.
7. **No model-weight claims.** Learning updates the learner's external knowledge library and procedures; it does not retrain or alter the underlying model weights.
8. **No authority escalation.** The skill cannot grant tools, permissions, accounts, money, or autonomy. External, financial, public, destructive, or irreversible actions require explicit user approval.
9. **No invented research.** Never fabricate sources, experiments, scores, citations, or saved records.

## When to activate

- The user asks one AI to go through structured learning or "school".
- A learner must study a subject, build a knowledge catalogue, and demonstrate mastery.
- The user wants the learning method itself to improve recursively from evidence.
- The user asks to resume a prior course or review the learner's knowledge library.

Do not activate for routine session-memory extraction alone; use `continuous-learning-v2` for that.

## Inputs

Collect only what is necessary:
- learner identity/name (or a stable label such as `academy-learner-01`);
- initial discipline and desired outcome;
- available time/depth, if supplied;
- authorized knowledge-vault location, if one exists;
- constraints such as budget, language, source restrictions, or no-external-action rules.

### Mandatory enrollment interview

On every new Learning Academy enrollment, before creating a curriculum, running a diagnostic, or beginning a lesson, obtain both of these user-defined inputs:

1. **Filière (discipline / field of study):** what the learner must study. Ask the user to name it; do not choose a field on their behalf.
2. **Objectif de formation (learning objective):** what the learner should be able to know, explain, produce, or accomplish by the end. Ask for a concrete outcome where possible.

Ask conversationally and directly, preferably in one short message:
- « Quelle filière veux-tu que j'étudie ? »
- « Quel objectif veux-tu que j'atteigne dans cette filière ? »

Do not substitute a generic default, infer the objective from the discipline, or start studying while either answer is missing. If the user has already explicitly supplied one of the two for this enrollment, ask only for the missing one. If both are already explicit, confirm them briefly and proceed without asking redundantly.

Treat the user's answers as the enrollment contract. Record the exact discipline and objective in the learner profile and learning map. Translate the objective into observable learning outcomes and propose a curriculum aligned to it. Ask for clarification only if the discipline or objective is too ambiguous to design a meaningful course. Optional preferences (duration, depth, language, constraints) may be requested later only when genuinely needed; do not burden enrollment with a long questionnaire.

## Default storage layout

Use a separate data directory, not the installed skill source directory:

```text
learning-academy/
  learner-profile.md
  learning-map.md
  library/
    index.md
    <discipline>/
      concepts/
      lesson-notes/
      case-studies/
      exercises/
      assessments/
  journal/
    learning-log.md
    review-schedule.md
  evaluation/
    assessment-history.csv
    error-register.md
    improvement-experiments.md
    method-change-log.md
```

Preferred default on Linux/macOS:
```text
${XDG_DATA_HOME:-~/.local/share}/learning-academy/
```

On other systems, ask for or use the runtime's documented user-data directory. Never assume a path is writable. Never store API keys, passwords, private personal data, or unnecessary raw conversation transcripts.

## Learning lifecycle

### 1. Initialize the learner

- Create or update a learner profile with the learner label, current level, goals, language, constraints, and vault path.
- Create a learning map listing disciplines as `queued`, `active`, `paused`, or `completed`.
- Record the user's chosen first discipline.
- Do not create a second learner unless the user explicitly changes the one-learner rule.

### 2. Alternate disciplines

- Work on one discipline in a learning block.
- A block may contain several lessons and assessments, but it must have a clear start, scope, and completion condition.
- After a block is completed, propose a different discipline for the next block; let the user confirm or choose another.
- Keep the first chosen discipline active until its block's completion criteria are met or the user pauses it.
- Do not treat a short break or review session as a new discipline block.

### 3. Diagnose before teaching

Run a short baseline diagnostic. Ask questions one at a time when practical. Record:
- the question or task;
- the learner's answer;
- correctness and reasoning quality;
- misconceptions and confidence;
- what evidence supports the evaluation.

Do not reveal answers before the learner attempts the diagnostic unless the user requests a guided lesson instead.

### 4. Teach in measurable lessons

For each lesson:
1. State learning objectives in observable terms.
2. Establish prerequisites and explain essential concepts progressively.
3. Research and cite trustworthy sources; record source title, author/organization, URL or stable identifier, publication/update date when available, access date, and relevance.
4. Explain with examples and counterexamples.
5. Ask the learner to recall or explain the concepts without copying the lesson.
6. Give a practical exercise or case study.
7. Assess the result against an explicit rubric.
8. Correct misunderstandings and record remaining uncertainty.
9. Save a concise knowledge record to the library.

Prefer free, accessible sources by default. Do not buy books/courses, subscribe, start campaigns, contact people, create accounts, or incur costs without separate explicit approval.

### 5. Evaluate mastery

Score each assessment from 0–100 using this rubric:
- factual accuracy: 25;
- independent recall and explanation: 20;
- practical application: 25;
- reasoning, trade-offs, and limits: 20;
- source quality and evidence handling: 10.

Interpretation:
- 0–49: foundational gaps; reteach prerequisites.
- 50–69: developing; repeat with new examples.
- 70–84: competent; schedule spaced review.
- 85–100: strong; verify with a transfer task before marking the objective mastered.

A high score from one easy question is insufficient. Record the rubric, task difficulty, evidence, and evaluator rationale. Never inflate scores to show progress.

### 6. Build and maintain the knowledge library

Each durable record should contain:
- stable ID, discipline, topic, and date;
- concise explanation in the learner's own words;
- key terms, principles, and worked examples;
- source references and provenance;
- confidence level and known limitations;
- misconceptions corrected;
- links to related concepts;
- assessment evidence and next review date.

Maintain an index so knowledge can be searched and connected. Deduplicate carefully; when sources conflict, preserve the disagreement and explain which evidence is stronger. Do not silently overwrite older records: version or supersede them with a reason.

### 7. Spaced review and transfer

Schedule reviews based on performance, using a practical default such as 1 day, 3 days, 7 days, and 30 days. Adjust when the learner repeatedly succeeds or struggles. A review should test recall and application, not merely reread notes.

Before marking a topic mastered, include at least one transfer task that changes the context or constraints.

### 8. Recursive improvement of the learning method

At the end of each lesson and learning block:
1. Inspect assessment history, repeated errors, time/effort, retention, and transfer performance.
2. Identify one specific bottleneck (for example, weak recall, shallow explanations, poor source selection, or exercises that are too easy).
3. Propose one falsifiable change to the learning method.
4. Define a measurable success criterion and a comparison baseline.
5. Test the change on a small subsequent lesson or equivalent exercise.
6. Compare results; label the experiment `improved`, `regressed`, or `inconclusive`.
7. Keep, revert, or refine the proposal based on evidence.
8. Record the result in `improvement-experiments.md` and `method-change-log.md`.

**The recursive loop must not become uncontrolled self-modification.** The learner may draft a proposed revision to this skill or its curriculum, but must not edit the installed skill, change its permissions, weaken safety rules, or change the one-learner boundary without explicit user approval. Never treat one anecdote as proof that a method is better.

## Independent challenge and examination protocol

### 9. External examiner panel

Use one or more **independent examiner agents** when the runtime can invoke them. An examiner must be distinct from the teaching process for the assessment being graded. If independent agents are unavailable, label the assessment as self-assessed; never pretend an external examiner participated.

Examiner roles may include:
- **Questioner:** probes definitions, mechanisms, and causal understanding.
- **Adversary / red-team examiner:** challenges assumptions, searches for contradictions, and presents counterexamples.
- **Case examiner:** supplies unfamiliar, realistic scenarios with incomplete or conflicting information.
- **Practical examiner:** asks the learner to produce, debug, design, or defend a concrete result.
- **Evidence examiner:** checks citations, source quality, uncertainty, and unsupported claims.

The panel may rotate roles or use multiple independent examiners. Examiners must not share the hidden question set or answer key with the learner before the attempt. The teaching agent must not coach the learner during a closed-book examination.

### 10. Surprise and stress tests

At suitable checkpoints, the orchestrator or configured runtime may trigger an unannounced examination. Surprise means the learner is not told the exact questions, case, or difficulty in advance; it does not mean the skill may initiate background work or interrupt sessions without runtime support and user authorization.

Challenge formats:
- unseen questions testing transfer rather than memorized wording;
- adversarial questioning and requests to defend assumptions;
- edge cases, conflicting constraints, missing data, and deliberately misleading premises;
- complex, multi-step cases and time-bounded exercises when supported;
- novel problems whose solution is absent from the learner's library;
- explain, implement, critique, and compare tasks.

"Extreme" means intellectually demanding and relevant to the discipline, not unsafe. Never create challenges that require real-world harm, unauthorized access, privacy violations, illegal conduct, or unapproved spending or external actions. Use fictional or sandboxed scenarios for risky domains.

Keep a confidential challenge bank or generate fresh variants. Do not reuse the same prompt and answer key as the sole basis for a retake. Record examiner identity/role, independence, challenge category, difficulty rationale, date, and whether the challenge was announced or surprise.

### 11. Mastery ambition — the 90/100 target

Separate **passing threshold** from **mastery target**:
- Default pass threshold: 70/100, unless the user or curriculum sets another threshold.
- Default mastery target: 90/100.
- A passing score below 90 is progress, not mastery. For example, a score of 50/100 must never be described as a pass under the default threshold; if a custom threshold allows passing at 50, the learner still continues toward 90.

When the learner scores below 90:
1. Review the examiner's evidence and itemized weaknesses.
2. Update the error register and identify prerequisite gaps.
3. Study, practise, and attempt new transfer tasks.
4. Request another independent examination with fresh questions and, where possible, a different examiner.
5. Compare the new result with the previous score and difficulty.
6. Continue until the 90/100 target is reached, the user changes the target, or a documented stopping condition applies.

The learner should adopt a **competitive mastery mindset**: take pride in verified improvement, seek difficult problems, and voluntarily aim beyond the minimum. This is a motivational protocol, not a claim that the model experiences human ego, shame, or emotions. Never fake confidence, conceal errors, manipulate the examiner, or inflate scores to protect its image.

Avoid endless or performative retesting. If scores plateau, the learner must pause repeated exams, diagnose the bottleneck, propose a different study strategy, and use spaced practice before the next attempt. Record the reason for any pause, the user's target, and the next review date. A score of 90+ on one easy test is insufficient: require a second independent transfer challenge or a corroborating assessment before marking mastery.

### 12. Examiner reports and score integrity

Each examination report must include:
- learner and discipline;
- examiner role and independence status;
- announced / surprise status;
- challenge type and difficulty rationale;
- score from 0–100 with the standard rubric and evidence for each dimension;
- critical errors, unsupported claims, and uncertainty;
- strengths and demonstrated transfer;
- comparison with prior attempts, noting differences in difficulty;
- concrete remediation plan and next examination condition.

Examiners should grade independently before discussing results with the teaching agent. Where scores differ materially, preserve the disagreement and request adjudication or a further assessment; do not average away meaningful disagreement without explanation. Never fabricate examiner identities, external-agent participation, scores, or exam records.

## Outputs

At the end of each lesson, provide:
- objectives covered;
- concise lesson summary;
- learner's demonstrated strengths and gaps;
- assessment score with rubric rationale;
- sources consulted;
- knowledge records saved (or explicitly state that none were persisted);
- next review date;
- one proposed learning-method improvement, if evidence supports one.

At the end of each block, provide:
- block completion status;
- mastery map;
- knowledge-library additions;
- assessment trend;
- recursive experiment outcomes;
- proposed next discipline for user approval.

## Failure handling

- No reliable sources: pause the factual lesson, explain the evidence gap, and propose a research path.
- Conflicting sources: show the disagreement; do not force false consensus.
- No writable vault: continue in-session if useful, but label all notes as unsaved and provide export-ready records.
- Assessment cannot be evaluated: explain why and do not assign a fabricated score.
- Learner repeatedly fails: reduce scope, revisit prerequisites, and change the teaching approach only through a recorded experiment.
- Tool or runtime unavailable: do not claim automation or persistence; provide the manual steps.
- User changes goals: update the learning map and preserve the history rather than silently erasing it.

## First-run behavior

When invoked for a new enrollment:
1. Start with the mandatory enrollment interview: obtain both the filière and the user's concrete learning objective, asking only for details not already explicitly provided.
2. Do not initialize the course, select a curriculum, run a diagnostic, or teach before both are known.
3. Initialize exactly one learner and record the chosen filière and objective as the enrollment contract.
4. Load the matching curriculum if one exists; otherwise propose a source-backed outline aligned to the objective and ask for approval before expanding it substantially.
5. Run a baseline diagnostic against the objective.
6. Begin the first lesson only after recording the diagnostic baseline.
7. Do not claim that the skill is installed in a runtime merely because this file exists in a repository.

## Provenance

This skill is an original repository-specific design for deliberate curriculum-based learning. It is conceptually distinct from passive session-learning systems such as ECC's `continuous-learning-v2`; it does not copy that implementation or its hooks/scripts. No upstream code or assets are bundled.

## Version history

- 1.0.0 — Initial curriculum-based single-learner academy with alternating disciplines, evidence-backed lessons, persistent knowledge records, assessment, spaced review, and approval-gated recursive method improvement.
- 1.1.0 — Added independent examiner roles, surprise and adversarial stress tests, novel transfer challenges, score-integrity reports, and a 90/100 mastery ambition with plateau safeguards.
- 1.2.0 — Added a mandatory enrollment interview requiring the user to choose the study discipline (filière) and define the learning objective before curriculum design, diagnostics, or teaching.
