#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step 4d: 使用 Gemini 分析已美化的图片，建议如何进一步增加生动性（如加入图案）
"""

import os
import sys
import argparse
import json

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    PROMPT_ANALYZE_ENHANCE, OUTPUT_FILES, MAX_RETRIES, RETRY_DELAY,
    GEMINI_MODEL, GEMINI_STREAM, GEMINI_INCLUDE_THOUGHTS,
    GEMINI_THINKING_BUDGET, GEMINI_TIMEOUT, GEMINI_MAX_TOKENS, APPID
)
from utils import (
    PipelineLogger, call_gemini_with_retry, save_text_file,
    check_file_exists
)


def run_step4d(output_dir: str, logger: PipelineLogger = None) -> bool:
    """
    执行 Step 4d: 分析美化后的图片，给出进一步增强的具体建议

    Args:
        output_dir: 输出目录（包含之前生成的图片）
        logger: 日志记录器

    Returns:
        是否成功
    """
    if logger is None:
        log_file = os.path.join(output_dir, OUTPUT_FILES["log"])
        logger = PipelineLogger(log_file)

    logger.step("4d", "Analyze Line Chart and Suggest Enhancements")

    # Step 4d 只分析 Line Chart
    image_name = OUTPUT_FILES["beautified_line"]
    desc = "Line Chart"
    step_name = "step4d_analyze_line"

    image_path = os.path.join(output_dir, image_name)
    enhancement_prompt_file = os.path.join(output_dir, "line_beautified_enhancement_prompt.txt")
    short_prompt_file = os.path.join(output_dir, "line_beautified_enhancement_short_prompt.txt")
    generation_prompt_file = os.path.join(output_dir, "line_beautified_generation_prompt.txt")

    logger.info("=" * 50)
    logger.info(f"4.1 Analyzing {desc}...")
    logger.info(f"Input: {image_path}")
    logger.info(f"Enhancement prompt output: {enhancement_prompt_file}")
    logger.info(f"Short prompt output: {short_prompt_file}")
    logger.info(f"Generation prompt output: {generation_prompt_file}")

    # 检查输入文件是否存在
    if not os.path.exists(image_path):
        logger.error(f"Image not found: {image_path}")
        logger.error("Step 4d failed! Input file not found.")
        return False

    # 调用 Gemini API 分析图片
    success, content, reasoning, error = call_gemini_with_retry(
        prompt=PROMPT_ANALYZE_ENHANCE,
        images=[image_path],
        output_path=None,
        logger=logger,
        max_retries=MAX_RETRIES,
        retry_delay=RETRY_DELAY,
        step_name=step_name,
        appid=APPID,
        model=GEMINI_MODEL,
        stream=GEMINI_STREAM,
        include_thoughts=GEMINI_INCLUDE_THOUGHTS,
        thinking_budget=GEMINI_THINKING_BUDGET,
        timeout=GEMINI_TIMEOUT,
        max_tokens=GEMINI_MAX_TOKENS,
    )

    if not success:
        logger.error(f"Failed to analyze {desc}: {error}")
        logger.error("Step 4d failed! Could not analyze line chart.")
        return False

    # 解析 JSON 响应
    try:
        response_json = json.loads(content)
        enhancement_prompt = response_json.get("enhancement_instructions", "")
        short_prompt = response_json.get("short_prompt", "")
        generation_prompt = response_json.get("generation_prompt", "")

        if not all([enhancement_prompt, short_prompt, generation_prompt]):
            logger.error("JSON response missing required fields")
            logger.error("Step 4d failed! Invalid JSON response structure.")
            return False

        # 保存三个文件
        if not save_text_file(enhancement_prompt, enhancement_prompt_file, logger):
            logger.error("Step 4d failed! Could not save enhancement prompt.")
            return False

        if not save_text_file(short_prompt, short_prompt_file, logger):
            logger.error("Step 4d failed! Could not save short prompt.")
            return False

        if not save_text_file(generation_prompt, generation_prompt_file, logger):
            logger.error("Step 4d failed! Could not save generation prompt.")
            return False

        logger.info("=" * 50)
        logger.success(f"Analyzed {desc}: Enhancement prompt saved")
        logger.info(f"Enhancement prompt preview: {enhancement_prompt[:150]}...")
        logger.info(f"Short prompt: {short_prompt}")
        logger.info(f"Generation prompt: {generation_prompt}")
        logger.success("Step 4d completed! Line Chart image analyzed.")

        return True

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON response: {str(e)}")
        logger.error(f"Response content: {content[:500]}")
        logger.error("Step 4d failed! Invalid JSON format.")
        return False


def main():
    parser = argparse.ArgumentParser(description="Step 4d: Analyze Beautified Images and Suggest Enhancements")
    parser.add_argument("--output_dir", "-o", type=str, required=True,
                        help="Output directory containing beautified images")
    args = parser.parse_args()

    # 确保输出目录存在
    os.makedirs(args.output_dir, exist_ok=True)

    success = run_step4d(args.output_dir)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
