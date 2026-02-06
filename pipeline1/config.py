#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pipeline1 配置文件 - 所有可配置参数集中管理
"""

import os

# ============================================================
# 路径配置
# ============================================================
# 项目根目录
PROJECT_ROOT = "/mnt/dolphinfs/ssd_pool/docker/user/hadoop-nlp-hl02/hadoop-aipnlp/3A/multimodal/jiayimeng02/a_my_paper"

# API 模块路径
GEMINI_API_PATH = os.path.join(PROJECT_ROOT, "api/gemini3-pro")
NANO_API_PATH = os.path.join(PROJECT_ROOT, "api/nano_banana_pro")

# Pipeline 路径
PIPELINE_ROOT = os.path.join(PROJECT_ROOT, "pipeline1")

# ============================================================
# API 配置
# ============================================================
APPID = "2004071097641320529"

# Gemini API 配置
GEMINI_MODEL = "gemini-3-pro-preview"
GEMINI_STREAM = False  # 改为非流式输出，更稳定，避免截断问题
GEMINI_INCLUDE_THOUGHTS = True
GEMINI_THINKING_BUDGET = 512
GEMINI_TIMEOUT = 300  # 非流式需要更长超时时间
GEMINI_MAX_TOKENS = 4096  # 最大输出 token 数，防止输出被截断

# Nano Banana Pro 配置
NANO_ASPECT_RATIO = "1:1"
NANO_IMAGE_SIZE = "1K"

# ============================================================
# 重试配置
# ============================================================
MAX_RETRIES = 5
RETRY_DELAY = 5  # 重试间隔（秒）
QUERY_INTERVAL = 5  # 查询间隔（秒）
MAX_QUERY_RETRIES = 60  # 最大查询次数

# ============================================================
# Prompts (全英文)
# ============================================================

# Step 1: 生成 Caption
PROMPT_CAPTION = """Role & Objective: You are an academic data researcher. Your task is to generate a single, comprehensive, and cohesive paragraph describing the provided chart image. The description must be highly detailed and suitable for use as a ground-truth caption in a dataset.

Instructions for Narrative Generation: Do not use bullet points or lists. Synthesize the visual information into a seamless narrative flow following this structure:

Overview: Start by explicitly stating the chart type and quoting the title (and subtitle if present) verbatim.

Structure: Describe the X-axis (category/time) and Y-axis (measure/unit), including the measurement range (e.g., "ranging from 0 to 100").

Data & Trends (The Core): Systematically describe the data series.

Mention the legend/colors for each category.

Trace the data trajectory from start to finish. Crucial: You must cite specific numerical values for key points (start, peak, dip, end).

Example: "The blue line representing Revenue begins at 10 units in 2020, rises sharply to peak at 50 units in 2022, before stabilizing..."

Conclusion: End with a brief sentence summarizing the overall trend or the most significant insight (e.g., the highest/lowest category).

Tone Constraints:

Use professional, objective language.

Use logical connectors (e.g., "Concurrently," "In contrast," "Subsequently," "Respectively") to link sentences.

Ensure all text extracted from the image is accurate."""

# Step 1a: 生成 HTML 表格代码
PROMPT_TABLE_HTML = """You are a data visualization expert. Analyze the provided chart image and determine if it can be converted to a data table in HTML format.

