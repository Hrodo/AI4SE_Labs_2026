# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: krivosudsky built a compiled LangGraph `StateGraph` with five nodes (load, extract, refine, validate, review, export), three of which are distinct LLM-invoking roles using three different permitted models (gpt-4.1-nano, gpt-5-mini, gpt-4o-mini), plus deterministic load/validate/export nodes and a feedback conditional edge from review back to refine. The Pydantic schemas, candidate-ledger accounting, source hashes, priority scale, blacklist, and single Markdown exporter directly address every AS/NOS spec even though the live run reached its pass limit and exported as `needs_review` with quality issues. Per the assignment, the OS output specs need not be met perfectly as long as each is addressed by an element of the network; all ten (ANS + OS) are.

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

**ANS1** - refine.py:422-459 (`extract`), 461-468 (`refine`), 473-498 (`review`) — three nodes each invoke `caller.call(...)`, which calls the OpenAI SDK (`APICaller.call`, refine.py:164-222), producing one LLM node per chunk for extraction, one global refinement call, and one per-chunk review call.

**ANS2** - refine.py:417-420 (`load`), 470-471 (`validate`), 500-525 (`export`) — `load` reads/recursively splits files and hashes bytes; `validate` runs `validate_draft` (refine.py:346-363); `export` runs `render` (refine.py:366-407) and writes artifacts. None invoke an LLM.

**ANS3** - refine.py:534-536 — `graph.add_conditional_edges("review", lambda state: "export" if state["approved"] or state["iteration"] >= max_iterations else "refine", ...)`. Review feedback (`state["feedback"]`) and recovered candidates feed the next refinement pass; report.md confirms three passes executed.

**ANS4** - refine.py:411-413 and 527-529 — `models` is a 3-tuple of distinct allowed models; `build_graph` raises if `len(set(models)) != 3`. Defaults (README.md:27-29): extract=gpt-4.1-nano, refine=gpt-5-mini, review=gpt-4o-mini; output/requirements.json:5-9 records the same three roles.

**ANS5** - refine.py:17 (`from langgraph.graph import END, START, StateGraph`) and refine.py:527-537 (`StateGraph(State)`, `add_node`, `add_edge`, `add_conditional_edges`, `compile`). README.md:3 cites LangGraph and report.md:55 confirms "This is a compiled LangGraph StateGraph".

**OS1** - refine.py:366-407 (`render`) and 524 — produces one Markdown document containing title/scope, priority scale, glossary, requirements, blacklist, open questions, source manifest, and evidence ledger. requirements.md is the single generated document (report.md:21).

**OS2** - refine.py:516 (`REQ-{i:04d}`) and 518 (`BL-{i:04d}`) assign deterministic sequential IDs; report.md:157 notes "All 36 accepted IDs are unique". The `REQ-/BL-` IDs appear in requirements.md headers.

**OS3** - refine.py:41-42, 51-52 (EXTRACT/REFINE prompts merge semantic duplicates), refine.py:69-71 (REVIEW checks duplicates), refine.py:360-362 (`validate_draft` normalizes names and flags duplicates), `add_findings` (refine.py:325-343) deduplicates by source/name/quote. Mechanism addresses deduplication; the OS need not be perfectly met per the task.

**OS4** - Each candidate stores `source` (relative filename), `chunk` id, and `sha256` of the original bytes (add_findings at refine.py:340-342, load_documents refine.py:249-250); `render` emits per-requirement `Sources:` (refine.py:378-382) and a `## Source manifest` (refine.py:396-397); `ground_quote` verifies the evidence quote is a verbatim span of the source chunk (refine.py:256-284).

**OS5** - Pydantic `Requirement` schema requires `name` (min_length 1) and `explanation` (min_length 1) (refine.py:106-108); EXTRACT prompt (refine.py:43-44) and REFINE prompt (refine.py:52-53) require a descriptive name and paragraph explanation; `render` prints each as `### REQ-...: <name>` then the paragraph (refine.py:378-379).

**OS6** - `Requirement.priority` is a `Literal["Must","Should","Could"]` with `priority_reason` (refine.py:109-110); `PRIORITIES` dict explains the scale (refine.py:27-31); `render` writes a `## Priority scale` section (refine.py:374-375) and per-requirement `Priority: **. <reason>` (refine.py:380). EXTRACT/REFINE preserve explicit source priority and explain inference (refine.py:46-47, 54-55, 60-61).

**OS7** - REFINE prompt mandates consistent terminology and 'shall' for required behavior while preserving existing vocabularies and conflicts (refine.py:53-55, 61-63); REVIEW prompt independently audits consistency, vocabulary, and contradictions (refine.py:67-71, 76-77); `validate_draft` flags duplicate normalized names (refine.py:360-362).

**OS8** - `load_documents` recursively reads every supported file under the input directory (refine.py:229-252); `validate_draft` reports unaccounted/invented/misused candidates (refine.py:351-359); REVIEW prompt instructs the reviewer to read the original chunk and add genuinely missing requirements, which `add_findings` incorporates as new candidates (refine.py:488-489) for the next pass.

**OS9** - `Discarded` schema requires `name`, `reason`, `candidate_ids` with min_length 1 (refine.py:114-117); `Draft.blacklist` (refine.py:125) holds them; `render` emits a `## Blacklist` section with name/reason/sources/candidates (refine.py:387-393); REFINE prompt requires every discarded conflicting/nonsensical/superseded candidate be recorded with a reason (refine.py:59-61).
