---
name: harness-docs-kb
description: >
  Retrieve and explain Harness capabilities from this repository's complete
  documentation corpus. Use for Harness CI/CD, CD, AI, security, platform,
  governance, APIs, and related documentation questions.
---

# Harness Docs KB

The repository's complete `docs/` tree is the knowledge base. `INDEX.md` and `graph.json` are navigation/link metadata, not replacements for source pages. Use this skill whenever giving repository-grounded Harness guidance.

## Retrieval workflow

1. **Find candidates** in `INDEX.md` or by filename/full-text search in `docs/`. Search source text first; title/frontmatter alone is not sufficient.
2. **Read the actual page(s)** from `docs/`. Prefer multiple directly relevant pages over a broad ungrounded summary. Follow in/out links from `graph.json` for prerequisites, related concepts, and navigation context.
3. **Cross-check freshness/scope** within the corpus, especially release notes and product-specific pages. Do not merge behavior from distinct Harness products without noting the product boundary.
4. **Answer with source paths** (and links/headings where available). Distinguish documented facts from inference and mention when the corpus is incomplete.
5. **Report gaps honestly**: 2,789/8,061 graph nodes have `chars_text: 0` in the baseline and 1,273 nodes are isolated. Check the actual page before treating either statistic as absence of documentation.

## Useful commands

From repository root:

```bash
# Find exact terms across the corpus
rg -n -i 'deployment strategy|pipeline stage' docs

# Find pages/titles by path
rg -n 'continuous-integration|continuous-delivery' INDEX.md

# Inspect graph metadata for a page and its neighbors
python3 - <<'PY'
import json
page = 'continuous-integration.md'
graph = json.load(open('graph.json', encoding='utf-8'))
node = next((n for n in graph['nodes'] if n['path'] == page), None)
print(json.dumps(node, indent=2) if node else f'Not indexed: {page}')
PY
```

Use `.agents/skills/harness-docs-kb/references/corpus-map.md` for top-level product areas and baseline coverage. The Claude Code copy is at `.claude/skills/harness-docs-kb/references/corpus-map.md`.

## Rules

- `docs/` is authoritative. Never edit, omit, or replace source pages as part of answering a question.
- Follow source paths from `INDEX.md` and the graph; paths in the graph omit the leading `docs/`.
- A page with frontmatter only, a zero text count, an isolated node, or an absent graph link may still be meaningful. Inspect the markdown and neighboring pages.
- Do not invent product behavior, flags, UI labels, or compatibility claims. Cite the specific file path; quote only as much as needed.
- If corpus files conflict, cite both and identify the conflict rather than silently choosing one.
- The AST model in `.planning/reference/AST.md` governs project architecture; it is not a source of Harness product facts.
