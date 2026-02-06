#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step 1a: 使用 Gemini 生成 HTML 表格代码
"""

import os
import sys
import argparse
import json

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    PROMPT_TABLE_HTML, OUTPUT_FILES, MAX_RETRIES, RETRY_DELAY,
    GEMINI_MODEL, GEMINI_STREAM, GEMINI_INCLUDE_THOUGHTS,
    GEMINI_THINKING_BUDGET, GEMINI_TIMEOUT, GEMINI_MAX_TOKENS, APPID
)
from utils import (
    PipelineLogger, call_gemini_with_retry, save_text_file, 
    check_file_exists, extract_code_from_response
)


def run_step1a(input_image: str, output_dir: str, logger: PipelineLogger = None) -> bool:
    """
    执行 Step 1a: 生成 HTML 表格代码
    
    Args:
        input_image: 输入图片路径
        output_dir: 输出目录
        logger: 日志记录器
        
    Returns:
        是否成功
    """
    if logger is None:
        log_file = os.path.join(output_dir, OUTPUT_FILES["log"])
        logger = PipelineLogger(log_file)
    
    logger.step("1a", "Generate HTML Table Code")
    
    # 检查输入文件
    if not check_file_exists(input_image, logger):
        return False
    
    # 输出路径
    code_file = os.path.join(output_dir, OUTPUT_FILES["code_table"])
    feasibility_file = os.path.join(output_dir, "step1a_feasibility.txt")
    
    logger.info(f"Input image: {input_image}")
    logger.info(f"Output code: {code_file}")
    
    # 调用 Gemini API
    success, content, reasoning, error = call_gemini_with_retry(
        prompt=PROMPT_TABLE_HTML,
        images=[input_image],
        output_path=None,
        logger=logger,
        max_retries=MAX_RETRIES,
        retry_delay=RETRY_DELAY,
        step_name="step1a_code_table",
        appid=APPID,
        model=GEMINI_MODEL,
        stream=GEMINI_STREAM,
        include_thoughts=GEMINI_INCLUDE_THOUGHTS,
        thinking_budget=GEMINI_THINKING_BUDGET,
        timeout=GEMINI_TIMEOUT,
        max_tokens=GEMINI_MAX_TOKENS,
    )
    
    if not success:
        logger.error(f"Failed to generate HTML code: {error}")
        logger.error("Step 1a failed! Could not call Gemini API.")
        return False
    
    # 解析 JSON 响应
    try:
        response_json = json.loads(content)
        feasibility = response_json.get("feasibility", "NO")
        code = response_json.get("code", "")
    
        logger.info(f"Feasibility: {feasibility}")
    
        # 保存可行性判断结果到文件
        try:
            with open(feasibility_file, 'w', encoding='utf-8') as f:
                f.write(feasibility.upper())
            logger.info(f"Feasibility result saved to: {feasibility_file}")
        except Exception as e:
            logger.error(f"Failed to save feasibility file: {str(e)}")

        # 检查可行性
        if feasibility.upper() != "YES":
            logger.warning(f"Feasibility check failed for HTML table conversion: {feasibility}")
            logger.warning("This chart cannot be properly converted to a data table.")
            logger.warning("Step 1a failed! Chart not suitable for table conversion.")
            return False
    
        if not code or code.strip() == "":
            logger.error("No code generated in JSON response")
            logger.error("Step 1a failed! Empty code in response.")
            return False

        # 保存代码
        if not save_text_file(code, code_file, logger):
            logger.error("Step 1a failed! Could not save HTML code.")
            return False

        logger.success(f"Step 1a completed! HTML code saved to: {code_file}")
        logger.info(f"Feasibility file saved to: {feasibility_file}")
        logger.info(f"Code preview: {code[:200]}...")

        return True

    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON response: {str(e)}")
        logger.error(f"Response content: {content[:500]}")
        logger.error("Step 1a failed! Invalid JSON format.")
        return False


def main():
    parser = argparse.ArgumentParser(description="Step 1a: Generate HTML Table Code")
    parser.add_argument("--input", "-i", type=str, required=True,
                        help="Input image path")
    parser.add_argument("--output_dir", "-o", type=str, required=True,
                        help="Output directory")
    args = parser.parse_args()
    
    # 确保输出目录存在
    os.makedirs(args.output_dir, exist_ok=True)
    
    success = run_step1a(args.input, args.output_dir)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
