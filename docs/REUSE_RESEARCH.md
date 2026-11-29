# Reuse research / 可复用技术

2026-11-29 update: [original MOD capability/licence review](MOD_PRIOR_ART_20261129.md) and [actually run MIT WFC experiment](../experiments/wfc-interiors/README.md). The table below is the earlier candidate review; actual adoption is scoped to the new experiment.
Reviewed primary sources 2026-11-25. None of these projects is a project partner, dependency or tested integration merely by being listed.
| Candidate | Verified source | Intended reuse / review boundary |
|---|---|---|
| Godot | [official license](https://godotengine.org/license/) | MIT engine, planned first 3D runtime; redistribute required notices; asset licenses remain separate |
| WaveFunctionCollapse | [upstream license](https://github.com/mxgmn/WaveFunctionCollapse/blob/master/LICENSE) | MIT implementation candidate for constrained room/tiling variation; upstream explicitly excludes samples/tiles from its software license |
| wgpu | [upstream](https://github.com/gfx-rs/wgpu), [MIT](https://github.com/gfx-rs/wgpu/blob/trunk/LICENSE.MIT), [Apache](https://github.com/gfx-rs/wgpu/blob/trunk/LICENSE.APACHE) | cross-platform rendering abstraction; mature alternative to a custom graphics backend; future Rust adapter candidate |
| glTF | [Khronos registry](https://registry.khronos.org/glTF/), [format overview](https://www.khronos.org/gltf/) | open 3D interchange; current exporter uses embedded original geometry; imported asset rights remain separate |
| Vulkan | [Khronos](https://www.vulkan.org/) | open cross-platform graphics/compute API; API openness does not certify this GPU/driver or license a whole SDK |
| llama.cpp | [upstream](https://github.com/ggml-org/llama.cpp) | optional local inference research; not installed; inspect exact build/backend/device support and each model's separate license before adoption |

The first corridor-based reference is intentionally small, not a replacement engine or a new WFC implementation. Adopt a mature engine for scene loading, rendering, collision and navigation; use constrained generation libraries where their capability fits.
For Direct3D/DirectML, Unity, Unreal and other platforms, perform exact SDK/EULA and redistribution review before choosing an adapter. No compatibility or open-source classification is asserted here.
No code or assets from a leaked commercial-game project have been downloaded, incorporated or executed. Links mentioned in private source discussions are not automatically approved dependencies.
Each actual adoption needs: exact commit/version, license text/hash, transitive inventory, asset manifest, security review, measured benefit and rollback. A candidate link is not adoption.
