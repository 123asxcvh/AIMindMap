
# -*- coding: utf-8 -*-
"""
Mindmap Generator - 简化版
异步PDF文档智能分析工具，生成思维导图
"""

import asyncio
import aiofiles
import httpx
import fitz
from pathlib import Path
import time
import re
from typing import Optional, List, Dict, Tuple
import sys
from tqdm.asyncio import tqdm

from config import *
from config import api_rotation_manager, cache_manager


# --- 优化的 Async PDF Processor ---
class AsyncPDFProcessor:
    """异步PDF处理器，高效、安全地调用API"""
    def __init__(self, model_name: str):
        self.cache_manager = cache_manager  # 使用全局缓存管理器
        self.rotation_manager = api_rotation_manager  # 使用全局API轮换管理器
        self.model_name = model_name
        self.http_client: Optional[httpx.AsyncClient] = None
        self._client_lock = asyncio.Lock()  # 添加锁来保护HTTP客户端
    
    async def __aenter__(self):
        """异步上下文管理器入口，创建长期存在的HTTP客户端"""
        self.http_client = httpx.AsyncClient(timeout=httpx.Timeout(HTTP_TIMEOUT))
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """异步上下文管理器出口，关闭客户端"""
        if self.http_client:
            await self.http_client.aclose()

    def get_page_text(self, pdf_document: fitz.Document, page_num: int) -> str:
        """从PDF页面提取并清理文本"""
        page = pdf_document[page_num]
        text = page.get_text()
        return re.sub(r'\s+', ' ', text).strip()

    async def _call_gemini_api(self, messages: List[Dict[str, str]]) -> str:
        """调用Gemini API"""
        key_info = await self.rotation_manager.get_next_key_info()
        api_key, base_url = key_info
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        request_body = {
            "model": self.model_name, 
            "messages": messages, 
            "temperature": API_TEMPERATURE
        }
        
        # 使用锁保护HTTP客户端操作
        async with self._client_lock:
            # 确保HTTP客户端可用，如果关闭则重新创建
            if not self.http_client or self.http_client.is_closed:
                if self.http_client:
                    await self.http_client.aclose()
                self.http_client = httpx.AsyncClient(timeout=httpx.Timeout(HTTP_TIMEOUT))
            
            try:
                response = await self.http_client.post(f"{base_url}/chat/completions", json=request_body, headers=headers)
                response.raise_for_status()
                content = response.json()["choices"][0]["message"]["content"]
                return content.strip()
            except Exception as e:
                # 如果请求失败，重新创建客户端
                if self.http_client:
                    await self.http_client.aclose()
                self.http_client = httpx.AsyncClient(timeout=httpx.Timeout(HTTP_TIMEOUT))
                raise e

    async def _process_window(self, pdf_path: Path, page_texts: List[str], start_page: int, end_page: int) -> str:
        """处理单个页面窗口"""
        analysis_result = await self.cache_manager.get_from_cache(pdf_path, start_page, end_page)
        
        if not analysis_result:
            content_parts = [page_texts[i] for i in range(start_page, end_page) if i < len(page_texts) and page_texts[i]]
            prompt = ANALYSIS_PROMPT("\n\n".join(content_parts))
            messages = [{"role": "system", "content": SYSTEM_ROLE}, {"role": "user", "content": prompt}]
            response = await self._call_gemini_api(messages)
            await self.cache_manager.save_to_cache(pdf_path, start_page, end_page, response)
            analysis_result = response

        return analysis_result

    async def process_pdf(self, pdf_path: Path, output_dir: Path, pages_per_window: int):
        """完整处理单个PDF文件"""
        # 先获取PDF页数
        pdf_document = fitz.open(pdf_path)
        total_pages = pdf_document.page_count
        windows = self.split_into_windows(total_pages, pages_per_window)
        
        # 检查是否已有完整缓存
        cache_data = await self.cache_manager.get_book_cache(pdf_path)
        if cache_data:
            # 检查缓存是否完整（包含所有窗口）
            all_cached = True
            for start_page, end_page in windows:
                window_key = self.cache_manager.get_window_key(start_page, end_page)
                if window_key not in cache_data:
                    all_cached = False
                    break
            
            if all_cached:
                print(f"📚 发现完整缓存: {pdf_path.name}")
                # 从缓存中提取所有结果
                results = []
                for start_page, end_page in windows:
                    window_key = self.cache_manager.get_window_key(start_page, end_page)
                    result = cache_data.get(window_key, "")
                    results.append(result)
                
                # 直接合并并保存结果
                await self._merge_and_save_results(pdf_path, output_dir, results, windows)
                pdf_document.close()
                return
        
        # 如果没有完整缓存，正常处理
        print(f"🔄 开始处理: {pdf_path.name}")
        page_texts = [self.get_page_text(pdf_document, i) for i in range(total_pages)]
        
        # 使用信号量控制并发数
        semaphore = asyncio.Semaphore(MAX_CONCURRENCY)
        
        async def process_with_semaphore(start, end):
            """处理单个窗口的包装函数"""
            async with semaphore:
                return await self._process_window(pdf_path, page_texts, start, end)

        # 创建所有任务
        tasks = [process_with_semaphore(start, end) for start, end in windows]
        
        # 使用优化的进度条和并发处理
        from tqdm.asyncio import tqdm_asyncio
        results = await tqdm_asyncio.gather(
            *tasks, 
            desc=f"📄 处理 {pdf_path.name}"
        )
        
        # 合并所有结果为一个文件
        await self._merge_and_save_results(pdf_path, output_dir, results, windows)
        
        # 关闭PDF文档
        pdf_document.close()

    async def _merge_and_save_results(self, pdf_path: Path, output_dir: Path, results: List[str], windows: List[Tuple[int, int]]):
        """合并所有分析结果并保存为单个文件"""
        merged_content = []
        
        # 添加标题
        if results and results[0]:
            first_line = results[0].split('\n')[0]
            if first_line.startswith('# '):
                merged_content.append(first_line)
                merged_content.append("")
        
        # 合并所有结果
        for result, (start_page, end_page) in zip(results, windows):
            if result:
                merged_content.append(f"## 第{start_page + 1}-{end_page}页内容")
                merged_content.append("")
                
                # 跳过第一个标题行
                lines = result.split('\n')
                content_lines = [line for line in lines[1:] if line.strip()]
                merged_content.extend(content_lines)
                merged_content.extend(["", "---", ""])
        
        # 保存文件
        output_filename = f"{pdf_path.stem}.md"
        async with aiofiles.open(output_dir / output_filename, "w", encoding="utf-8") as f:
            await f.write('\n'.join(merged_content))

    def split_into_windows(self, total_pages: int, pages_per_window: int) -> List[Tuple[int, int]]:
        """按固定页数对PDF进行分块"""
        return [(i, min(i + pages_per_window, total_pages)) for i in range(0, total_pages, pages_per_window)]

def get_default_config() -> Tuple:
    """获取默认配置参数"""
    return Path(INPUT_DIR), Path(OUTPUT_DIR), PAGES_PER_WINDOW, MODEL_NAME

async def main():
    """主函数 - 处理PDF文件"""
    input_path, output_path, pages_per_window, model_name = get_default_config()
    
    pdf_files = [input_path] if input_path.is_file() and input_path.suffix.lower() == '.pdf' else sorted(list(input_path.glob('*.pdf')))
    
    async with AsyncPDFProcessor(model_name) as processor:
        tasks = [processor.process_pdf(pdf_path, output_path, pages_per_window) for pdf_path in pdf_files]
        await tqdm.gather(*tasks, desc="📚 处理PDF文件")

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())
