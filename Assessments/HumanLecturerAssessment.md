# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: nice choices; for alternatives look up think tags, CoT, few-shot prompting

## Task 2
- Awarded: 1b
- Commentary: great that you compared several models and even repeated the experiments 6x (where are they stored tho? or were the responses identical across all runs?) - that considerably improves relevance of your findings; a violin plot of individual inference times might have been nice; notice that all model x prompt combinations handle prediction on line 67 correctly (force empty result set) except STAR with the older model

## Task 3
- Awarded: 1b
- Commentary: F1 is a good idea for classification/retrieval tasks; appreciate the nuance in different F1 variations here; but since we are already considering different F1 variations, it might be more interesting to observe both empty-set F1 and non-empty-set F1 rather than crunching it into an average -> because although the BR-F1 may be a little more informative than F1, but based on that, will you know whether to focus in improving your results with empty result set cases or the non-empty cases?

## Task 4
- Awarded: 2b
- Commentary: nice comparison and usage of statistical tests; heatmap is an interesting visualisation idea here; in most scenarios, it is good to consider using parametric tests first as long as the requirements for them are met (e.g. data normality, which you discover by using normality statistical tests)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: careful about SUFFIXES, for another instance of problem, there might be different file types; SAFETY is fantastic (preventing prompt injection), moreso that you explicitly define and reuse it; the report has some nice hightlights - agent justification, run stats, suggested implementation improvements; in report, I like particularly review status, refinement passes, evidence ledger; ground_quote is a cool deterministic addition; cache addressed by content (rather than name) is nice; checking that output directory is not relative to input is a really nice detail; cool that you have tests; cool that you store several outputs (intermediate results) in different files - it enables easier auditing and retrying of only later steps
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |
