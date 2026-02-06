#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step 3d: 使用 Nano Banana Pro 美化生成的图片
"""

import os
import sys
import argparse

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    PROMPT_BEAUTIFY, PROMPT_BEAUTIFY_TABLE, OUTPUT_FILES, MAX_RETRIES, RETRY_DELAY,
    NANO_ASPECT_RATIO, NANO_IMAGE_SIZE, APPID, QUERY_INTERVAL, MAX_QUERY_RETRIES
)
from utils import PipelineLogger, call_nano_with_retry, check_file_exists


def run_step3d(output_dir: str, logger: PipelineLogger = None) -> bool:
    """
    执行 Step 3d: 美化图片
    
    Args:
        output_dir: 输出目录（也是输入图片所在目录）
        logger: 日志记录器
        
    Returns:
        是否成功
    """
    if logger is None:
        log_file = os.path.join(output_dir, OUTPUT_FILES["log"])
        logger = PipelineLogger(log_file)
    
    logger.step("3d", "Beautify Line Chart")
    
    # Step 3d 只处理 Line Chart
    input_name = OUTPUT_FILES["code_line_exec"]
    output_name = OUTPUT_FILES["beautified_line"]
    desc = "Line Chart"
    step_name = "step3d_beautify_line"
    prompt = PROMPT_BEAUTIFY
    
    input_path = os.path.join(output_dir, input_name)
    output_path = os.path.join(output_dir, output_name)
    
    logger.info("=" * 40)
    logger.info(f"3.1 Beautifying {desc}...")
    logger.info(f"Input: {input_path}")
    logger.info(f"Output: {output_path}")
        
    # 检查输入文件是否存在
    if not os.path.exists(input_path):
        logger.error(f"Input image not found: {input_path}")
        logger.error("Step 3d failed! Input file not found.")
        return False
        
    # 调用 Nano API 美化图片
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
        
    # 总结
    logger.info("=" * 40)
    if success:
        logger.success(f"Beautified {desc}: {output_path}")
        logger.success("Step 3d completed! Line Chart image beautified.")
        return True
    else:
        logger.error(f"Failed to beautify {desc}: {error}")
        logger.error("Step 3d failed! Could not beautify line chart.")
        return False


def main():
    parser = argparse.ArgumentParser(description="Step 3d: Beautify Generated Images")
    parser.add_argument("--output_dir", "-o", type=str, required=True,
                        help="Output directory (where generated images are located)")
    args = parser.parse_args()
    
    success = run_step3d(args.output_dir)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
