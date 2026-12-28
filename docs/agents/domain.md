# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase. This repo has a single context.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root: les mots du projet.
- **`docs/adr/`**: les décisions d'architecture qui touchent la zone à modifier.

If any of these files don't exist, **proceed silently**. They are created only when a term or a decision is actually settled.

`JOURNAL.md` reste le journal général des décisions, avec les raisons d'Emilie. Il ne remplace pas les ADR et n'est pas remplacé par eux.

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. If the concept isn't there yet, reconsider the word, or note the gap for `/domain-modeling`.

## Flag ADR conflicts

If your output contradicts an existing ADR, say so explicitly rather than silently overriding it.
