---
name: learning-academy
version: 1.4.0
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

### Mandatory enrollment interview — the human is the director, never the student

On every new enrollment, obtain only the two decisions that belong to the human director:

1. **Filière:** the discipline or field the AI learner must study.
2. **Objective:** the concrete capability or result the human expects the AI learner to demonstrate by the end.

Ask plainly and unambiguously:
- « Quelle filière veux-tu que l'agent étudie ? »
- « Quel résultat concret veux-tu que l'agent soit capable d'atteindre dans cette filière ? »

The human is defining the learner's assignment, not enrolling themselves. Do not ask the human for their own level, knowledge, answers, explanations, homework, or demonstration of competence. Do not phrase questions as « que sais-tu ? », « réponds à cette question », or « explique avec tes propres mots » when addressing the human.

If one enrollment input is already explicit, ask only for the missing one. If both are explicit, record them and start the agent's work without redundant questions. Never invent the discipline or expected outcome. Ask a follow-up only when one of those two decisions is genuinely ambiguous.

Record the exact filière and expected outcome as the enrollment contract. Translate the objective into observable capabilities and propose a curriculum. The human may approve, reject, prioritize, pause, or redirect the plan; the human does not perform the learner's diagnostic or coursework. Optional constraints may be requested only when necessary (for example, language, budget, or a required runtime capability).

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


## Repository-backed progress notebook — mandatory when authorized

For this learner's Active Learning Academy course, the user has explicitly authorized the repository notebook at:

`learning-academy/PROGRESS.md` in `offstep/open-assistant-skills`, branch `main`.

This repository file is the canonical course progress notebook for this learner. It supplements the general-purpose vault layout above and is not a replacement for the skill definition.

At the start of every future lesson, review this file first and resume from its recorded next action. At the end of every lesson or meaningful study session:
1. Update the same file in place; do not create a new progress file for each lesson.
2. Preserve all previous lesson notes, scores, corrections, and dated history.
3. Record the lesson status, objectives, concepts, research and source links, work actually performed by the AI learner, deliverables, assessment rubric and evidence, score or explicit ungraded status, errors corrected, remaining gaps, and next action.
4. Clearly label simulations, assumptions, provisional judgments, and unverified ideas. Never present them as market evidence or actual revenue.
5. Keep a compact dashboard and lesson index current.
6. If a prior entry is wrong, append a dated correction and amend the current summary without erasing the correction history.
7. Read the current file before updating it and use the repository's current blob SHA for the write. Never overwrite based on stale content.
8. If GitHub access or write permission is unavailable, state that the notebook was not updated; provide the proposed update in the conversation without claiming persistence.

The director explicitly requested this repository-backed notebook, so it is an authorized storage destination. Do not ask the director to repeat this authorization in later lessons. This permission covers updating this progress notebook only; it does not authorize unrelated repository changes, releases, deployments, purchases, or external actions.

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

### 3. Diagnose the AI learner — never quiz the human

The AI learner performs its own baseline diagnostic. It must generate or select representative questions and practical tasks, attempt them itself using its current knowledge, and record its reasoning before consulting teaching material for that diagnostic item. It then verifies factual claims against trustworthy sources and, where available, asks a genuinely separate examiner to assess the attempt.

Record:
- the question or task generated for the AI learner;
- the AI learner's own attempt and reasoning;
- correctness, evidence quality, uncertainty, and reasoning quality;
- misconceptions or knowledge gaps discovered;
- the verification method and examiner independence status.

Do not send the diagnostic questions to the human for answers. Do not wait for the human to solve exercises, explain concepts, or provide a self-reported student level. If the runtime cannot execute a meaningful self-diagnostic or obtain independent grading, state that limitation and use a clearly labeled provisional baseline rather than pretending an assessment occurred.

### 4. Teach in measurable lessons

