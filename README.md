# Distributed Estimation Terminology

面向分布式状态估计、事件触发通信、网络化估计、安全估计与隐私保护估计的中英学术术语库。

## v3 公开版

- [Markdown 全表](data/distributed-estimation-terminology-v3.md) 与 [Excel 工作簿](data/distributed-estimation-terminology-v3.xlsx) 收录 269 条术语、98 条搭配、105 条七语步句式、44 条通用反直译规则和 18 组易混辨析。
- [句式库](data/phrasebank-v3.md) · [写后规则](data/anti-calque-rules-v3.json) · [结构化数据](data/ssot_public/)
- v2 兼容归档保留原链接，作者信息已匿名化。[Markdown](data/distributed-estimation-terminology-v2.md) · [Excel](data/distributed-estimation-terminology-v2.xlsx)

## 快速使用

`data/ssot_public` 提供通用术语、搭配、句式、规则与辨析。辨析按关联术语筛选。
reviewed 表示待补证。approved 表示通过词形或句式锚点核验，译文与变体仍需结合语境。方括号表示待填内容。

使用 Python 3 在本目录运行

```sh
python scripts/query_terms.py --profile IEEE --move abstract --keywords "UKF,privacy-preserving" --max-tokens 600
python scripts/query_terms.py --profile AAS --move proof --draft section.tex --format json
python scripts/qa_manuscript.py --input paper.docx --profile global --format compact
python scripts/query_terms.py --compare-profiles AAS CIE
python scripts/qa_manuscript.py --input paper.md --section "L100-L220"
python scripts/qa_manuscript.py --input paper.tex --diff-lines "5,12-16"
```

仅需 Python 3.10+ 标准库。请保留目录结构。global、CTA、AAS、CIE、IEEE 为写作偏好，非期刊官方要求。公开版只检查通用规则。
支持 UTF-8 的 md、txt、tex 和 DOCX 正文、题注与表格。跳过 Word 公式，遇独立参考文献标题停止。按语言筛选规则和变体，缩写跨语言检查。
卡片预算为估算值。语步可选 abstract、intro、model、theorem、proof、simulation、discussion。
检查结果仅提示复核，不能自动判定数学含义或修改原稿。
