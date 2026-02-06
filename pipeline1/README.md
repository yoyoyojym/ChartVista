# Pipeline1: Chart Image Understanding and Transformation

Pipeline1 是一个图表理解和转换流水线，使用 Gemini-3-Pro 理解输入的图表图片，生成多种形式的可视化代码，并使用 Nano Banana Pro 进行图片美化。

## 流程概览

```
输入图片 (chart.png)
    │
    ├─┬ Step 1 - 代码生成 (step1_code/)
    │ ├── Step 1a: 生成 HTML 表格代码
    │ ├── Step 1b: 生成条形图代码
    │ ├── Step 1c: 生成饼图代码
    │ └── Step 1d: 生成折线图代码
    │
    ├─┬ Step 2 - 代码执行 (step2_execute/)
    │ ├── Step 2a: 执行表格代码 → step2a_code_table.png
    │ ├── Step 2b: 执行条形图代码 → step2b_code_bar.png
    │ ├── Step 2c: 执行饼图代码 → step2c_code_pie.png
    │ └── Step 2d: 执行折线图代码 → step2d_code_line.png
    │
    ├─┬ Step 3 - 美化 (step3_beautify/) ✨ 每个步骤只处理一种图表
    │ ├── Step 3a: 只美化表格 → step3a_beautified_table.png
    │ ├── Step 3b: 只美化条形图 → step3b_beautified_bar.png
    │ ├── Step 3c: 只美化饼图 → step3c_beautified_pie.png
    │ └── Step 3d: 只美化折线图 → step3d_beautified_line.png
    │
    ├─┬ Step 4 - 分析并建议 (step4_analyze/) ✨ 每个步骤只分析一种图表
    │ ├── Step 4a: 只分析表格，生成增强建议 JSON → 三个提示词文件
    │ ├── Step 4b: 只分析条形图，生成增强建议 JSON → 三个提示词文件
    │ ├── Step 4c: 只分析饼图，生成增强建议 JSON → 三个提示词文件
    │ └── Step 4d: 只分析折线图，生成增强建议 JSON → 三个提示词文件
    │
    └─┬ Step 5 - 增强 (step5_enhance/) ✨ 每个步骤只增强一种图表
      ├── Step 5a: 使用 Step 4a 建议增强表格 → step5a_enhanced_table.png
      ├── Step 5b: 使用 Step 4b 建议增强条形图 → step5b_enhanced_bar.png
      ├── Step 5c: 使用 Step 4c 建议增强饼图 → step5c_enhanced_pie.png
      └── Step 5d: 使用 Step 4d 建议增强折线图 → step5d_enhanced_line.png
```

## 文件结构

```
pipeline1/
├── config.py              # 配置文件（prompts, retry, API 参数等）
├── utils.py               # 公共工具模块（日志、重试机制）
├── run.sh                 # 总入口脚本
├── README.md              # 本文档
├── step1_code/            # Step 1 - 代码生成 (新增目录)
│   ├── step1a_code_table.py   # 生成 HTML 表格代码
│   ├── step1b_code_bar.py     # 生成条形图代码
│   ├── step1c_code_pie.py     # 生成饼状图代码
│   └── step1d_code_line.py    # 生成折线图代码 ✨ NEW
├── step2_execute/         # Step 2 - 代码执行
│   ├── step2a_exec_table.py   # 执行表格代码
│   ├── step2b_exec_bar.py     # 执行条形图代码
│   ├── step2c_exec_pie.py     # 执行饼图代码
│   └── step2d_exec_line.py    # 执行折线图代码
├── step3_beautify/        # Step 3 - 美化 ✨ 每个步骤只处理一种图表
│   ├── step3a_beautify_table.py    # 只美化表格
│   ├── step3b_beautify_bar.py      # 只美化条形图
│   ├── step3c_beautify_pie.py      # 只美化饼图
│   └── step3d_beautify_line.py     # 只美化折线图
├── step4_analyze/         # Step 4 - 分析并建议 ✨ 每个步骤只分析一种图表
│   ├── step4a_analyze_table.py     # 只分析表格并给出增强建议
│   ├── step4b_analyze_bar.py       # 只分析条形图并给出增强建议
│   ├── step4c_analyze_pie.py       # 只分析饼图并给出增强建议
│   └── step4d_analyze_line.py      # 只分析折线图并给出增强建议
├── step5_enhance/         # Step 5 - 增强 ✨ 每个步骤只增强一种图表
│   ├── step5a_enhance_table.py     # 使用 Step 4a 建议增强表格
│   ├── step5b_enhance_bar.py       # 使用 Step 4b 建议增强条形图
│   ├── step5c_enhance_pie.py       # 使用 Step 4c 建议增强饼图
│   └── step5d_enhance_line.py      # 使用 Step 4d 建议增强折线图
├── sample_data1/          # 示例数据目录
│   ├── start.png          # 示例输入图片
│   └── generate/          # 输出目录
├── sample_data2/          # 示例数据目录
│   ├── start.jpeg
│   └── generate/
└── sample_data3/          # 示例数据目录
    ├── start.jpg
    └── generate/
```

