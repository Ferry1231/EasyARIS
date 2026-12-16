# Examples

Clean, practical examples showing how to use `autoresearch-skill` with a single sentence across all four research entry granularities (`domain-driven`, `direction-driven`, `topic-driven`, `idea-driven`), all three oversight modes, all four progression strategies, and custom domain/venue extensions.

| Example | What It Demonstrates |
| :--- | :--- |
| [quickstart_prompts.md](quickstart_prompts.md) | Real one-sentence prompts spanning `Domain -> Direction -> Topic -> Idea`, showing what the router infers automatically and how each mode behaves. |
| [custom_mode_example/](custom_mode_example/README.md) | Registering a user-defined custom domain (`quantum-information-engineering`) and custom journal (`prx-quantum`) with auto-generated mode guidance `.md` files. |

> Automated regression fixtures (`replay_negative_gate`, `replay_stale_claim`, and `smoke_math_project`) live under [tests/fixtures/](../tests/fixtures/) where they are exercised by `pytest` / `unittest`.
