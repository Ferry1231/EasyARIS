# Example: Adding a Custom Domain & Custom Journal/Conference Mode

This example registers a new user-defined domain (`quantum-information-engineering`) and a target journal (`prx-quantum`), automatically generating complete mode guidance Markdown files and wiring both into one-sentence auto-inference.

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
  --prompt "帮我在量子纠错方向，完成一项面向 PRX Quantum 的研究"
```

Omit `--custom-dir` to install the custom mode directly into `skills/autoresearch/registry/custom/` for global reuse.
