#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step 2b: 执行条形图代码生成图片
"""

import os
import sys
import argparse
import subprocess
import tempfile

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import OUTPUT_FILES
from utils import PipelineLogger, check_file_exists


def execute_python_code(code_file: str, output_image: str, logger: PipelineLogger) -> bool:
    """
    执行 Python 代码生成图片
    """
    logger.info(f"Executing Python code: {code_file}")
    
    # 读取代码
    try:
        with open(code_file, "r", encoding="utf-8") as f:
            code = f.read()
    except Exception as e:
        logger.error(f"Failed to read code file: {str(e)}")
        return False
    
    # 在代码开头添加输出路径定义
    code_prefix = f'''import os
OUTPUT_PATH = "{output_image}"
os.makedirs(os.path.dirname(OUTPUT_PATH) if os.path.dirname(OUTPUT_PATH) else ".", exist_ok=True)
'''
    
    # 移除原来的 OUTPUT_PATH 定义（如果有）
    lines = code.split('\n')
    new_lines = []
    for line in lines:
        if line.strip().startswith('OUTPUT_PATH'):
            continue
        new_lines.append(line)
    code = '\n'.join(new_lines)
    
    # 合并代码
    full_code = code_prefix + code
    
    # 写入临时文件执行
    output_dir = os.path.dirname(output_image)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
        f.write(full_code)
        temp_file = f.name
    
    try:
        result = subprocess.run(
            [sys.executable, temp_file],
            capture_output=True,
            text=True,
            timeout=60,
            cwd=output_dir if output_dir else "."
        )
        
        if result.returncode != 0:
            logger.error(f"Code execution failed:")
            logger.error(f"STDOUT: {result.stdout}")
            logger.error(f"STDERR: {result.stderr}")
            return False
        
        if os.path.exists(output_image):
            logger.success(f"Generated image: {output_image}")
            return True
        else:
            logger.error(f"Output image not found: {output_image}")
            logger.error(f"STDOUT: {result.stdout}")
            return False
            
    except subprocess.TimeoutExpired:
        logger.error("Code execution timed out")
        return False
    except Exception as e:
        logger.error(f"Code execution error: {str(e)}")
        return False
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)


def run_step2b(output_dir: str, logger: PipelineLogger = None) -> bool:
    """
    执行 Step 2b: 执行条形图代码
    """
    if logger is None:
        log_file = os.path.join(output_dir, OUTPUT_FILES["log"])
        logger = PipelineLogger(log_file)
    
    logger.step("2b", "Execute Bar Chart Code")
    
    bar_code = os.path.join(output_dir, OUTPUT_FILES["code_bar"])
    bar_output = os.path.join(output_dir, OUTPUT_FILES["code_bar_exec"])
    
    logger.info(f"Code file: {bar_code}")
    logger.info(f"Output image: {bar_output}")
    
    if not check_file_exists(bar_code, logger):
        logger.error("Bar chart code not found")
        return False
    
    if execute_python_code(bar_code, bar_output, logger):
        logger.success(f"Step 5a completed! Bar chart saved to: {bar_output}")
        return True
    else:
        logger.error("Step 5a failed!")
        return False


def main():
    parser = argparse.ArgumentParser(description="Step 2b: Execute Bar Chart Code")
    parser.add_argument("--output_dir", "-o", type=str, required=True,
                        help="Output directory (where code files are located)")
    args = parser.parse_args()
    
    success = run_step2b(args.output_dir)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
