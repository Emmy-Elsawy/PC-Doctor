# Project Overview

PC Doctor is a computer troubleshooting expert system. Users answer yes/no/unknown
questions about symptoms; the system matches their answers against diagnostic
rules and returns possible causes with explanations and recommended solutions.

## Implementations

- **Prolog** (`Prolog/`): SWI-Prolog. Primary implementation. Rules are stored as
  data facts; a custom inference engine performs the reasoning.
- **Python** (`Python/`): Python + Streamlit. Independent implementation of the
  same knowledge and an independent inference engine. Must not call Prolog.

## Non-negotiable principles

1. Same frozen knowledge specification for both implementations.
2. Equivalent results for equivalent inputs.
3. `yes`/`no`/`unknown` answer states; missing = unknown; unknown never satisfies
   a negative condition; negative conditions need explicit `no`.
4. Multiple diagnoses allowed; causes deduplicated with all rule IDs retained.
5. No confidence percentages or probabilities.
6. Diagnoses are possibilities, not confirmed failures.

See the team plan for the full specification. Do not modify
`docs/knowledge_spec.md` or `docs/test_cases.md` without team agreement.