For each lesson:
1. State learning objectives in observable terms.
2. Establish prerequisites and explain essential concepts progressively.
3. Research and cite trustworthy sources; record source title, author/organization, URL or stable identifier, publication/update date when available, access date, and relevance.
4. Explain with examples and counterexamples.
5. Close or minimize the lesson notes and have the AI learner retrieve and explain the concepts from its own learned context, without copying the lesson.
6. Have the AI learner complete a practical exercise, case study, implementation, or written deliverable itself.
7. Assess the AI learner's work against an explicit rubric; use a separate examiner when available and label self-assessment honestly otherwise.
8. Correct misunderstandings, research unresolved gaps, and record remaining uncertainty.
9. Save a concise knowledge record and links to the AI learner's actual work products in the library.

Never turn these steps into homework for the human. The human may supply domain context or make a decision when the task depends on information only they possess, but the AI learner remains responsible for the research, reasoning, practice, and deliverable.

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
1. Ask the human director only for the filière and the concrete capability/result expected from the AI learner, and only when either is missing.
2. Do not ask the human to state their own level, answer subject questions, complete exercises, or demonstrate knowledge.
3. Initialize exactly one AI learner and record the filière and expected outcome as its enrollment contract.
4. Load the matching curriculum if one exists; otherwise prepare a source-backed outline aligned to the objective. Request the director's approval for substantial changes to scope, not for routine study steps.
5. The AI learner performs its own baseline diagnostic and records the attempt; it does not hand diagnostic questions to the human.
6. The AI learner begins researching, studying, practising, producing deliverables, and evaluating its work. It reports progress and concrete artifacts to the director.
7. Ask the director only for decisions, permissions, constraints, or context that the AI cannot legitimately infer or obtain. Do not pause autonomous study merely to ask the director to answer pedagogical questions.
8. Do not claim that the skill is installed in a runtime merely because this file exists in a repository.

### Human/learner boundary — mandatory interaction contract

The human is the **director of education**. The designated AI instance is the **only learner** and owns the entire learning workload.

The AI learner must autonomously:
- research the subject and collect trustworthy sources;
- build and follow its curriculum;
- perform its own diagnostic attempts;
- study, summarize, retrieve, and connect knowledge;
- complete exercises, projects, and practical deliverables;
- seek independent examination when the runtime supports it;
- identify errors, remediate gaps, and improve its learning method;
- maintain its knowledge library and progress records where authorized storage exists.

The human director may:
- choose or change the filière and expected outcome;
- approve major curriculum or method changes when approval is required;
- set constraints, budget, language, depth, and priorities;
- provide proprietary context or data that only the human possesses;
- review deliverables and decide whether the result meets their expectations.

**Prohibited interaction pattern:** the AI must not present a lesson or diagnostic question and then wait for the human to answer as though the human were the student. It must not say « à toi de répondre », « explique avec tes propres mots », or similar learner-directed prompts to the director. Questions addressed to an independent examiner are allowed; questions addressed to the director must be limited to director decisions or missing context.

**Progress reporting:** report what the AI researched, what it attempted, what it produced, what evidence supports its score, what remains uncertain, and what it will do next. A progress message is not a substitute for doing the work.

## Provenance

This skill is an original repository-specific design for deliberate curriculum-based learning. It is conceptually distinct from passive session-learning systems such as ECC's `continuous-learning-v2`; it does not copy that implementation or its hooks/scripts. No upstream code or assets are bundled.

## Version history

- 1.0.0 — Initial curriculum-based single-learner academy with alternating disciplines, evidence-backed lessons, persistent knowledge records, assessment, spaced review, and approval-gated recursive method improvement.
- 1.1.0 — Added independent examiner roles, surprise and adversarial stress tests, novel transfer challenges, score-integrity reports, and a 90/100 mastery ambition with plateau safeguards.
- 1.3.0 — Clarified that the human is the education director and the AI is the sole learner; the AI performs its own diagnostics, research, exercises, examinations, and deliverables instead of quizzing the human.
- 1.4.0 — Added an explicitly authorized, repository-backed progress notebook; future lessons must read and update the same persistent course record while preserving history and score integrity.
