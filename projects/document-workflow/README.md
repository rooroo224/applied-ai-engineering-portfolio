# 05 · Document workflow — maintenance request triage

**AI-assisted standalone demonstration · Fictional documents and asset catalog.** This is not a research or employer system and does not access any real equipment, email or work-order platform.

Convert unstructured maintenance text into validated JSON, look up a fictional asset, and route the result for human review. The optional live mode uses an LLM for schema-constrained extraction and native function-call proposals. The default mock is deterministic and requires no API key or third-party packages.

## Architecture

```mermaid
flowchart LR
  A[Untrusted document] --> B[Mock or LLM extractor]
  B --> C[Schema and verbatim evidence checks]
  C --> D[Allowlisted tool proposal]
  D --> E[Read-only asset catalog]
  E --> F[Deterministic review policy]
  C -->|Invalid or missing| G[Human review]
  D -->|Rejected| G
```

The tool dispatcher permits exactly one lookup_asset call, using the validated asset identifier. It rejects extra arguments, unknown tools and identifier changes. The workflow never executes arbitrary code, sends email, creates orders or controls equipment. No model is trusted to make the final routing decision.

## Run offline

Python 3.10+; from this directory:

```bash
python run.py example.txt
python evaluate.py --out evaluation.json
python -m unittest discover -s tests -v
```

The example routes a fictional MOTOR-202 request mentioning sparks to urgent_review and returns the asset's maintenance team. All output is structured JSON, including source evidence and tool status.

## Optional live LLM

Set OPENAI_API_KEY securely in the environment and OPENAI_MODEL to a model available in your account that supports Chat Completions strict JSON schema and function calling. Use only fictional text; live mode transmits the document to OpenAI and can incur charges.

```bash
python run.py example.txt --live
```

The adapter uses the standard-library HTTP client, a fixed provider endpoint, a 30-second timeout, strict extraction schema, and native function-call proposals. Only the validated identifier is sent to the tool-planning stage. Provider failures or malformed responses yield human review; no raw exception body is printed by the workflow.

## Evaluation

Ten authored synthetic cases exercise routine and urgent routing, unknown and ambiguous assets, missing evidence, case normalization and instruction-like inputs. The evaluation reports exact matches and per-field accuracy for identifier, route and tool status. Unit tests also inject invalid schema, hallucinated evidence, unknown tools, changed identifiers, multiple calls and provider failure. Run the commands above or inspect GitHub Actions for actual results. Mock fixture accuracy is not LLM accuracy; live mode is not exercised by CI.

### Reference execution

[GitHub Actions offline evaluation, 3 December 2026](https://github.com/rooroo224/applied-ai-engineering-portfolio/actions/runs/47085140427/job/144179059682): all 8 workflow unit tests passed; the mock matched all expected fields on 10/10 authored fixtures. This is a small implementation regression suite, not a held-out language-model benchmark.

## Boundaries

This is an illustrative, local workflow, not an industrial safety system. The mock expects labeled Issue: lines. Evidence substring checks do not prove semantic correctness; prompt injection can still influence extraction or routing. The urgency keyword policy does not understand negation or context. All outcomes require human review. No document persistence, authentication, rate limiting or production audit store is included. Real deployment would require independent adversarial evaluation, privacy review and richer semantic validation.
