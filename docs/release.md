# Release preparation

The intended first public release is `v1.0.0`. Use [Semantic Versioning](https://semver.org/) for release numbers and keep the user-facing changes in the [changelog](../CHANGELOG.md).

## Local validation

Run these commands from the repository root with Git, Python 3.12, and Node.js 22 or later. Use a Python virtual environment outside the checkout if you want to isolate the validation packages.

```sh
npx --yes markdownlint-cli@0.50.1 '**/*.md'
python -m pip install -r scripts/requirements.txt
python -X utf8 scripts/validate.py
```

The [CI workflow](../.github/workflows/quality.yml) runs the same commands on pull requests into `main` and pushes to `main` or `feat/**`. The tools check Markdown formatting, local link targets and Markdown heading anchors, official Agent Skills metadata, required resources, and alignment of source lists, topics, commands, evidence labels, and report sections. Fetching the tools requires network access. The checks use no secrets or API credentials.

Review translated research and scheduling instructions when either prompt changes. The automated checks cover the documented structure and shared terms. Host activation, live research and scheduled delivery require separate smoke tests. See the [installation guide](installation.md#smoke-test).

## Maintainer checklist

- [ ] Verify the [README](../README.md) and [installation guide](installation.md) links, including the vendor documentation.
- [ ] Run the local checks and confirm that skill structure and assets validate and that the [MIT license](../LICENSE) is preserved.
- [ ] Record the approved release date in the changelog in `YYYY-MM-DD` format before selecting the release commit.
- [ ] Confirm CI passed for the final revision of [PR #1](https://github.com/truthrive/weekly-seo-intelligence/pull/1), then merge it into `main` with maintainer approval.
- [ ] Confirm CI passed on the final `main` commit, then create and push the annotated `v1.0.0` tag from that commit with maintainer approval.
- [ ] Publish the GitHub Release for `v1.0.0` with maintainer approval and use the `1.0.0` changelog entry as its release notes.
