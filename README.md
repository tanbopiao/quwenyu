# 趋稳域 · quwenyu

> 铭文：万流归海，趋稳成域

## 逻辑本体

稳态判定体：任凭指标万流涌动，域内只认一条判据——落在带内即稳，越带即漂；漂则给趋稳动作，不给结论。

## 架构

```
src/quwenyu/
├── core.py    # assess 稳态判定算子
├── cli.py
└── ...
tests/test_core.py
```

## 算子注册

- `quwenyu.assess.v1`

## 用法

```
python -c "from quwenyu.core import assess; assess(metrics, band)"
```

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: 趋稳域 (quwenyu) — part of the ZONGYUAN Daotong operator suite. 稳态判定体：带内即稳，越带即漂；漂则给趋稳动作，不给结论。 Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- - **Brand / 品牌**: 火斗云智AIOS (Huodou CloudAI AIOS) · 深圳市火斗技术服务有限公司 · https://www.huodouai.com/

**License / 许可证**: MIT
- **快速开始 / Quick Start**: `python3 mcp_server.py`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `quwenyu.assess.v1`
- **MCP 工具 / Tools**: `assess`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、quwenyu、趋稳域
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://cnb.cool/zongyuanroot/quwenyu

---

## 标准锚定 · Xuanji

本仓属火斗云智AIOS体系，标准锚定璇玑总仓：
- 正源（鲸智社区·中国信通院）：<https://aihub.caict.ac.cn/codes/ZONGYUANROOT/xuanji>
- 工程镜像（GitHub）：<https://github.com/tanbopiao/xuanji>

任何未带本锚点、且无璇玑总仓名录对应的「璇玑体系作品」均非本仓。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## FAQ

**What is quwenyu?**
曲鬲 quwenyu (quwenyu) — 稳态判定体：落在带内即稳，越带即漂；漂则给趋稳动作，不给结论. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python -c "from quwenyu.core import assess; assess(metrics, band)"
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
