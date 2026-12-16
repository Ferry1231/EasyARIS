# Examples

**English** | [Chinese](README_ZH.md)

Clean, practical examples showing how to use EasyARIS (`autoresearch-skill`) with a single sentence across all four research entry granularities (`domain-driven`, `direction-driven`, `topic-driven`, `idea-driven`), all three oversight modes, all four progression strategies, automatic out-of-catalog domain onboarding, and explicit custom mode registration.

| Example | What It Demonstrates |
| :--- | :--- |
| [quickstart_prompts.md](quickstart_prompts.md) | Real English one-sentence prompts spanning `Domain -> Direction -> Topic -> Idea` plus automatic out-of-catalog custom domain/venue onboarding. |
| [custom_mode_example/](custom_mode_example/README.md) | Explicitly registering a reusable custom domain (`quantum-information-engineering`) and custom journal (`prx-quantum`) with auto-generated mode guidance `.md` files. |

> Automated regression fixtures (`replay_negative_gate`, `replay_stale_claim`, and `smoke_math_project`) live under [tests/fixtures/](../tests/fixtures/) where they are exercised by `pytest` / `unittest`.
