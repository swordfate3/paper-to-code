# Paper to Code

`paper-to-code` 是一个 Codex Skill，用来把学术论文 PDF 转成可追踪、可验证的代码实现。

它不是“一键复现所有论文结果”的魔法按钮，而是一套面向 Agent 的工作流：先可靠读取论文，再提取方法、公式、算法框、实验设置和补充代码，最后在目标代码仓库中实现最小可验证版本，并报告假设、偏差和验证证据。

## npx 安装

使用真实仓库地址安装：

```bash
npx skills add swordfate3/paper-to-code@paper-to-code
```

安装后可以这样调用：

```text
Use $paper-to-code to read this research paper PDF, implement the method in the current repository, and verify the result.
```

中文使用示例：

```text
使用 $paper-to-code 阅读这篇论文 PDF，根据论文方法在当前仓库实现代码，并运行验证。
```

## 本地开发安装

如果是在本机开发，可以直接把当前仓库复制到 Codex skills 目录：

```bash
cp -R /home/fate/gitproject/paper-to-code "${CODEX_HOME:-$HOME/.codex}/skills/paper-to-code"
```

## 功能流程

`paper-to-code` 会引导 Agent 完成：

1. 定位论文 PDF 和目标代码仓库。
2. 根据 PDF 类型选择合适的抽取/OCR 工具。
3. 把论文当作实现规格来阅读，而不是只做摘要。
4. 建立 paper-to-code 映射：论文概念 -> 模块/函数/数据结构/测试/验证点。
5. 实现最小可验证版本。
6. 补充单元测试、样例或 sanity check。
7. 运行验证并迭代修复。
8. 输出已实现范围、验证结果、假设、偏差和剩余复现工作。

## PDF 抽取策略

论文 PDF 的抽取质量会直接影响代码实现质量，所以本 Skill 会按场景选择工具：

1. `mineru-doc-to-md`：优先用于论文 PDF、扫描件、需要转 Markdown 的文档。
2. `pdf-ocr-layout`：用于复杂表格、图表、图片、版面结构和视觉理解。
3. `pdf`：用于通用 PDF 处理、文本/表格抽取、OCR、图片提取、表单等。
4. `pdf-extract` 或 `pdftotext -layout`：用于结构简单的 born-digital PDF。
5. `scripts/extract_pdf_text.py`：作为内置兜底脚本。

完整路由规则见 [references/pdf-extraction-routing.md](references/pdf-extraction-routing.md)。

## 项目结构

```text
paper-to-code/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── implementation-checklist.md
│   ├── pdf-extraction-routing.md
│   ├── reproduction-workflow.md
│   └── validation-strategy.md
├── scripts/
│   └── extract_pdf_text.py
└── tests/
    └── test_extract_pdf_text.py
```

## 验证

运行 Skill 结构校验：

```bash
python /home/fate/.codex/skills/.system/skill-creator/scripts/quick_validate.py /home/fate/gitproject/paper-to-code
```

运行脚本测试：

```bash
python -m unittest tests.test_extract_pdf_text -v
```

检查 PDF 兜底抽取脚本：

```bash
scripts/extract_pdf_text.py --help
```

## 适用场景

- “读这篇论文并把方法实现出来”
- “复现这篇论文的核心算法”
- “根据 PDF 论文写代码”
- “把论文里的神经区分器/密码分析/机器学习方法落到当前仓库”
- “先实现可验证的最小版本，再逐步补实验”

## 边界

- 不承诺在缺失数据集、模型权重或计算资源时完整复现论文指标。
- 不会在 PDF 抽取质量明显损坏时强行写代码。
- 不会盲目复制论文补充代码，除非用户明确要求 port；默认只用补充代码澄清接口、常量、测试向量和预期输出。