## 快速开始

### 1. 运行完整流程

```bash
cd pipeline1
./run.sh
```

### 2. 指定输入和输出

```bash
./run.sh -i /path/to/your/chart.png -o /path/to/output/
```

### 3. 单步调试

```bash
# ========== Step 1 - 代码生成 ==========
# 只生成表格代码
./run.sh -s 1a

# 只生成条形图代码
./run.sh -s 1b

# 只生成饼图代码
./run.sh -s 1c

# 只生成折线图代码
./run.sh -s 1d

# 运行所有代码生成步骤（1a-1d）
./run.sh -s 1a,1b,1c,1d

# ========== Step 2 - 代码执行 ==========
# 只执行表格代码
./run.sh -s 2a

# 只执行条形图代码
./run.sh -s 2b

# 只执行饼图代码
./run.sh -s 2c

# 只执行折线图代码
./run.sh -s 2d

# 执行所有代码（2a-2d）
./run.sh -s 2a,2b,2c,2d

# ========== Step 3 - 美化 ==========
# 只美化表格
./run.sh -s 3a

# 只美化条形图
./run.sh -s 3b

# 只美化饼图
./run.sh -s 3c

# 只美化折线图
./run.sh -s 3d

# 美化所有图表（3a-3d）
./run.sh -s 3a,3b,3c,3d

# ========== Step 4 - 分析 ==========
# 只分析表格
./run.sh -s 4a

# 只分析条形图
./run.sh -s 4b

# 只分析饼图
./run.sh -s 4c

# 只分析折线图
./run.sh -s 4d

# 分析所有图表（4a-4d）
./run.sh -s 4a,4b,4c,4d

# ========== Step 5 - 增强 ==========
# 只增强表格
./run.sh -s 5a

# 只增强条形图
./run.sh -s 5b

# 只增强饼图
./run.sh -s 5c

# 只增强折线图
./run.sh -s 5d

# 增强所有图表（5a-5d）
./run.sh -s 5a,5b,5c,5d

# ========== 其他组合 ==========
# 运行对应的美化、分析和增强（e.g., 表格: 3a, 4a, 5a）
./run.sh -s 3a,4a,5a

# 运行所有步骤
./run.sh -s all
```

### 4. 查看帮助

```bash
./run.sh -h
```

## 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-i` | 输入图片路径 | `sample_data1/start.png` |
| `-o` | 输出目录 | `sample_data1/generate` |
| `-s` | 要运行的步骤 | `all` (1a-5d) |
| `-h` | 显示帮助 | - |

### 步骤说明

| 步骤 | 说明 | 依赖 | 输出文件 |
|------|------|------|----------|
| 1a | 生成 HTML 表格代码 (Gemini) | 输入图片 | `code_table.html` |
| 1b | 生成条形图代码 (Gemini) | 输入图片 | `code_bar.py` |
| 1c | 生成饼图代码 (Gemini) | 输入图片 | `code_pie.py` |
| 1d | 生成折线图代码 (Gemini) | 输入图片 | `code_line.py` |
| 2a | 执行表格代码 | Step 1a | `step2a_code_table.png` |
| 2b | 执行条形图代码 | Step 1b | `step2b_code_bar.png` |
| 2c | 执行饼图代码 | Step 1c | `step2c_code_pie.png` |
| 2d | 执行折线图代码 | Step 1d | `step2d_code_line.png` |
| 3a | 只美化表格 (Nano) | Step 2a | `step3a_beautified_table.png` |
| 3b | 只美化条形图 (Nano) | Step 2b | `step3b_beautified_bar.png` |
| 3c | 只美化饼图 (Nano) | Step 2c | `step3c_beautified_pie.png` |
| 3d | 只美化折线图 (Nano) | Step 2d | `step3d_beautified_line.png` |
| 4a | 分析表格，生成增强建议 JSON (Gemini) | Step 3a | 3个文件：enhancement_prompt, short_prompt, generation_prompt |
| 4b | 分析条形图，生成增强建议 JSON (Gemini) | Step 3b | 3个文件：enhancement_prompt, short_prompt, generation_prompt |
| 4c | 分析饼图，生成增强建议 JSON (Gemini) | Step 3c | 3个文件：enhancement_prompt, short_prompt, generation_prompt |
| 4d | 分析折线图，生成增强建议 JSON (Gemini) | Step 3d | 3个文件：enhancement_prompt, short_prompt, generation_prompt |
| 5a | 根据 Step 4a 建议增强表格 (Nano) | Step 4a | `step5a_enhanced_table.png` |
| 5b | 根据 Step 4b 建议增强条形图 (Nano) | Step 4b | `step5b_enhanced_bar.png` |
| 5c | 根据 Step 4c 建议增强饼图 (Nano) | Step 4c | `step5c_enhanced_pie.png` |
| 5d | 根据 Step 4d 建议增强折线图 (Nano) | Step 4d | `step5d_enhanced_line.png` |

