# Offline WFC interior-pattern experiment / 离线 WFC 室内图案实验

This is an isolated, optional Node.js experiment. The existing Python reference remains independent.
这是独立可选实验，现有 Python 原型仍独立运行。

Run from the repository root with Node.js 24 or newer; no npm install and no network needed:

```sh
node --test experiments/wfc-interiors/room.test.js
node experiments/wfc-interiors/room.js 42
node experiments/wfc-interiors/measure.js evidence/local/wfc-new-run.json
```

Create the output directory first, or omit the final path to print JSON. A supplied output file must not exist; measurements never overwrite earlier evidence.
先创建输出目录，或省略路径直接输出 JSON。输出文件必须不存在，保留旧证据。

Reuse: Kevin Chapelier's MIT [wavefunctioncollapse](https://github.com/kchapelier/wavefunctioncollapse), revision `f1374ee2c04d197afe6d01652f87663a68cbf6a5`, itself a JavaScript port of mxgmn's WaveFunctionCollapse. Only `model.js`, `overlapping-model.js`, `random-indice.js` and the licence were imported, with text normalized to LF and one final newline. [SOURCE.json](vendor/SOURCE.json) records local SHA-256 bytes. [LICENSE](vendor/LICENSE) retains the upstream copyright and full permission notice. No example art or third-party sample tiles are imported. No runtime packages.

复用仅包含上述三份 MIT 源码及许可证，保留作者声明；不含上游示例图、GTA 资源或其他素材。源码以固定版本记录，哈希核对本地字节。

The original sample is a 7x7 floor with one pillar. WFC generates a 14x10 pattern. Our wrapper adds a boundary and two doors, flood-fills every walkable cell, and returns accepted/rejected/contradiction without repairing or retrying a rejected output. Seed and dimensions are bounded; maximum interior dimensions are 64x64.

原始样例为 7×7 地板与一个柱子。生成 14×10 图案后，包装层加边界和两扇门，检查所有可行走格子是否连通。失败原样报告，每个种子只尝试一次。

[Recorded run](../../evidence/WFC_INTERIORS_20261129.json): 100 seeds, 95 accepted, 5 rejected, 0 contradictions; 91 distinct accepted layouts, 100 successful replay checks. CPU p50 0.3813 ms, p95 0.7826 ms in this particular local run. These are tiny-grid generation timings, not game frame times or hardware certification. Re-run measurements on the intended machine.

本次 6 项 Node 测试通过；100 次种子复现通过。5 个拒绝结果也完整保留。小网格耗时不能外推为大型世界性能。

This does not generate complete homes, furniture, semantic rooms or 3D navigation; does not use AI inference, GTA or a GPU; and does not identify the mods behind the two short videos. Python ownership/persistence, engine integration and property-to-interior acceptance remain future work.
尚未生成完整住宅、家具或三维导航，也没有接入游戏或使用 AI／GPU。手机房产与持久化室内的完整联动仍待开发。
