#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step 5d: 使用 Nano Banana Pro 根据 Gemini 的分析建议进一步编辑和增强图片
"""

import os
import sys
import argparse
import json

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    OUTPUT_FILES, MAX_RETRIES, RETRY_DELAY,
    NANO_ASPECT_RATIO, NANO_IMAGE_SIZE, APPID, QUERY_INTERVAL, MAX_QUERY_RETRIES
)
from utils import PipelineLogger, call_nano_with_retry, check_file_exists


def run_step5d(output_dir: str, logger: PipelineLogger = None) -> bool:
    """
    执行 Step 5d: 根据 Gemini 分析建议，使用 Nano 进一步增强图片

    Args:
        output_dir: 输出目录
        logger: 日志记录器

    Returns:
        是否成功
    """
    if logger is None:
        log_file = os.path.join(output_dir, OUTPUT_FILES["log"])
        logger = PipelineLogger(log_file)

    logger.step("5d", "Enhance Line Chart with Patterns/Visuals")

    # Step 5d 只增强 Line Chart
    input_name = OUTPUT_FILES["beautified_line"]
    output_name = OUTPUT_FILES["enhanced_line"]
    desc = "Line Chart"
    step_name = "step5d_enhance_line"

    input_path = os.path.join(output_dir, input_name)
    output_path = os.path.join(output_dir, output_name)

    logger.info("=" * 50)
    logger.info(f"5.1 Enhancing {desc} with patterns/visuals...")
    logger.info(f"Input: {input_path}")
    logger.info(f"Output: {output_path}")

    # 检查输入文件是否存在
    if not os.path.exists(input_path):
        logger.error(f"Input image not found: {input_path}")
        logger.error("Step 5d failed! Input file not found.")
        return False

        # 尝试加载 Step 4d 的剂强提示词（仅读取第一个 prompt）
    enhancement_prompt_file = os.path.join(output_dir, "line_beautified_enhancement_prompt.txt")

    if os.path.exists(enhancement_prompt_file):
        try:
            with open(enhancement_prompt_file, "r", encoding="utf-8") as f:
                prompt = f.read().strip()
            logger.info(f"Loaded enhancement prompt from: {enhancement_prompt_file}")
            logger.info(f"Using enhancement prompt (length: {len(prompt)} chars)")
        except Exception as e:
            logger.warning(f"Failed to load enhancement prompt: {str(e)}")
            prompt = f"""This is a {desc.lower()} image. Further enhance and beautify it to make it more visually appealing and engaging by:

1. Adding subtle patterns or textures that complement the visualization
2. Enhancing colors with more vibrant, harmonious tones
3. Adding visual elements that make the chart more interesting (e.g., icons, gradients, shadows)
4. Improving overall visual impact while preserving data accuracy
5. Making it suitable for professional presentations or publications

Keep all original data and labels intact and readable."""
    else:
        logger.warning(f"Enhancement prompt file not found: {enhancement_prompt_file}")
        logger.info("Using generic enhancement prompts...")
        prompt = f"""This is a {desc.lower()} image. Further enhance and beautify it to make it more visually appealing and engaging by:

1. Adding subtle patterns or textures that complement the visualization
2. Enhancing colors with more vibrant, harmonious tones
3. Adding visual elements that make the chart more interesting (e.g., icons, gradients, shadows)
4. Improving overall visual impact while preserving data accuracy
5. Making it suitable for professional presentations or publications

Keep all original data and labels intact and readable."""

    # 调用 Nano API 进一步增强图片
    success, error = call_nano_with_retry(
        prompt=prompt,
        input_image=input_path,
        output_path=output_path,
        logger=logger,
        max_retries=MAX_RETRIES,
        retry_delay=RETRY_DELAY,
        step_name=step_name,
        appid=APPID,
        aspect_ratio=NANO_ASPECT_RATIO,
        image_size=NANO_IMAGE_SIZE,
        query_interval=QUERY_INTERVAL,
        max_query_retries=MAX_QUERY_RETRIES,
    )

    logger.info("=" * 50)
    if success:
        logger.success(f"Enhanced {desc}: {output_path}")
        logger.success("Step 5d completed! Line Chart image enhanced.")
        return True
    else:
        logger.error(f"Failed to enhance {desc}: {error}")
        logger.error("Step 5d failed! Could not enhance line chart.")
        return False


def main():
    parser = argparse.ArgumentParser(description="Step 5d: Enhance Images Based on Gemini Analysis")
    parser.add_argument("--output_dir", "-o", type=str, required=True,
                        help="Output directory containing images to enhance")
    args = parser.parse_args()

    # 确保输出目录存在
    os.makedirs(args.output_dir, exist_ok=True)

    success = run_step5d(args.output_dir)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
