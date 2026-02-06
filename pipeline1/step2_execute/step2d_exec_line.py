#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step 2d: 执行折线图代码生成图片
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
        logger.error(f"Code execution timeout (60 seconds)")
        return False
    except Exception as e:
        logger.error(f"Code execution error: {str(e)}")
        return False
    finally:
        # 清理临时文件
        try:
            os.unlink(temp_file)
        except:
            pass


def run_step2d(output_dir: str, logger: PipelineLogger = None) -> bool:
    """
    执行 Step 2d: 执行折线图代码

    Args:
        output_dir: 输出目录
        logger: 日志记录器

    Returns:
        是否成功
    """
    if logger is None:
        log_file = os.path.join(output_dir, OUTPUT_FILES["log"])
        logger = PipelineLogger(log_file)

    logger.step("2d", "Execute Line Chart Code")

    # 检查输入文件
    code_file = os.path.join(output_dir, OUTPUT_FILES["code_line"])
    output_image = os.path.join(output_dir, OUTPUT_FILES["code_line_exec"])

    if not check_file_exists(code_file, logger):
        return False

    logger.info(f"Output image path: {output_image}")

    # 执行代码
    if not execute_python_code(code_file, output_image, logger):
        return False

    logger.success(f"Step 5d completed! Line chart generated: {output_image}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Step 2d: Execute Line Chart Code")
    parser.add_argument("--output_dir", "-o", type=str, required=True,
                        help="Output directory containing code_line.py")
    args = parser.parse_args()

    # 确保输出目录存在
    os.makedirs(args.output_dir, exist_ok=True)

    success = run_step2d(args.output_dir)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
