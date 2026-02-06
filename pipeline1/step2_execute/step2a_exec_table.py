#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step 2a: 渲染 HTML 表格为图片
"""

import os
import sys
import argparse

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import OUTPUT_FILES
from utils import PipelineLogger, check_file_exists


def render_html_to_image(html_file: str, output_image: str, logger: PipelineLogger) -> bool:
    """
    将 HTML 渲染为图片
    """
    logger.info(f"Rendering HTML to image: {html_file}")
    
    # 方法 1: 尝试使用 playwright
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(f"file://{os.path.abspath(html_file)}")
            page.wait_for_load_state("networkidle")
            page.screenshot(path=output_image, full_page=True)
            browser.close()
            
        logger.success(f"Generated image using playwright: {output_image}")
        return True
        
    except ImportError:
        logger.warning("playwright not available, trying alternative methods...")
    except Exception as e:
        logger.warning(f"playwright failed: {str(e)}, trying alternative methods...")
    
    # 方法 2: 尝试使用 imgkit
    try:
        import imgkit
        imgkit.from_file(html_file, output_image)
        logger.success(f"Generated image using imgkit: {output_image}")
        return True
    except ImportError:
        logger.warning("imgkit not available, trying alternative methods...")
    except Exception as e:
        logger.warning(f"imgkit failed: {str(e)}, trying alternative methods...")
    
    # 方法 3: 尝试使用 selenium
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(f"file://{os.path.abspath(html_file)}")
        driver.save_screenshot(output_image)
        driver.quit()
        
        logger.success(f"Generated image using selenium: {output_image}")
        return True
    except ImportError:
        logger.warning("selenium not available")
    except Exception as e:
        logger.warning(f"selenium failed: {str(e)}")
    
    # 方法 4: 创建占位图片
    logger.warning("All HTML rendering methods failed. Creating placeholder image.")
    try:
        from PIL import Image, ImageDraw
        
        img = Image.new('RGB', (800, 600), color='white')
        draw = ImageDraw.Draw(img)
        text = f"HTML Table Rendering\n(Requires playwright/imgkit/selenium)\n\nPlease view the HTML file directly:\n{os.path.basename(html_file)}"
        draw.text((50, 50), text, fill='black')
        img.save(output_image)
        
        logger.warning(f"Created placeholder image: {output_image}")
        return True
    except Exception as e:
        logger.error(f"Failed to create placeholder image: {str(e)}")
        return False


def run_step2a(output_dir: str, logger: PipelineLogger = None) -> bool:
    """
    执行 Step 2a: 渲染 HTML 表格
    """
    if logger is None:
        log_file = os.path.join(output_dir, OUTPUT_FILES["log"])
        logger = PipelineLogger(log_file)
    
    logger.step("2a", "Execute Table Code")
    
    html_code = os.path.join(output_dir, OUTPUT_FILES["code_table"])
    table_output = os.path.join(output_dir, OUTPUT_FILES["code_table_exec"])
    
    logger.info(f"HTML file: {html_code}")
    logger.info(f"Output image: {table_output}")
    
    if not check_file_exists(html_code, logger):
        logger.error("HTML table code not found")
        return False
    
    if render_html_to_image(html_code, table_output, logger):
        logger.success(f"Step 5c completed! Table image saved to: {table_output}")
        return True
    else:
        logger.error("Step 5c failed!")
        return False


def main():
    parser = argparse.ArgumentParser(description="Step 2a: Render HTML Table to Image")
    parser.add_argument("--output_dir", "-o", type=str, required=True,
                        help="Output directory (where HTML file is located)")
    args = parser.parse_args()
    
    success = run_step2a(args.output_dir)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
