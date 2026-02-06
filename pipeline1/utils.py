#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pipeline1 工具模块 - 日志、重试等公共功能
"""

import os
import sys
import time
import json
import functools
from datetime import datetime
from typing import Callable, Any, Optional

# 添加 API 模块路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import GEMINI_API_PATH, NANO_API_PATH

sys.path.insert(0, GEMINI_API_PATH)
sys.path.insert(0, NANO_API_PATH)


class PipelineLogger:
    """Pipeline 日志记录器，同时输出到控制台和文件"""
    
    def __init__(self, log_file: str = None):
        self.log_file = log_file
        if log_file:
            # 确保日志目录存在
            log_dir = os.path.dirname(log_file)
            if log_dir:
                os.makedirs(log_dir, exist_ok=True)
    
    def _get_timestamp(self) -> str:
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _write(self, level: str, message: str):
        timestamp = self._get_timestamp()
        formatted = f"[{timestamp}] [{level}] {message}"
        
        # 输出到控制台
        print(formatted)
        
        # 输出到文件
        if self.log_file:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(formatted + "\n")
    
    def info(self, message: str):
        self._write("INFO", message)
    
    def warning(self, message: str):
        self._write("WARN", message)
    
    def error(self, message: str):
        self._write("ERROR", message)
    
    def success(self, message: str):
        self._write("SUCCESS", message)
    
    def step(self, step_num: int, step_name_or_sub: str = None, step_name: str = None):
        """记录步骤开始

        支持两种调用方式：
        - step(1, "Generate Caption")  # 单个步骤
        - step(4, "b", "Generate Line Chart Code")  # 子步骤（4b）
        """
        separator = "=" * 60
        self._write("STEP", separator)

        # 处理子步骤的情况
        if step_name is not None:
            # step(4, "b", "Name") 格式
            step_label = f"Step {step_num}{step_name_or_sub}: {step_name}"
        else:
            # step(1, "Name") 格式
            step_label = f"Step {step_num}: {step_name_or_sub}"

        self._write("STEP", step_label)
        self._write("STEP", separator)
    
    def progress(self, current: int, total: int, message: str = ""):
        """记录进度"""
        percentage = (current / total) * 100
        bar_length = 30
        filled = int(bar_length * current / total)
        bar = "█" * filled + "░" * (bar_length - filled)
        self._write("PROGRESS", f"[{bar}] {percentage:.1f}% ({current}/{total}) {message}")


def retry_with_logging(
    max_retries: int,
    retry_delay: int,
    logger: PipelineLogger,
    operation_name: str = "Operation"
) -> Callable:
    """
    重试装饰器，带日志记录
    
    Args:
        max_retries: 最大重试次数
        retry_delay: 重试间隔（秒）
        logger: 日志记录器
        operation_name: 操作名称（用于日志）
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_error = None
            
            for attempt in range(1, max_retries + 1):
                try:
                    logger.info(f"{operation_name} - Attempt {attempt}/{max_retries}")
                    result = func(*args, **kwargs)
                    
                    # 检查返回值是否表示成功
                    if isinstance(result, tuple) and len(result) >= 1:
                        if result[0] is True:
                            logger.success(f"{operation_name} - Succeeded on attempt {attempt}")
                            return result
                        else:
                            # API 返回失败
                            error_msg = result[-1] if len(result) > 1 else "Unknown error"
                            logger.warning(f"{operation_name} - Failed: {error_msg}")
                            last_error = error_msg
                    else:
                        # 其他返回类型，认为成功
                        logger.success(f"{operation_name} - Succeeded on attempt {attempt}")
                        return result
                        
                except Exception as e:
                    last_error = str(e)
                    logger.warning(f"{operation_name} - Exception: {last_error}")
                
                if attempt < max_retries:
                    logger.info(f"{operation_name} - Retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
            
            logger.error(f"{operation_name} - All {max_retries} attempts failed. Last error: {last_error}")
            return (False, None, None, f"All {max_retries} attempts failed. Last error: {last_error}")
        
        return wrapper
    return decorator


def save_api_response(
    output_dir: str,
    step_name: str,
    attempt: int,
    request_data: dict,
    response_data: dict,
    logger: PipelineLogger
):
    """
    保存 API 请求和响应的完整信息
    
    Args:
        output_dir: 输出目录
        step_name: 步骤名称
        attempt: 尝试次数
        request_data: 请求数据
        response_data: 响应数据
        logger: 日志记录器
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"api_response_{step_name}_attempt{attempt}_{timestamp}.json"
    filepath = os.path.join(output_dir, filename)
    
    full_data = {
        "timestamp": datetime.now().isoformat(),
        "step_name": step_name,
        "attempt": attempt,
        "request": request_data,
        "response": response_data
    }
    
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(full_data, f, ensure_ascii=False, indent=2)
        logger.info(f"API response saved: {filepath}")
    except Exception as e:
        logger.warning(f"Failed to save API response: {str(e)}")


def call_gemini_with_retry(
    prompt: str,
    images: list,
    output_path: str,
    logger: PipelineLogger,
    max_retries: int,
    retry_delay: int,
    step_name: str = "gemini",
    **kwargs
) -> tuple:
    """
    调用 Gemini API，带重试机制
    
    Args:
        prompt: 提示词
        images: 图片列表
        output_path: 输出路径（用于 API 调用，不用于保存响应）
        logger: 日志记录器
        max_retries: 最大重试次数
        retry_delay: 重试间隔
        step_name: 步骤名称（用于保存响应文件）
        **kwargs: 其他参数传递给 generate_text，必须包含输出目录信息
        
    Returns:
        (success, content, reasoning, error)
    """
    from generate_text import generate_text
    
    last_error = None
    # 从 logger 的日志文件路径推导输出目录
    if logger and logger.log_file:
        output_dir = os.path.dirname(logger.log_file)
    elif output_path:
        output_dir = os.path.dirname(output_path) or "."
    else:
        output_dir = "."
    
    # 记录请求信息（不含图片base64，太大了）
    request_info = {
        "prompt": prompt,
        "images": [img if isinstance(img, str) else "<PIL.Image>" for img in (images or [])],
        "output_path": output_path,
        **{k: v for k, v in kwargs.items() if k != "appid"}  # 不保存 appid
    }
    
    for attempt in range(1, max_retries + 1):
        logger.info(f"Gemini API call - Attempt {attempt}/{max_retries}")
        
        try:
            success, content, reasoning, error = generate_text(
                prompt=prompt,
                images=images,
                output_path=output_path,
                verbose=True,
                **kwargs
            )
            
            # 保存完整的 API 响应
            response_info = {
                "success": success,
                "content": content,
                "reasoning": reasoning,
                "error": error
            }
            save_api_response(output_dir, step_name, attempt, request_info, response_info, logger)
            
            if success:
                logger.success(f"Gemini API call - Succeeded on attempt {attempt}")
                return success, content, reasoning, error
            else:
                last_error = error
                logger.warning(f"Gemini API call - Failed: {error}")
                
        except Exception as e:
            last_error = str(e)
            logger.warning(f"Gemini API call - Exception: {last_error}")
            
            # 保存异常信息
            response_info = {
                "success": False,
                "content": None,
                "reasoning": None,
                "error": last_error,
                "exception": True
            }
            save_api_response(output_dir, step_name, attempt, request_info, response_info, logger)
        
        if attempt < max_retries:
            logger.info(f"Retrying in {retry_delay} seconds...")
            time.sleep(retry_delay)
    
    logger.error(f"Gemini API call - All {max_retries} attempts failed")
    return False, None, None, f"All {max_retries} attempts failed. Last error: {last_error}"


def call_nano_with_retry(
    prompt: str,
    input_image: str,
    output_path: str,
    logger: PipelineLogger,
    max_retries: int,
    retry_delay: int,
    step_name: str = "nano",
    **kwargs
) -> tuple:
    """
    调用 Nano Banana Pro API 进行图片编辑，带重试机制
    
    Args:
        prompt: 编辑提示词
        input_image: 输入图片路径
        output_path: 输出图片路径
        logger: 日志记录器
        max_retries: 最大重试次数
        retry_delay: 重试间隔
        step_name: 步骤名称（用于保存响应文件）
        **kwargs: 其他参数传递给 generate_image
        
    Returns:
        (success, error)
    """
    from generate_images import generate_image
    
    last_error = None
    # 从 logger 的日志文件路径推导输出目录
    if logger and logger.log_file:
        output_dir = os.path.dirname(logger.log_file)
    elif output_path:
        output_dir = os.path.dirname(output_path) or "."
    else:
        output_dir = "."
    
    # 记录请求信息
    request_info = {
        "prompt": prompt,
        "input_image": input_image,
        "output_path": output_path,
        **{k: v for k, v in kwargs.items() if k != "appid"}  # 不保存 appid
    }
    
    for attempt in range(1, max_retries + 1):
        logger.info(f"Nano API call - Attempt {attempt}/{max_retries}")
        
        try:
            success, error = generate_image(
                prompt=prompt,
                output_path=output_path,
                input_image=input_image,
                verbose=True,
                **kwargs
            )
            
            # 保存完整的 API 响应
            response_info = {
                "success": success,
                "error": error,
                "output_exists": os.path.exists(output_path) if output_path else False
            }
            save_api_response(output_dir, step_name, attempt, request_info, response_info, logger)
            
            if success:
                logger.success(f"Nano API call - Succeeded on attempt {attempt}")
                return success, error
            else:
                last_error = error
                logger.warning(f"Nano API call - Failed: {error}")
                
        except Exception as e:
            last_error = str(e)
            logger.warning(f"Nano API call - Exception: {last_error}")
            
            # 保存异常信息
            response_info = {
                "success": False,
                "error": last_error,
                "exception": True
            }
            save_api_response(output_dir, step_name, attempt, request_info, response_info, logger)
        
        if attempt < max_retries:
            logger.info(f"Retrying in {retry_delay} seconds...")
            time.sleep(retry_delay)
    
    logger.error(f"Nano API call - All {max_retries} attempts failed")
    return False, f"All {max_retries} attempts failed. Last error: {last_error}"


def extract_code_from_response(content: str, code_type: str = "python") -> str:
    """
    从 LLM 响应中提取代码块
    
    Args:
        content: LLM 响应内容
        code_type: 代码类型 ("python", "html")
        
    Returns:
        提取的代码字符串
    """
    import re
    
    # 尝试提取 markdown 代码块
    patterns = [
        rf"```{code_type}\n(.*?)```",
        rf"```{code_type.lower()}\n(.*?)```",
        r"```\n(.*?)```",
        rf"```(.*?)```",
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, content, re.DOTALL | re.IGNORECASE)
        if matches:
            return matches[0].strip()
    
    # 如果没有代码块标记，返回原内容（可能直接是代码）
    return content.strip()


def save_text_file(content: str, file_path: str, logger: PipelineLogger):
    """保存文本文件"""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        logger.info(f"Saved: {file_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to save {file_path}: {str(e)}")
        return False


def check_file_exists(file_path: str, logger: PipelineLogger) -> bool:
    """检查文件是否存在"""
    if os.path.exists(file_path):
        logger.info(f"File exists: {file_path}")
        return True
    else:
        logger.error(f"File not found: {file_path}")
        return False
