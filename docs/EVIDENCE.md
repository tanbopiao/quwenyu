# EVIDENCE · 声称即对账

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 稳态判定体：任凭指标万流涌动，域内只认一条判据——落在带内即稳，越带即漂；漂则给趋稳动作，不给结论。 | README 审读 | 阅读 README.md 开头定位节 | 定位与仓库内容一致 |
| 可经 `python` 运行 | 命令实测 | `python -c "from quwenyu.core import assess; assess(metrics, band)"` | 命令可跑通，输出与 README 一致 |

## 证据待补

本仓为存量仓，产品能力的逐项对账表待补；当前以 README 为权威说明，未在此编造数值。

## 一键复现

```bash
python -c "from quwenyu.core import assess; assess(metrics, band)"

```

## 回链

维护者站点与成果总册：[huodouai.com](https://huodouai.com)
