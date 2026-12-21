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

# Week 05 Designing
- Awarded: 2.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: the architectures are discussed at impressive detail; moreso during the follow-ups; I endorse the subtle detail that LLM RECOMMENDS one architecture rather than DECIDING

## Task 2
- Awarded: 1b
- Commentary: the ADR is overall very nice, but I had a lot of trouble finding the decision and its rationale - the table kinda hides them - they deserve a separate section in early parts of the document; I appreciate the diagram with concrete components proposal and the subtle detail of highlighting the architecture's status as Proposed

## Task 3
- Awarded: 0b
- Commentary: nothing submitted; submitting passable submission without a skill in assignment focused on skills nicely reveals flaws in the assignment's design; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 5.25b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; nice that you took extra steps with validation and cleanup of the repo

## Task 2
- Awarded: 1b
- Commentary: AST-based splitting with fallback to line-based splitting with overlap is exactly the kind of thing we'd want to see here; tests are a nice touch; good that you prune build artifacts, git history and such, but you should include also non-code files - they may provide extra context

## Task 3
- Awarded: 1.25b
- Commentary: TF-IDF is okay choice, an embedding model (even a small non-code one) would have been more interesting; using database for storage is a nice idea, but a vector database would have been more fitting for this task

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice; good that you also validate retrieval results

## Task 5
- Awarded: 1b
- Commentary: nice that your setup worked for most cases; good catch about the code-text contradiction

## Bonus 1
- Awarded: 1b
- Commentary: great remark about deterministic dependency retrieval with RAG as an addition; same for dynamic retrieved context size

# Week 08 Dissecting
- Awarded: 6b out of 5b
- Commentary: task 2 - did you also try invoking it?; task 7 - in best case, the agent will do so even without an explicit instruction; task 10 - quite cool, especially the accessibility of running local models and that you build your own skills - do you also utilize subagents and orchestration? also regarding the skills - the same way you store action plan as .md (good habit!), do you also try to condense long (successful) sessions as skills afterwards?

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 1b

# Week 09 Large Repository
- Awarded: 4b out of 5b
- Commentary: you probably actually tried all the approaches (hierarchical agents.md exist); it would of course be much better to also see a report and your assessment on which worked the best for you; the rude mostly helps when your agent jams and refuses to respect some rules or constraints (recently, mine refused to stop trying to access external directories despite repeated instructions not to until I wrote 'F*ck!!!'); the experiment's size/relevance is limited, the assignment was trying to be mindful of your tokens, hopefully you will keep these approaches in mind in future

## Task 1 - Basic
- Awarded: 1b

## Task 2 - Rude
- Awarded: 1b

## Task 3 - Hierarchic Agents.md
- Awarded: 1b

## Task 4 - Hierarchic Agents.md + Grep
- Awarded: 1b

## Task 5 - Comparison
- Awarded: 0b