# Shared experiments / 共同实验
Bring a small original experiment through a PR. Discuss interface changes through an RFC first.
欢迎通过 PR 提交小型原创实验；涉及接口变化时先用 RFC 讨论。

Use a separate named folder under experiments/ when implementation is ready. Document:
准备实现时，在 experiments/ 下使用独立命名的目录，说明：

- Desired player experience and relation to the current focus / 玩家体验与当前主线的关系。
- Reproduction command, runtime/version and dependencies / 复现命令、运行环境、依赖。
- Source and license for code, assets and models / 代码、素材和模型的来源及许可。
- Actual output/log/demo plus limitations / 实际结果、日志或演示，以及局限。
- How to remove the experiment without breaking other modules / 如何独立移除且不影响其他模块。

Keep local saves, credentials and private data out of commits. An experiment does not become a supported feature until reviewed against explicit acceptance conditions.
不要提交私人存档、凭据或隐私数据。实验经明确验收与审阅后，才可能成为支持的功能。

[Imagination space / 想象空间](../docs/IMAGINATION_SPACE.zh-CN.md)
