# Example: Registering a Reusable Custom Domain & Custom Journal/Conference Mode

**English** | [Chinese](README_ZH.md)

This example explicitly registers a reusable user-defined domain (`quantum-information-engineering`) and target journal (`prx-quantum`), automatically generating complete mode guidance Markdown files and wiring both into one-sentence auto-inference.

> Note: When you initialize a workspace with `ar_cli.py init --prompt "..."` for an unlisted domain or venue, EasyARIS also auto-scaffolds workspace-local custom templates automatically inside `<workspace>/.autoresearch/custom_registry/`. Use the commands below when you want to register reusable custom modes across multiple projects.

## Run in an Isolated Custom Directory (Zero Repo Mutation)

```bash
# 1. Register the custom domain + auto-generate its mode guide .md
python3 skills/autoresearch/scripts/ar_cli.py catalog \
  --custom-dir ./my_custom_modes \
  add-domain --from-json examples/custom_mode_example/custom_domain_spec.json

# 2. Register the custom journal under that domain + auto-generate its venue guide .md
python3 skills/autoresearch/scripts/ar_cli.py catalog \
  --custom-dir ./my_custom_modes \
  add-venue --from-json examples/custom_mode_example/custom_venue_spec.json

# 3. Verify single-sentence auto-inference recognizes your new custom mode immediately
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --custom-dir ./my_custom_modes \
  --prompt "Help me conduct research in the direction of quantum error correction targeting PRX Quantum"
```

Omit `--custom-dir` to install the custom mode directly into `skills/autoresearch/registry/custom/` for global reuse.