CRITICAL REQUIREMENTS:
1. You MUST respond with ONLY a valid JSON object - no markdown, no code blocks, no explanation before or after
2. The JSON must be parseable and contain both required fields
3. Return response IMMEDIATELY with opening { character

TASK:
1. First, assess FEASIBILITY: Can this chart be properly converted to a data table?. Respond with YES or NO only.
   - YES: if the chart has clear, extractable data suitable for tabular format
   - NO: if the chart is too complex, decorative, or lacks clear structured data

2. Then, generate CODE only if feasibility is YES:
   - Extract ALL data values and labels exactly as shown in the image
   - Create a complete, self-contained HTML file with embedded CSS
   - The table should be centered on the page
   - Include a header row with appropriate column names
   - If feasibility is NO, leave code as empty string

Output this JSON structure:
{
  "feasibility": "YES" or "NO",
  "code": "<complete HTML code here>" or "" if NO
}

IMPORTANT:
- Do NOT include markdown formatting (no ``` or ```html markers)
- Do NOT include any text outside the JSON object
- If feasibility is NO, code field must be empty string
- HTML code should start with <!DOCTYPE html> and end with </html>
- Use proper JSON formatting with escaped quotes if needed

Begin your response with the opening { character immediately."""

# Step 1b: 生成条形图代码
PROMPT_BAR_CHART = """You are a data visualization expert. Analyze the provided chart image and determine if it can be converted to a bar chart in Python using matplotlib.

CRITICAL REQUIREMENTS:
1. You MUST respond with ONLY a valid JSON object - no markdown, no code blocks, no explanation before or after
2. The JSON must be parseable and contain both required fields
3. Return response IMMEDIATELY with opening { character

TASK:
1. First, assess FEASIBILITY: Can this chart be properly converted to a bar chart? . Respond with YES or NO only.
   - YES: if the chart has clear categorical data suitable for bar chart representation
   - NO: if the chart is too complex, decorative, or lacks clear categorical structure

2. Then, generate CODE only if feasibility is YES:
   - Extract ALL data values and labels exactly as shown in the image
   - Write complete, runnable Python code using matplotlib
   - Include: proper title, labeled axes, attractive colors, value labels on each bar
   - Save output to OUTPUT_PATH variable
   - Use plt.tight_layout() before saving
   - If feasibility is NO, leave code as empty string

Output this JSON structure:
{
  "feasibility": "YES" or "NO",
  "code": "<complete Python code here>" or "" if NO
}

IMPORTANT:
- Do NOT include markdown formatting (no ``` or ```python markers)
- Do NOT include any text outside the JSON object
- If feasibility is NO, code field must be empty string
- Python code must be directly executable and define OUTPUT_PATH = "output_bar.png"
- Use proper JSON formatting with escaped quotes and newlines if needed

Begin your response with the opening { character immediately."""

# Step 1c: 生成饼状图代码
PROMPT_PIE_CHART = """You are a data visualization expert. Analyze the provided chart image and determine if it can be converted to a pie chart in Python using matplotlib.

CRITICAL REQUIREMENTS:
1. You MUST respond with ONLY a valid JSON object - no markdown, no code blocks, no explanation before or after
2. The JSON must be parseable and contain both required fields
3. Return response IMMEDIATELY with opening { character

TASK:
1. First, assess FEASIBILITY: Can this chart be properly converted to a pie chart?  Respond with YES or NO only.
   - YES: if the chart shows parts of a whole and is suitable for pie chart representation
   - NO: if the chart is too complex, has too many categories, is decorative, or lacks clear part-to-whole relationship

2. Then, generate CODE only if feasibility is YES:
   - Extract ALL data values and labels exactly as shown in the image
   - Write complete, runnable Python code using matplotlib
   - Include: proper title, percentage labels, legend, distinct colors, figure size (10, 8)
   - Save output to OUTPUT_PATH variable
   - Use plt.tight_layout() before saving
   - If feasibility is NO, leave code as empty string

Output this JSON structure:
{
  "feasibility": "YES" or "NO",
  "code": "<complete Python code here>" or "" if NO
}

IMPORTANT:
- Do NOT include markdown formatting (no ``` or ```python markers)
- Do NOT include any text outside the JSON object
- If feasibility is NO, code field must be empty string
- Python code must be directly executable and define OUTPUT_PATH = "output_pie.png"
- Use proper JSON formatting with escaped quotes and newlines if needed

Begin your response with the opening { character immediately."""

# Step 1d: 生成折线图代码
PROMPT_LINE_CHART = """You are a data visualization expert. Analyze the provided chart image and determine if it can be converted to a line chart in Python using matplotlib.

CRITICAL REQUIREMENTS:
1. You MUST respond with ONLY a valid JSON object - no markdown, no code blocks, no explanation before or after
2. The JSON must be parseable and contain both required fields
3. Return response IMMEDIATELY with opening { character

TASK:
1. First, assess FEASIBILITY: Can this chart be properly converted to a line chart?  Respond with YES or NO only.
   - YES: if the chart shows time series or sequential data suitable for line chart representation
   - NO: if the chart is too complex, decorative, or lacks clear temporal/sequential structure

2. Then, generate CODE only if feasibility is YES:
   - Extract ALL data values and labels exactly as shown in the image
   - Write complete, runnable Python code using matplotlib
   - Include: proper title, labeled axes with units, clear line colors/styles, data point markers, legend, grid lines
   - Save output to OUTPUT_PATH variable
   - Use plt.tight_layout() before saving
   - If feasibility is NO, leave code as empty string

Output this JSON structure:
{
  "feasibility": "YES" or "NO",
  "code": "<complete Python code here>" or "" if NO
}

IMPORTANT:
- Do NOT include markdown formatting (no ``` or ```python markers)
- Do NOT include any text outside the JSON object
- If feasibility is NO, code field must be empty string
- Python code must be directly executable and define OUTPUT_PATH = "output_line.png"
- Use proper JSON formatting with escaped quotes and newlines if needed

Begin your response with the opening { character immediately."""

# Step 6: 美化图片
PROMPT_BEAUTIFY = """Transform this chart image into a more visually appealing and professional version.

Enhance the image with:
- More vibrant and harmonious colors
- Better visual balance and composition
- Modern, clean aesthetic
- Improved readability while preserving all data

Keep all the original data and labels intact, just make it look more beautiful and professional."""

# Step 6: 美化表格（专用 prompt）
PROMPT_BEAUTIFY_TABLE = """This is a DATA TABLE image. Transform it into a more visually appealing and professional table while STRICTLY PRESERVING the table structure.

CRITICAL REQUIREMENTS:
- Keep it as a TABLE with rows and columns
- Preserve ALL data values exactly as shown
- Maintain the grid structure (horizontal and vertical lines separating cells)
- Keep all headers and labels intact
- Do NOT convert it into a chart, graph, or any other visualization

Enhancements allowed:
- Improve colors and styling
- Better typography and spacing
- Modern, clean table design
- Enhanced readability
- Professional appearance

The output MUST remain a table with the same data structure."""

# Step 4: 分析美化后的图片，建议如何进一步增强
PROMPT_ANALYZE_ENHANCE = """You are a professional visual design expert specializing in data visualization enhancement.

Your task is to analyze the provided chart image and generate enhancement recommendations in VALID JSON format.

CRITICAL REQUIREMENTS:
1. You MUST respond with ONLY a valid JSON object - no markdown, no code blocks, no explanation before or after
2. The JSON must be parseable and contain all three required fields
3. Each field must have substantial, non-empty content

FIELD DEFINITIONS:

"enhancement_instructions": Comprehensive detailed instructions for a human editor. Include:
- Analysis of current visual state (colors, style, composition, data emphasis)
- Specific visual transformations to add (patterns, textures, icons, gradients, shadows with exact placement)
- Color scheme details (specific hex colors or names with combinations)
- Typography improvements (fonts, sizes, weights)
- Layout refinements (spacing, alignment)
- Target visual style and theme (modern/professional/artistic/playful)
- Make it detailed and actionable for manual editing.

"short_prompt": A direct image editing instruction (max 50 words) that transforms beautified→enhanced. Format: "Add [specific elements], use [colors], apply [effects], style: [theme]. Preserve [important aspects]."
Example: "Add gradient overlay navy-to-teal, subtle dot pattern, accent gold for key values, drop shadows, modern professional style. Keep data labels visible."
This prompt will be used directly with the beautified image for enhancement.

"generation_prompt": Image generation instruction for creating beautified baseline images. Extract and include ONLY these concrete details from the image:
1. Chart/table title (exact text)
2. Subtitle or description (if present, exact text)
3. All axis labels and units (exact text for X-axis, Y-axis)
4. All data labels, categories, and values (complete list with all exact numbers and text)
5. Legend items and their exact labels (if applicable)
Format: Structured list of the extracted information. No styling, colors, or design parameters needed - just the concrete content.
Example: "Title: 'Sales Volume (Units)'. X-axis: Product (categories: Product A, Product B, Product C, Product D, Product E). Y-axis: Units (0-500). Data: Product A [245, 312, 389, 415], Product B [178, 201, 267, 312], Product C [89, 112, 134, 156], Product D [45, 67, 89, 112], Product E [23, 34, 45, 56]. Legend: Q1, Q2, Q3, Q4."
This prompt captures the essential content information for beautification - extract ONLY the text, numbers, titles, labels, and data values from the image.

Output exactly this JSON structure with your analysis:

{
  "enhancement_instructions": "...",
  "short_prompt": "...",
  "generation_prompt": "..."
}

IMPORTANT:
- Do NOT include markdown formatting (no ``` or ```json markers)
- Do NOT include any text outside the JSON object
- generation_prompt ONLY describes how to make beautified (professional, clean look)
- short_prompt ONLY describes how to add enhancement to beautified (patterns, effects, special styling)
- Analyze chart type (table/bar/pie/line), current colors, style, data emphasis
- Make all suggestions specific and actionable
- All three fields must have substantial non-empty content
- Use proper JSON formatting with escaped quotes if needed

Begin your response with the opening { character immediately."""

# ============================================================
# 输出文件名配置
# ============================================================
OUTPUT_FILES = {
    "code_table": "code_table.html",
    "code_bar": "code_bar.py",
    "code_pie": "code_pie.py",
    "code_line": "code_line.py",
    "code_table_exec": "step2a_code_table.png",
    "code_bar_exec": "step2b_code_bar.png",
    "code_pie_exec": "step2c_code_pie.png",
    "code_line_exec": "step2d_code_line.png",
    "beautified_table": "step3a_beautified_table.png",
    "beautified_bar": "step3b_beautified_bar.png",
    "beautified_pie": "step3c_beautified_pie.png",
    "beautified_line": "step3d_beautified_line.png",
    "analyzed_table": "step4a_analyzed_table.png",
    "analyzed_bar": "step4b_analyzed_bar.png",
    "analyzed_pie": "step4c_analyzed_pie.png",
    "analyzed_line": "step4d_analyzed_line.png",
    "enhanced_table": "step5a_enhanced_table.png",
    "enhanced_bar": "step5b_enhanced_bar.png",
    "enhanced_pie": "step5c_enhanced_pie.png",
    "enhanced_line": "step5d_enhanced_line.png",
    "log": "pipeline.log",
}
