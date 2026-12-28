# Contributing to AI-PEP

Thank you for helping improve AI-PEP. Developers, product owners, architects and engineering teams are welcome to contribute practical experience, suggestions, fixes and well-scoped enhancements.

## Ways to contribute

- Open a GitHub issue describing a workflow gap, documentation problem or reproducible defect.
- Suggest a context-efficient engineering practice, control, template or skill improvement.
- Share a sanitized example from your own product workflow, with permission to share it.
- Submit a focused pull request addressing an agreed issue. For substantial changes, discuss the proposed approach first.

## Contribution principles

Preserve the framework's technology- and AI-tool-agnostic design, independence from product repositories, progressive context loading and production-focused controls. Prefer simple, reusable improvements over more process or duplicated instructions. Do not weaken security, privacy or verification requirements for convenience.

## Pull request checklist

1. Describe the problem, proposed change, affected skills/standards/templates and practical benefit.
2. Keep changes scoped, documentation concise, and existing control IDs stable where possible. Update relevant references and tests.
3. Do not include credentials, customer data, private project material or unauthorized third-party assets.
4. Run the local tests and review any changed framework files. When changes affect the integrity inventory, regenerate it with the maintainer helper and run validation:
   ```bash
   python3 tools/build_lock.py
   python3 tools/ai_pep.py validate
   python3 -m unittest discover -s tests -v
   ```
5. For routing or instruction changes, [check context budgets](#benchmarking). Preserve all applicable rules and human decisions.
6. Include actual verification results and any trade-offs in the pull request. The maintainer reviews changes and handles official release versioning.

The suite uses the [sample catalog](tests/fixtures/catalog/) to exercise all eight gates and test a local release package without deploying it.

## Benchmarking

Run `python3 tools/benchmark.py --check` for the same offline UTF-8 byte checks as the test suite. For exact `o200k_base` token counts, run these commands from AI-PEP on macOS or Linux. Installation and the first vocabulary download require network access.

```bash
env_dir=$(mktemp -d)
python3 -m venv "$env_dir"
"$env_dir/bin/python" -m pip install tiktoken==0.14.0
"$env_dir/bin/python" tools/benchmark.py --tokens --check
AI_PEP_TEST_TOKENS=1 "$env_dir/bin/python" -m unittest discover -s tests
```

The [benchmark](tools/benchmark.py) uses temporary synthetic projects. For the README comparison, sum the three blocked rows by column and compare deferred output with full compact output. Ready rows measure references, inline checks and inline checks plus starter instructions and selected skills. These counts exclude application code and conversation history.

Use `--json-only` instead of `--check` for older checkouts without smart mode. Investigate any regression before changing the limits in the script.

## Security and licensing

Security-sensitive reports follow [SECURITY.md](SECURITY.md). Contributions are made under the repository's [MIT License](LICENSE). Submit only material you have authority to contribute.

Thank you for contributing to a more practical, secure and efficient AI-assisted engineering workflow.

— Kashif Hussain, project creator and maintainer
