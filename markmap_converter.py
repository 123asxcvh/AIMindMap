#!/usr/bin/env python3
"""
PDF思维导图转换器 (异步并行版)
将 Markdown 文件转换为 PDF 思维导图
"""

import asyncio
import subprocess
import tempfile
from pathlib import Path
from typing import Optional, Dict, Any, List
from concurrent.futures import ThreadPoolExecutor
import aiofiles
# 导入配置
from config import OUTPUT_DIR

# 设置正确的输出路径
MARKMAP_OUTPUT_DIR = Path(__file__).parent / "data" / "markmap"

class AsyncPDFMindmapConverter:
    """异步PDF思维导图转换器"""
    def __init__(self, output_dir: str = None, max_workers: int = 4):
        self.output_dir = Path(output_dir or MARKMAP_OUTPUT_DIR)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.max_workers = max_workers
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
        
    async def check_dependencies(self) -> Dict[str, bool]:
        """异步检查依赖"""
        dependencies = {"markmap_cli": False, "playwright": False}
        
        # 异步检查 markmap-cli
        try:
            await asyncio.create_subprocess_exec(
                "npx", "markmap-cli", "--version",
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            dependencies["markmap_cli"] = True
        except:
            pass
        
        # 异步检查 playwright
        try:
            await asyncio.create_subprocess_exec(
                'python', '-c', 'import playwright',
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            dependencies["playwright"] = True
        except:
            # 尝试安装 playwright 浏览器
            try:
                await asyncio.create_subprocess_exec(
                    'playwright', 'install',
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
                dependencies["playwright"] = True
            except:
                pass
        
        return dependencies
    
    async def convert_markdown_to_pdf(self, markdown_file: str, output_file: Optional[str] = None) -> Dict[str, Any]:
        """异步将 Markdown 文件转换为 PDF"""
        markdown_path = Path(markdown_file)
        if not markdown_path.exists():
            raise FileNotFoundError(f"文件不存在: {markdown_file}")
        
        if output_file is None:
            output_file = self.output_dir / f"{markdown_path.stem}.pdf"
        else:
            output_file = Path(output_file)
        
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_html_file = Path(temp_dir) / "temp.html"
            
            # 异步使用 markmap-cli 生成 HTML
            process = await asyncio.create_subprocess_exec(
                "npx", "markmap-cli",
                "--no-open", "--no-toolbar",
                str(markdown_path), "-o", str(temp_html_file),
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            await process.wait()
            
            if process.returncode != 0:
                stderr = await process.stderr.read()
                raise RuntimeError(f"markmap-cli 执行失败: {stderr.decode()}")
            
            # 异步读取HTML内容
            async with aiofiles.open(temp_html_file, 'r', encoding='utf-8') as f:
                html_content = await f.read()
            
            # 异步使用 playwright 生成PDF
            from playwright.async_api import async_playwright
            
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                page = await browser.new_page()
                
                # 设置Sans字体
                await page.add_style_tag(content="""
                    * {
                        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif !important;
                    }
                    body {
                        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif !important;
                    }
                """)
                
                await page.set_content(html_content)
                await page.wait_for_timeout(3000)
                
                pdf_options = {
                    'path': str(output_file),
                    'format': 'A3',
                    'print_background': True,
                    'landscape': True,
                    'margin': {'top': '1cm', 'right': '1cm', 'bottom': '1cm', 'left': '1cm'}
                }
                
                await page.pdf(**pdf_options)
                await browser.close()
        
        return {
            "success": True,
            "input_file": str(markdown_path),
            "output_file": str(output_file),
            "file_size": output_file.stat().st_size
        }

    
    async def batch_convert(self, input_dir: str, pattern: str = "*.md", 
                           max_concurrent: int = None) -> Dict[str, Any]:
        """异步并行批量转换 Markdown 文件为 PDF"""
        input_path = Path(input_dir)
        markdown_files = list(input_path.glob(pattern))
        
        if not markdown_files:
            return {"success": False, "error": "未找到匹配的文件"}
        
        # 设置并发数量
        if max_concurrent is None:
            max_concurrent = min(self.max_workers, len(markdown_files))
        
        # 创建信号量限制并发数
        semaphore = asyncio.Semaphore(max_concurrent)
        
        async def convert_with_semaphore(md_file: Path) -> Dict[str, Any]:
            """带信号量的转换函数"""
            async with semaphore:
                try:
                    result = await self.convert_markdown_to_pdf(str(md_file))
                    return {"file": str(md_file), "result": result, "error": None}
                except Exception as e:
                    return {"file": str(md_file), "result": None, "error": str(e)}
        
        # 并行执行所有转换任务
        tasks = [convert_with_semaphore(md_file) for md_file in markdown_files]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # 统计结果
        success_count = 0
        processed_results = []
        
        for result in results:
            if isinstance(result, Exception):
                processed_results.append({
                    "file": "unknown",
                    "result": None,
                    "error": str(result)
                })
            else:
                processed_results.append(result)
                if result["result"] and result["result"].get("success"):
                    success_count += 1
        
        return {
            "success": success_count > 0,
            "total_files": len(markdown_files),
            "success_count": success_count,
            "failed_count": len(markdown_files) - success_count,
            "results": processed_results
        }
    
    async def convert_single_file(self, markdown_file: str, output_file: Optional[str] = None) -> Dict[str, Any]:
        """异步转换单个文件的便捷方法"""
        return await self.convert_markdown_to_pdf(markdown_file, output_file)
    
    async def get_conversion_progress(self, input_dir: str, pattern: str = "*.md") -> Dict[str, Any]:
        """获取转换进度信息"""
        input_path = Path(input_dir)
        markdown_files = list(input_path.glob(pattern))
        output_files = list(self.output_dir.glob("*.pdf"))
        
        # 计算已转换的文件
        converted_count = 0
        for md_file in markdown_files:
            expected_pdf = self.output_dir / f"{md_file.stem}.pdf"
            if expected_pdf.exists():
                converted_count += 1
        
        return {
            "total_files": len(markdown_files),
            "converted_count": converted_count,
            "remaining_count": len(markdown_files) - converted_count,
            "progress_percentage": (converted_count / len(markdown_files) * 100) if markdown_files else 0
        }
    
    async def cleanup_failed_conversions(self) -> Dict[str, Any]:
        """清理失败的转换文件"""
        output_files = list(self.output_dir.glob("*.pdf"))
        cleaned_count = 0
        
        for pdf_file in output_files:
            # 检查文件大小，如果太小可能是失败的转换
            if pdf_file.stat().st_size < 1024:  # 小于1KB
                try:
                    pdf_file.unlink()
                    cleaned_count += 1
                except:
                    pass
        
        return {
            "cleaned_files": cleaned_count,
            "remaining_files": len(output_files) - cleaned_count
        }
    
    def __del__(self):
        """清理资源"""
        if hasattr(self, 'executor'):
            self.executor.shutdown(wait=False)
    


async def main():
    """异步主函数"""
    converter = AsyncPDFMindmapConverter()
    
    # 检查依赖
    dependencies = await converter.check_dependencies()
    if not dependencies["markmap_cli"]:
        print("缺少 markmap-cli，请运行: npm install -g markmap-cli")
        return
    if not dependencies["playwright"]:
        print("缺少 playwright 浏览器，请运行: playwright install")
        return
    
    # 异步批量转换
    print("开始异步并行转换...")
    result = await converter.batch_convert(str(OUTPUT_DIR))
    
    print(f"转换完成: {result['success_count']}/{result['total_files']}")
    if result.get('failed_count', 0) > 0:
        print(f"失败文件数: {result['failed_count']}")
    print(f"PDF文件已保存到: {MARKMAP_OUTPUT_DIR}")
    
    # 显示详细结果
    for item in result.get('results', []):
        if item.get('error'):
            print(f"❌ {item['file']}: {item['error']}")
        elif item.get('result', {}).get('success'):
            print(f"✅ {item['file']}: 转换成功")


def run_async_main():
    """运行异步主函数的包装器"""
    asyncio.run(main())


if __name__ == "__main__":
    run_async_main()
