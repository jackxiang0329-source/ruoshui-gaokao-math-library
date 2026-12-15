# 三千弱水 · 高考数学题库

[统一目录与命名规范](docs/library-layout-standard.md)

**主要入口** · [历年试卷](papers/) · [卷目与命名](catalog/README.md) · [专题索引](topics/INDEX.md)

**主分支用于查找、下载和重新编译已发布资料；历史导入文件不在这里重复堆放。**

## 直接进入

### 历年试卷与专题

- **[历年高考真题 PDF](papers/)**：775 份，按 1950s—2020s 共 8 个年代目录归档；文件名写明年份、卷别、科类。
- **[专题 TeX/PDF](topics/INDEX.md)**：143 对同主文件名的源码和 PDF，按学科/用途分类；2024 新高考排版工程保留图形依赖。

### 压轴专项与教辅

- **[高中数学导数压轴1000题（ElegantBook，1000题）](derivative/advanced-1000/main.tex)**：15章58节，1000题及1000份解析；连续交叉终审已复阅全部1000题；第109轮全书相似筛查78组候选、1000条题源记录一致（深层同构核查、正式双版编译及出版终验尚未放行）。前言、统一中文样式已并入主稿，历史审校与小问复核已合并至[综合终验报告](derivative/advanced-1000/FINAL_REVIEW.md)，结构化[题源审计表](derivative/advanced-1000/source-audit.tsv)保留原始来源并同步最新版字段。741道显式一级多问题解编号一致（源码检查）。[正式构建脚本](derivative/advanced-1000/build.py)（自动加载根目录[固定 ElegantBook 4.7](vendor/elegantbook/4.7/)；本地从仓库根运行 `python3 derivative/advanced-1000/build.py`，不再复制类文件）；正式全书双版编译与逐页验收尚未完成。
- **[高中数学圆锥曲线压轴1000题](conic/advanced-1000/README.md)**：十章、40个题型分节，1000题及解析；实际编审与构建状态以子项目说明为准。
- **[已审核导数题解答](derivative/reviewed/)**：13 份证明汇成 1 个 TeX 编译入口。
- **[高考数学教辅书目](derivative/books/)**：原有5010页资料及新增强基综评上、下册审校入口（旧卷已补齐）；[重构进度](derivative/books/PROGRESS.md)。

### 试卷精排

- **[上世纪旧卷 LaTeX 精排（1952—1999）](typeset/README.md)**：只对老试卷建立排版候选，原始 PDF 不动；2025、2026 年保留原版排版。

## 按内容检索

[775 份真题按年份查找](catalog/YEAR_INDEX.md) · [专题分类](catalog/TOPICS.md) · [导数逐题索引](index/DERIVATIVE_PROBLEMS_2010_2026.md) · [逐题 JSON](index/derivative-problems-2010-2026.json) · [逐题 CSV](index/derivative-problems-2010-2026.csv) · [重复题复核](catalog/QUESTION_DEDUP.md) · [文件来源与 SHA](catalog/normalized_files.csv) · [命名规则](catalog/NAMING.md)。

## 文件怎么放

```text
papers/                 真题 PDF（8 个年代目录）
topics/                 专题 TeX + 对应 PDF
conic/advanced-1000/    圆锥曲线压轴专题工程
derivative/advanced-1000/ 导数压轴专题工程
derivative/reviewed/     已审核数学证明合订
derivative/books/        二十四份数学教辅与强基综评审校稿
catalog/                 可检索目录、去重与原路径映射
index/                   当前题目级数据及审核证据
metadata/                数学审核溯源和问题记录
typeset/                旧卷精排工程与验收记录
scripts/ tests/ .github/ 维护、测试和定时工作流
upstream/ sources.json  固定来源与可追溯的上游配置
```

## 历史资料与恢复

- [整理之前的完整主分支快照](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-archive/tree/snapshot-before-lean-metadata-20261027)：包含旧的导入表、历史报告、早期阶段索引、Markdown 合订本与原路径对照，不丢失历史资料。
- [11 个上游完整原件](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-archive/tree/full-source-archive)：7,222 个固定版本文件，保留原始多文件 TeX 工程、图片及各自 Git SHA。
- 当前主分支仍保留审核证明、题目数据和回溯所需的索引。旧快照和完整原件是恢复用存档，避免它们挤占日常浏览入口。

**注意：** 不同卷别、不同题目变式不能按相似名称删除。文件配对和 SHA 校验不代表重新编译、数学正确性、原卷真伪及版权审核全部完成。
