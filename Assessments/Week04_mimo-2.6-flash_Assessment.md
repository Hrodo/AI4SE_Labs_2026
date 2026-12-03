# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The submission is a single-file LangGraph StateGraph (refine.py) with six nodes: three LLM-invoking nodes (extract, refine, review, each enforced to use a distinct permitted model), three deterministic nodes (load, validate, export), and a bounded review-to-refine feedback loop driven by a conditional edge. OS coverage is engineered into schemas, prompts, and code: unique REQ-/BL- IDs, source tracing via candidate provenance, Must/Should/Could priorities with a rendered priority scale, duplicate/consistency/completeness checks, and a reasoned blacklist. All 5 ANS and all 9 OS requirements are met (14/14); weaknesses in the generated document itself (needs_review status, unverified quotes, a catch-all blacklist entry) are honestly reported and do not violate the assignment's rule that each OS spec only needs a mechanism in the network.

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

### Evidence for each met requirement

**ANS1** - Week_04_Requirements/Task_1/refine.py:422-498 — `extract` (line 428 `grounded_call(caller, "extract", models[0], ...)`), `refine` (line 462 `caller.call("refine", models[1], REFINE, ...)`), and `review` (line 479 `grounded_call(caller, "review", models[2], ...)`) — three separate graph nodes each invoke the OpenAI API with a Pydantic-validated structured response.

**ANS2** - Week_04_Requirements/Task_1/refine.py:417-471, 500-525 — `load` (file ingestion + SHA-256), `validate` (`validate_draft` candidate-accounting checks), and `export` (ID assignment + Markdown/JSON rendering) — three non-LLM nodes are registered in the graph (line 528-530).

**ANS3** - Week_04_Requirements/Task_1/refine.py:494-498, 534-536 — `review` returns `feedback`/`approved`, and `graph.add_conditional_edges("review", ... "refine")` routes back to refinement with issues when not approved and the pass limit is not reached — a real checking node looping output back to the producer, exercised for 3 passes in the saved run.

**ANS4** - Week_04_Requirements/Task_1/refine.py:412-413, 545-547, 556-558 — `build_graph` raises unless `len(set(models)) == 3` and each is in `ALLOWED_MODELS`; CLI defaults are `gpt-4.1-nano` (extract), `gpt-5-mini` (refine), `gpt-4o-mini` (review), all distinct and from the assignment's allowed list.

**ANS5** - Week_04_Requirements/Task_1/refine.py:17, 527-537 — `from langgraph.graph import END, START, StateGraph`; `StateGraph(State)`, `add_node`, `add_edge`, `add_conditional_edges`, `graph.compile()` — a compiled LangGraph state machine (also verified by 24 offline tests in test_refine.py that run the real LangGraph runtime).

**OS1** - Week_04_Requirements/Task_1/refine.py:366-407, 524 — `render(artifact)` assembles one Markdown document (title, scope, priority scale, glossary, requirements, blacklist, open questions, source manifest, evidence ledger) written to `output/requirements.md`, confirmed as a single 5107-line document containing all sections.

**OS2** - Week_04_Requirements/Task_1/refine.py:516-519 — export assigns `"id": f"REQ-{i:04d}"` per requirement and `f"BL-{i:04d}"` per blacklist entry; the output shows 36 unique REQ-0001..REQ-0036 headings plus BL-0001.

**OS3** - Week_04_Requirements/Task_1/refine.py:51, 70, 360-362 — REFINE prompt instructs "Merge semantic duplicates while preserving EVERY contributing candidate ID", the REVIEW prompt audits for "semantic duplicates", and `validate_draft` deterministically flags duplicate normalized requirement names — a dedicated mechanism for each element of the spec.

**OS4** - Week_04_Requirements/Task_1/refine.py:340-343, 369-371, 381 — each candidate records `source` (relative filename) and `chunk`, and `sources(entry)` derives per-requirement `Sources:` lines from `candidate_ids`; the output document lists source filenames (and a SHA-256 source manifest) for every REQ and BL entry.

**OS5** - Week_04_Requirements/Task_1/refine.py:106-111 — `Requirement` schema requires `name` and `explanation` (both `min_length=1`), with the REFINE prompt demanding "a short name, a paragraph of explanation"; output entries follow `### REQ-xxxx: <name>` with a full paragraph (e.g. REQ-0001 at requirements.md:26-34).

**OS6** - Week_04_Requirements/Task_1/refine.py:27-31, 109-110, 374-375 — `priority: Literal["Must","Should","Could"]` plus `priority_reason` is mandatory per requirement, and the `PRIORITIES` scale definitions are rendered as a "## Priority scale" section (requirements.md:7-11).

**OS7** - Week_04_Requirements/Task_1/refine.py:54-58, 71, 360-362 — REFINE prompt enforces "consistent terminology and 'shall' for required behavior" and resolves conflicting requests via blacklist/open questions; REVIEW audits "vocabulary" and contradictory behavior; `validate_draft` blocks duplicate names — consistency is addressed by prompt, reviewer, and code.

**OS8** - Week_04_Requirements/Task_1/refine.py:38-48, 73, 353-354 — EXTRACT prompt requires extracting "all candidate software requirements" from every chunk, REVIEW reads "the ORIGINAL chunk to detect requirements extraction missed" and adds findings as new candidates, and `validate_draft` raises "Unaccounted candidates" issues that block approval until resolved.

**OS9** - Week_04_Requirements/Task_1/refine.py:114-126, 59-62, 387-393 — `Discarded` schema mandates `name`, `reason`, and `candidate_ids`; REFINE prompt requires recording every discarded conflicting/nonsensical candidate in the blacklist with a reason; render emits a "## Blacklist" section (present in output as BL-0001 with an explanation, sources, and 82 candidate IDs).