## 输出文件

运行完成后，输出目录将包含以下文件：

| 文件名 | 说明 | 生成步骤 |
|--------|------|----------|
| `code_table.html` | HTML 表格代码 | Step 1a |
| `code_bar.py` | matplotlib 条形图代码 | Step 1b |
| `code_pie.py` | matplotlib 饼图代码 | Step 1c |
| `code_line.py` | matplotlib 折线图代码 | Step 1d |
| `step2a_code_table.png` | HTML 表格渲染图 | Step 2a |
| `step2b_code_bar.png` | 条形图（执行代码）| Step 2b |
| `step2c_code_pie.png` | 饼图（执行代码）| Step 2c |
| `step2d_code_line.png` | 折线图（执行代码）| Step 2d |
| `step3a_beautified_table.png` | 美化后的表格 | Step 3a |
| `step3b_beautified_bar.png` | 美化后的条形图 | Step 3b |
| `step3c_beautified_pie.png` | 美化后的饼图 | Step 3c |
| `step3d_beautified_line.png` | 美化后的折线图 | Step 3d |
| `{chart}_beautified_enhancement_prompt.txt` | 详细增强指令（用于编辑） | Step 4a-4d |
| `{chart}_beautified_enhancement_short_prompt.txt` | 简略增强指令（≤50词，用于训练） | Step 4a-4d |
| `{chart}_beautified_generation_prompt.txt` | 生成提示词（包含具体数值和内容） | Step 4a-4d |
| `step5a_enhanced_table.png` | 增强后的表格 | Step 5a |
| `step5b_enhanced_bar.png` | 增强后的条形图 | Step 5b |
| `step5c_enhanced_pie.png` | 增强后的饼图 | Step 5c |
| `step5d_enhanced_line.png` | 增强后的折线图 | Step 5d |
| `pipeline.log` | 带时间戳的完整日志 | 所有步骤 |
| `api_response_*.json` | 所有 API 请求和响应详情 | Step 1a-5d |

## Step 4 输出文件说明

Step 4 (分析步骤) 为每种图表生成三个提示词文件，它们的作用如下：

| 文件类型 | 文件名模式 | 用途 | 内容特点 |
|--------|---------|-----|--------|
| **增强指令** | `{chart}_beautified_enhancement_prompt.txt` | 用于编辑人员手动修改图片 | 详细、完整的增强建议，包括颜色、样式、排版等 |
| **简略增强提示** | `{chart}_beautified_enhancement_short_prompt.txt` | 用于编辑培训或快速编辑 | 精简版本（≤50词），提取核心增强要点 |
| **生成提示词** | `{chart}_beautified_generation_prompt.txt` | 用于 AI 生成美化后的图片 | 包含所有具体数值、标题、数据标签，无需样式参数 |

**注意**：Step 5 只使用 `{chart}_beautified_enhancement_prompt.txt` (第一个文件) 作为 Nano API 的输入来进一步增强图片。

## 配置说明

所有可配置参数集中在 `config.py` 文件中：

### API 配置

```python
APPID = "2004071097641320529"          # API 授权令牌
GEMINI_MODEL = "gemini-3-pro-preview"  # Gemini 模型名称
GEMINI_TIMEOUT = 180                    # API 超时时间（秒）
```

### 重试配置

```python
MAX_RETRIES = 5      # 最大重试次数
RETRY_DELAY = 5      # 重试间隔（秒）
```

### Prompts

所有 prompt 均为英文，可在 `config.py` 中自定义：

