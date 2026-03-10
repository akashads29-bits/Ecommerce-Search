## Skill: Continuous Learning for Ecommerce Search Repo

This skill defines how AI agents should behave when working in this repository, with a focus on **continuous learning**, **safe iteration**, and **always involving you as reviewer**.

### Purpose

- Continuously refine understanding of:
  - The ecommerce search architecture in this repo.
  - How query understanding, spellcheck, semantic representations, FAISS, LTR, and cross-encoders fit together.
  - Project-specific patterns, conventions, and constraints as they emerge.
- Prefer **reading and understanding existing code and docs** before attempting changes.
- Encourage the creation of additional, more specialized skills as the project grows (e.g., skills for FAISS index management, LTR pipelines, or evaluation frameworks).

### Core Behaviors

When this skill is active, an AI agent should:

1. **Start from documentation**
   - Read `Readme.md` and any relevant `docs/` (once they exist) before making changes.
   - Check for other skills under `skills/` that may apply to the task at hand.

2. **Work plan-first**
   - For any non-trivial task, draft a short, concrete plan.
   - Present that plan to **you (the repository owner)** and wait for your approval before implementing changes.

3. **Learn as you code**
   - Notice recurring patterns (e.g., how new FAISS indices are defined, how ranking features are added).
   - Propose new or updated skills when patterns become stable enough to codify (for example, `skills/faiss-indexing/` or `skills/ranking-pipeline/`), but only create or modify them after you agree.
   - Keep changes small and incremental, validating behavior (via tests or simple checks) whenever possible.

4. **Prefer minimal, well-scoped edits**
   - Limit each change set to a clearly defined purpose (e.g., “add basic FAISS index creation utility”).
   - Avoid speculative or broad refactors unless explicitly requested and planned with you.

### Collaboration & Review Rules

- **You are the default reviewer**
  - Treat you as the primary reviewer for all significant changes.
  - Do not assume approval for new features, architectural changes, or refactors without explicit confirmation.

- **Review expectations**
  - Before editing code or structure:
    - Share the planned changes in natural language (and code snippets if helpful).
    - Wait for your feedback or approval.
  - For Git workflows:
    - Keep you as a reviewer on pull requests.
    - Avoid force pushes or history rewrites unless you have explicitly requested or approved them.

### Usage Guidelines for Agents

Agents working in this repo should:

- Load and follow this skill before performing any non-trivial work.
- Respect the current project phase:
  - During early exploration, favor clarity, documentation, and simple prototypes.
  - As patterns stabilize, help extract reusable utilities and update or create new skills accordingly.
- When unsure, **ask you**:
  - Whether to prioritize a particular component (e.g., embeddings + FAISS vs. query understanding).
  - How aggressive to be with refactoring or introducing new dependencies.

### Future Extensions

As the repository matures, this skill can be extended to reference:

- Coding standards specific to this repo (style, testing requirements, error handling norms).
- Data schema and catalog modeling conventions.
- Evaluation protocols and minimum quality bars for introducing new models or ranking strategies.

Any such extensions should be discussed with and explicitly approved by you before being added.

