# Contributing / 参与贡献
Welcome: code, research, original art, systems design, accessibility, translation and reproducible feedback.
欢迎不同语言、经验与专业的同行，不要求放弃原有项目。

1. Read the manifesto, source policy and module contract. Pick one small observable result.
2. Open a proposal for changed public interfaces, new dependencies, model services or game adapters; use docs/rfcs/0000-template.md.
3. Write a test showing the missing behavior, implement it and run the entire suite: `python run.py verify --label your-new-label`.
4. Attach command, environment, seed, observed result and limitations. Never replace evidence with a percentage or an AI-generated assertion.
5. Submit a focused PR. A maintainer checks behavior, licensing/provenance, security and interface compatibility before merging.

Use a fresh local DB for experiments. Never include personal saves, credentials, private conversations or identifiable player data. Do not publish public benchmarks containing a machine's serial numbers or account details.

## Rights / 权利声明
By contributing, you confirm you have the right to submit your work under the project license. Add a provenance record for every new asset/dependency: source URL, author, version or hash, license, redistribution conditions and modifications. This declaration does not replace maintainer review.
Sign off commits with `git commit -s` only using a public identity/email you choose; do not expose a private email for process compliance. No blanket contributor-rights transfer is requested.

## Tests / 测试
Core tests use Python standard library. New logic requires behavior tests, not tests of human prose. Include negative cases, atomic rollback, persistence/reopen and bounded work where relevant. Note any test that was not run.

Review language and tooling decisions are provisional and may evolve with evidence. Respect others' projects and time; do not contact people repeatedly or list them as supporters without consent.
