# Prior art and mod provenance / 已有成果与 MOD 溯源

Reviewed 2026-11-29. This is a primary-source review, not a GTA runtime test.
核对日期：2026-11-29。以下是原作者资料核对，尚未在 GTA 中实测。

## Video attribution / 视频归属

The two Founder-supplied short-video screenshots advertise large GTA mod compilations. They contain no source manifest or unique video identifier. Neither compilation has been attributed to an original mod yet. Similar functionality does not establish that a listed mod appears in either video. Exact share URLs and the integrators' component lists are still required.

两张截图展示的是整合包广告。截图没有唯一视频编号和原始 MOD 清单，目前不能确认用了以下任何一个项目，也不能把整合者认作原作者。“所有建筑”“70%房屋”“两万个 MOD”“额外城市”等说法均未获本项目验证。

## Verified source findings / 原始来源

| Project / original author | Documented capability / 已有能力 | Reuse decision / 复用判断 |
| --- | --- | --- |
| [Open All Interiors — NewTheft / TaazR](https://www.gta5-mods.com/scripts/open-all-interiors) | Opens pre-existing game interiors; old page has a compatibility warning. 加载现存室内，页面有旧版兼容性警告。 | Reference only: no verified source licence. 仅研究，不导入。 |
| [Enable All Interiors — HKH191](https://www.gta5-mods.com/scripts/enable-all-interiors-wip) | Existing interior activation and map compatibility. 已有室内开放和地图兼容。 | No verified source licence; no universal coverage claim. 未确认源码许可或全部建筑覆盖。 |
| [SPA II — ImNotMentaL](https://www.imnotmental.com/mods/gta-five-apartment-garage-spa-ii), [source — qiangqiang101](https://github.com/qiangqiang101/SPA-II) | Apartment ownership, phone property-management contacts, garages and mechanic delivery. 房产购买、手机房产联系人、车库存车及车辆送达。 Uses existing interiors. | No licence found in the reviewed source tree; permission needed before copying. 源码可见不等于允许复用，需作者明确授权。 |
| [iFruitAddon2 — Bob74](https://github.com/Bob74/iFruitAddon2), [MIT licence](https://github.com/Bob74/iFruitAddon2/blob/master/LICENSE) | GTA phone contacts and presentation controls; upstream credits CamxxCore. GTA 手机联系人及展示控制。 | MIT code candidate for a future GTA adapter; ScriptHookVDotNet/GTA dependencies remain. Not imported. 未来适配候选，未导入。 |
| [WorldTravelTeam / ASI](https://github.com/WorldTravelTeam/ASI) | World-travel scripts and compatibility patches for LCPP. Liberty City 项目的切换脚本与补丁。 | GPL-3.0 code, pinned review commit `4a0bd0d6359cf455a02ac237b6e815d441064cb2`. No permission for commercial maps/assets follows. Not imported. |
| [Kevin Chapelier / wavefunctioncollapse](https://github.com/kchapelier/wavefunctioncollapse), [MIT licence](https://github.com/kchapelier/wavefunctioncollapse/blob/f1374ee2c04d197afe6d01652f87663a68cbf6a5/LICENSE) | Portable pattern-based procedural generation, ported from mxgmn. 通用图案约束生成。 | Actually reused in an [isolated experiment](../experiments/wfc-interiors/README.md), with original sample data and retained notices. 已实际运行；不声称是视频里的 MOD。 |

SPA II is concrete prior art for phone-to-property interaction. FrontierWeave must credit this, rather than describe property purchase through a phone as an unprecedented invention.
SPA II 说明手机与房产联动已有成果，我们应尊重并注明。加载已有室内、制作新城市和运行时生成新空间是不同能力，不能用一个能力代替另一个能力的证据。

## What the experiment proves / 本次实际证据

The new experiment vendors three MIT JavaScript source files at one pinned revision, with no runtime packages or third-party art. It creates 2D floor/pillar arrangements and rejects disconnected walkable areas. See the [100-seed raw run](../evidence/WFC_INTERIORS_20261129.json): 95 accepted, 5 rejected, 0 contradictions, 91 distinct accepted layouts; all 100 deterministic replay checks passed. Local CPU timing is recorded per seed.

独立实验的真实结果为：100 个种子，95 个通过连通性检查，5 个被拒绝，91 个不同的通过布局。拒绝结果原样保留，不修成成功，不隐藏重试。它尚不证明语义完整的住宅、多房间关系、家具、AI 推理、GTA 接入或显卡性能。空地布局也是可能输出，不能把图案变化称为完整室内设计。

## Collaboration and integration / 协作与接入

We seek original authors' advice and explicit permission where needed. We do not request leaked code, assets, keys or removed downloads. An invitation is not acceptance or partnership. Original GTA6-related contributors remain a priority, through their self-published contact channels. No project is described as unlawful or legally cleared based on a shutdown headline.

优先邀请原作者和 GTA6 相关原始贡献者，通过他们公开指定的渠道联系；记录发送与回复，避免重复。对“被叫停”原因只引用可核实来源，不把移除、作者停止、DMCA、诉讼混为一谈。不索取泄露代码、游戏资源或密钥。

The independent product acceptance path remains: phone purchase/unlock -> ownership saved -> approach the property -> generated interior consistent with ownership -> revisit the same space. Goods ordering/delivery follows. These integrated steps remain open until an actual end-to-end run demonstrates them.

独立产品主线仍是：手机购买／解锁房产 → 保存所有权 → 到门口进入 → 生成与房产一致的室内 → 再次访问保持一致；再连接商品订购与配送。完整闭环仍待开发验收。