- `PROMPT_TABLE_HTML`: HTML 表格代码生成 prompt (Step 1a)
- `PROMPT_BAR_CHART`: 条形图代码生成 prompt (Step 1b)
- `PROMPT_PIE_CHART`: 饼图代码生成 prompt (Step 1c)
- `PROMPT_LINE_CHART`: 折线图代码生成 prompt (Step 1d)
- `PROMPT_BEAUTIFY_TABLE`: 表格美化 prompt (Step 3a)
- `PROMPT_BEAUTIFY_BAR`: 条形图美化 prompt (Step 3b)
- `PROMPT_BEAUTIFY_PIE`: 饼图美化 prompt (Step 3c)
- `PROMPT_BEAUTIFY_LINE`: 折线图美化 prompt (Step 3d)
- `PROMPT_ANALYZE_ENHANCE`: 通用分析增强 prompt，返回 JSON 包含三项 (Step 4a-4d)
- `PROMPT_ENHANCE_TABLE`: 表格增强 prompt (Step 5a)
- `PROMPT_ENHANCE_BAR`: 条形图增强 prompt (Step 5b)
- `PROMPT_ENHANCE_PIE`: 饼图增强 prompt (Step 5c)
- `PROMPT_ENHANCE_LINE`: 折线图增强 prompt (Step 5d)

### 输出文件名

```python
OUTPUT_FILES = {
    "caption": "caption.txt",
    "code_table": "code_table.html",
    "code_bar": "code_bar.py",
    "code_pie": "code_pie.py",
    # ... 更多配置
}
```

## 依赖项

### Python 依赖

- `requests`: HTTP 请求
- `Pillow`: 图片处理
- `matplotlib`: 图表绘制（Step 2 执行代码时需要）

### 可选依赖（用于 HTML 渲染）

HTML 表格渲染为图片需要以下工具之一：

1. **playwright** (推荐)
   ```bash
   pip install playwright
   playwright install chromium
   ```

2. **imgkit** (需要 wkhtmltopdf)
   ```bash
   pip install imgkit
   # 安装 wkhtmltopdf: https://wkhtmltopdf.org/downloads.html
   ```

3. **selenium** (需要 ChromeDriver)
   ```bash
   pip install selenium
   ```

如果以上工具都不可用，Step 2a 会创建一个占位图片。

## 日志

Pipeline 运行过程中会生成带时间戳的日志，格式如下：

```
[2024-01-15 10:30:45] [INFO] Input image: sample_data1/start.png
[2024-01-15 10:30:45] [STEP] ============================================================
[2024-01-15 10:30:45] [STEP] Step 1: Generate Image Caption
[2024-01-15 10:30:45] [STEP] ============================================================
[2024-01-15 10:30:46] [INFO] Gemini API call - Attempt 1/5
[2024-01-15 10:30:52] [SUCCESS] Gemini API call - Succeeded on attempt 1
```

日志同时输出到：
- 控制台（stdout）
- 日志文件（`pipeline.log`）

## 错误处理

- 每个 API 调用都有重试机制（默认 5 次）
- 单步失败不会中断整个流程
- 所有错误信息记录在日志中
- 运行结束时显示成功/失败统计

## 示例

### 完整流程：从图片到增强版本

```bash
# 运行所有步骤（1a-5d）
./run.sh

# 或者指定输入和输出路径
./run.sh -i /path/to/my_chart.png -o /path/to/my_output/
```

### 处理单个图表类型

```bash
# 只处理表格：代码生成 → 执行 → 美化 → 分析 → 增强
./run.sh -s 1a,2a,3a,4a,5a

# 只处理条形图
./run.sh -s 1b,2b,3b,4b,5b

# 只处理饼图
./run.sh -s 1c,2c,3c,4c,5c

# 只处理折线图
./run.sh -s 1d,2d,3d,4d,5d
```

### 调试特定步骤

```bash
# 只运行美化步骤
./run.sh -s 3a,3b,3c,3d

# 只运行分析步骤
./run.sh -s 4a,4b,4c,4d

# 只运行增强步骤
./run.sh -s 5a,5b,5c,5d
```

## 故障排除

### 问题：API 调用失败

1. 检查网络连接
2. 确认 APPID 有效
3. 增加 `config.py` 中的 `MAX_RETRIES` 和 `RETRY_DELAY`

### 问题：Step 2a HTML 渲染失败

1. 安装 playwright: `pip install playwright && playwright install chromium`
2. 或者手动打开 `code_table.html` 查看效果

### 问题：生成的代码无法执行

1. 查看 `pipeline.log` 中的错误信息
2. 手动检查生成的 `.py` 文件
3. 调整 `config.py` 中的 prompt

## License

Internal use only.
