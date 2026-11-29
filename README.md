# FrontierWeave
**Dreamers at the Frontier of Imagination.**  
Founded by RPF · Built by Humanity

[简体中文](README.zh-CN.md) · [Manifesto](MANIFESTO.md) · [Phase One](docs/PHASE_ONE.md) · [Roadmap](docs/ROADMAP.md) · [Contribute](CONTRIBUTING.md)

[GitHub repository](https://github.com/NEYMAR946/frontierweave) · [Independent review and test evidence](docs/REVIEW_20261127.md)

**Two current directions:** open more rooms/spaces, and connect phone-led property ownership to generated interiors and different lived experiences. Begin with phone → unlock/buy property → open entrance → generated interior → save/revisit. Further systems remain an imagination horizon. See [2026-11-28 focus clarification](docs/FOCUS_20261128.md). This property integration is still planned; the published reference below demonstrates procedural rooms and a phone workshop loop.

FrontierWeave is an independent open-source initiative exploring the next decade of open-world experiences through AI, human creativity and collaboration.

**We see this as a key undertaking connecting humanity's inner world and the real world.** Our goal is to give imagination and choices a form people can experience and create together. The mission is ambitious; progress is reported through runnable results, not completion percentages.

## Run the reference experiments
Python 3.11+; no runtime package installation or commercial assets required.
```sh
python run.py verify --label my-first-run
python run.py demo --out evidence/local/my-demo
python run.py bench --out evidence/local/my-benchmark.json
python run.py serve --port 8769
```
Open http://127.0.0.1:8769 after starting the server. Stop with Ctrl+C. Use a new evidence label/output directory for each run. The local server binds only to loopback.

1. Approach the doorway for two continuous seconds. Generate a connected interior with original furniture boxes; leaving resets the dwell timer. Re-entry reuses the saved building.
2. Use the business phone app to buy a workshop, consume ore/energy to produce, sell goods and reopen the persistent world. Command IDs prevent duplicate debits.

Each entrance visit has its own timer. Leaving or hiding the page resets it; a heartbeat gap longer than one second starts a fresh wait. UI assets ship inside the Python package.

This is an early reference prototype, **not a complete 3D game**. The current generator is procedural; no AI inference has been run. The browser displays a 2D plan, and the CLI exports original 3D glTF geometry. Structural export tests are not a certified glTF conformance result.

## Modular boundaries
| Subproject | Boundary | Current evidence |
|---|---|---|
| AI-assisted interiors | building intent → validated layout | procedural reference + dwell/cache tests |
| Vehicles and machinery | typed sockets, parts, constraints | contract only |
| Industry and economy | atomic commands → resource/cash state | workshop production/sale tests |
| Phone applications | app registry → allowlisted commands | business app + local HTTP tests |
| Narrative and parallel worlds | proposed events → validated branches | contract only |
| World persistence | versioned state → durable reopen | SQLite reference + replay/concurrency tests |
| Compute and performance | budgeted jobs → cancellation/fallback | contract only; CPU microbenchmark available |
| Engine adapters | neutral layout/events → runtime scenes | glTF export; live engine adapters pending |

See [module contracts](modules/README.md), [architecture](docs/ARCHITECTURE.md), [evidence](evidence/README.md) and [known limitations](docs/STATUS.md).

## Collaborate

New: [verified MOD prior art and licence boundaries](docs/MOD_PRIOR_ART_20261129.md), [runnable MIT WFC experiment](experiments/wfc-interiors/README.md), and [third-party notices](THIRD_PARTY_NOTICES.md). Phone/property interaction has prior art in SPA II; our integrated generated-property experience remains in development.
Start in our [imagination space](docs/IMAGINATION_SPACE.md) or read the [open developer invitation](docs/drafts/DEVELOPER_INVITATION.md). Bring the experience you wish games offered, even if it reaches beyond our current two directions. [Share an idea](https://github.com/NEYMAR946/frontierweave/issues/new?template=imagination_idea.md).

We welcome code, systems design, original art, experiments, accessibility testing and ideas. We respect other projects and encourage collaboration rather than competition. You need not leave your existing project to contribute.

Use the bug and proposal templates, discuss significant interface changes through an RFC, and attach actual reproduction evidence. Founding-contributor recognition records real contributions and requires each person's consent. No invitations are sent automatically.

## Independence and licensing
Original project code is MIT licensed; see [LICENSE](LICENSE). No leaked code, unauthorised commercial-game assets or bypass tools are accepted. An open-source code license does not license third-party art, brands, datasets or model weights. Every new dependency and asset needs provenance and a license review.

No affiliation with or authorised adapter for any commercial game is claimed. Future integration requires a documented, permitted interface and separate review. See [source policy](docs/SOURCE_POLICY.md) and [reuse research](docs/REUSE_RESEARCH.md).

Working name selected by the developer from the founder's brief; bounded naming research is not trademark clearance. Repository publication and CI execution must be checked independently of local tests.
