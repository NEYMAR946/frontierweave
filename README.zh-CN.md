# FrontierWeave
**和想象力边缘同在的筑梦者。**  
Founded by RPF · Built by Humanity

[English](README.md) · [完整宣言](MANIFESTO.zh-CN.md) · [第一期愿景](docs/PHASE_ONE.zh-CN.md) · [路线图](docs/ROADMAP.md) · [参与贡献](CONTRIBUTING.md)

[GitHub 开源仓库](https://github.com/NEYMAR946/frontierweave) · [独立审阅与测试证据](docs/REVIEW_20261127.md)

**当前两条主线：** 打开更多房间与空间；通过游戏内手机解锁、购买并构筑房产，与生成室内联动，实际享受拥有的空间与不同人生。第一段相连体验从“手机找房 → 解锁/购买 → 开门 → 生成室内 → 保存重访”开始。其余设想先保留为想象空间。详见[2026-11-28 重点澄清](docs/FOCUS_20261128.zh-CN.md)。这段房产联动仍待实现；下方已发布原型是程序化房间与手机工坊参考流程。

FrontierWeave（Frontier + Weave，交织生长的世界边界）是一项独立开源事业：结合人工智能、开源技术与全球创造者的智慧，探索未来十年的开放世界体验。

**这是一项连接人类精神世界与现实世界的关键事业。** 我们希望让人的想象与选择，成为能够被共同体验、持续演进的世界。愿景不替代验证，进展以真实运行、测试日志与演示为依据。

## 立即运行
需要 Python 3.11+；无需安装运行时依赖、下载模型或提供商业游戏资产。
```sh
python run.py verify --label my-first-run
python run.py demo --out evidence/local/my-demo
python run.py bench --out evidence/local/my-benchmark.json
python run.py serve --port 8769
```
启动后打开 http://127.0.0.1:8769 。按 Ctrl+C 停止。每轮验证使用新的日志标签或输出目录。

第一条循环：在入口连续停留两秒，生成房间、走廊、门与原创家具；离开会重置等待，重复进入复用存档。第二条循环：通过手机产业应用购买工坊、消耗原料生产、销售产品，再重新读取存档；重复命令不会重复扣款。

每次进入独立计时。离开、隐藏页面或超过一秒未收到停留状态，都会重新开始等待。网页资源随 Python 包一起分发。

**当前是程序化基线，不是已经接入 AI 推理的完整 3D 游戏。** 网页显示平面图，CLI 可输出原创 3D glTF 几何。AI 规划、实际引擎导航、车辆、叙事、GPU 调度仍有明确的后续验收。

## 八个独立方向
[模块契约](modules/README.md)分别定义室内、车辆机械、产业经济、手机应用、动态叙事、世界存档、算力调度、跨引擎适配。共享的是版本化数据与接口，而不是互相依赖的完整游戏实现。

优先采用成熟开源引擎、图形接口和生成技术，先调查再引入。Godot 为首个计划适配对象；当前只有 glTF 交换层，不能宣称已跨引擎运行。详见[架构](docs/ARCHITECTURE.md)、[研究](docs/REUSE_RESEARCH.md)、[测试证据](evidence/README.md)。

## 一起建设

新增：[原始 MOD 成果与许可核对](docs/MOD_PRIOR_ART_20261129.md)、[已实际运行的 MIT WFC 实验](experiments/wfc-interiors/README.md)及[第三方声明](THIRD_PARTY_NOTICES.md)。SPA II 已有手机与房产联动；我们自己的生成式房产完整体验仍在开发中。
欢迎进入[想象空间](docs/IMAGINATION_SPACE.zh-CN.md)，阅读[公开开发者邀请](docs/drafts/DEVELOPER_INVITATION.zh-CN.md)，或[留下一个点子](https://github.com/NEYMAR946/frontierweave/issues/new?template=imagination_idea.md)。你希望游戏里出现的体验，即使超出当前两条主线，也可以在这里共同思考、做小实验。

尊重同行，鼓励协作。贡献不只包括代码，也包括设计、原创素材、实验、可访问性测试与反馈。不要求任何人放弃原有项目。重大功能先提 RFC；创始贡献者名录仅记录真实贡献，并征得本人同意。

邀请函先准备、后审核；不自动发送私信，不把候选人写成已加入成员。个人私聊和内部联络档案不进入公开仓库。

## 独立性与许可
原创代码采用 MIT 许可证。禁止未经授权的泄露代码、商业游戏资产及绕过保护的工具；代码开源不代表素材、品牌、数据集与模型权重一并获准使用。所有新增依赖与素材须留下来源与许可证依据。

项目不依赖某一款游戏的 MOD，也不声称已获任何商业游戏授权。未来通过合法接口适配时单独核验范围。

本机识别到 5800X、RX580 2048SP、64GB；6700XT12GB 为待验目标，不得混写测试结果。详见[硬件方案](docs/HARDWARE_TEST_PLAN.md)及[当前状态](docs/STATUS.md)。
