## 项目简介

本项目为[第十一届中国可视化与可视分析大会（ChinaVis 2024）数据可视化竞赛](https://www.chinavis.org/2024/challenge.html)赛道一选题 2 的参赛作品。项目基于题设要求设计了一个基于机器学习和统计分析的招聘广告大数据可视化系统，该系统采用数据挖掘、聚类分析等技术，处理题目所给的数十万条招聘信息，实现了职位差异度量化评估、多角度职位画像展示、薪酬待遇模式分析、地域招聘活动特征挖掘，以及行业发展动态和新兴职位识别等功能。研究发现，职位差异可通过多角度多维属性有效量化，**薪酬待遇与职位、行业、地域呈现显著相关性，地域招聘活动展现出明显的产业集群特征**。同时，**基于薪酬水平、学历和经验要求能发现急需人才的新兴职位**。

## 数据简介

出题方所提供的数据集包含 430,664 条详尽的招聘通知，覆盖了 169,540 种多样化的职位、267,296 家不同企业、158 个行业类别，并涵盖了 371 个行政区划。原始数据详见 [JobWanted](./data/raw/JobWanted.csv)。

由于原始数据中设置了缺失值、异常值或数据不一致等噪声信息（例如无效的薪酬、缺失的行业类别等），项目将缺失数据补全，并对**薪酬模式**部分进行预处理，标注异常数据并将格式统一。预处理后数据详见 [jobs_all](./data/processed/jobs_all.csv)。根据薪酬的不同模式，项目进一步将招聘通知分为**固定用工招聘通知**和**灵活用工招聘通知**，分别存放于 [jobs_fixed](./data/processed/jobs_fixed.csv) 和 [jobs_flex](./data/processed/jobs_flex.csv)。

我们发现，本数据具有较明显的长尾效应。考虑到出现次数较少的招聘信息不具有可被分析的规律，我们仅选取排序前 10% 的招聘信息作为分析对象，分割后数据存放于 [jobs_top10pct](./data/interim/jobs_top10pct.csv)。

## 项目结构

```text
.
├── config.py                                
├── data/
│   ├── raw/
│   │   └── JobWanted.csv         # 原始招聘数据
│   ├── interim/
│   │   └── jobs_top10pct.csv     # 长尾筛选后的前 10% 岗位记录
│   └── processed/
│       ├── jobs_fixed.csv        # 固定用工
│       ├── jobs_flex.csv         # 灵活用工
│       └── jobs_all.csv          # 全量
├── notebooks/
│   ├── 00-overview.ipynb         # 数据概览、职位筛选
│   ├── 01-cleaning.ipynb         # 薪资解析、用工拆分、异常值标注
│   ├── 02-clustering.ipynb       # 职位向量化、聚类与画像分布
│   ├── 03-jobs.ipynb             # 学历-经验流向、省级覆盖、行业统计
│   ├── 04-pay.ipynb              # 决策树分析
│   ├── 05-regions.ipynb          # 各省市岗位数量和平均年薪统计
│   ├── 06-industries.ipynb       # 行业-省份-学历/经验要求分析
│   └── 07-cases.ipynb            # 典型岗位、城市、薪酬、行业案例
└── outputs/
    └── tables/                   # 导出的统计表
```

## 可视化概览

![比赛图片](https://github.com/user-attachments/assets/433f44f3-6c4f-48f8-bc60-6c8d7b5a9958)

## 项目答卷
数据处理、可视设计与结论分析等具体内容详见 [📄FinalSheet](./FinalSheet-ChinaVisData2024.pdf)。

## 竞赛结果
第十一届中国可视化与可视分析大会（ChinaVis 2024）数据可视化竞赛**提名作品**

![获奖证书](https://github.com/user-attachments/assets/11dfeb12-00a4-449c-9db7-59dd192c28ba)

## 参与者
- 余易昕 ([@sakaaanaYu](https://github.com/sakaaanaYu))
- 余雪柔 ([@Discord-K](https://github.com/Discord-K))
- 石珩钰
- 吴沛轩 ([@Pyecv](https://github.com/Pyecv))
- 朱玺源 ([@immerrain](https://github.com/immerrain))
- 陈千鹤 ([@chenqianhe](https://github.com/chenqianhe))
