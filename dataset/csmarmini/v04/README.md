# FinEco 线性回归作业数据

本目录提供 HW03 使用的 CSMAR 课堂 v04。文件名为 `csmarmini.csv`。一行是一个证券年度，主键为 `stkcd + year`。文件覆盖 2010–2025 年，共 36,494 行、29 列和 3,088 个证券。HW03 使用 2024 年横截面。

| 文件 | 用途 |
|---|---|
| [`csmarmini.md`](csmarmini.md) | 样本范围、字段含义、计量单位、已做的数据处理 |
| [`csmarmini-dictionary.csv`](csmarmini-dictionary.csv) | 字段、来源表、公式及变量类型 |
| [`csmarmini.schema.json`](csmarmini.schema.json) | 可供程序读取的数据类型、类别和处理口径 |
| [`csmarmini-winsorlimits.csv`](csmarmini-winsorlimits.csv) | 已应用的缩尾阈值 |
| [`SOURCE-README.md`](SOURCE-README.md) | dsed-book 原有的 v04 版本、校验值及授权记录 |
| [`csmarmini.csv`](csmarmini.csv) | HW03 使用的固定输入，约 14.46 MB |

CSV、说明和字典保真复制自相邻 `dsed-book` 项目的 `dataset/csmar/classroom/v04/`。说明引用的 schema 与缩尾表取自上游 `dsed-data/datasets/csmar/teaching/`，已按上游清单核对；两处源 CSV 与本地副本的 SHA-256 一致。

```text
9d8c5b19b9f364620f3bffec9becd86a4fbdb0ea1d8979b0c05f0be481ac9957
```

把 [CSV 原文件](https://raw.githubusercontent.com/lianxhcn/FinEco/main/dataset/csmarmini/v04/csmarmini.csv)保存到个人作业的数据目录，按[HW03 作业页](https://lianxhcn.github.io/FinEco/exercises/hw-03.html)的要求使用。数据来源及适用条件见原始说明。

读入时将 `stkcd` 保留为六位文本。比例变量按小数存储，例如 `roa = 0.05` 表示 5%。`soe` 仅在纯国有和纯民营之间编码，其余类别为缺失。沿用课堂版已有处理。
