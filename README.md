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
