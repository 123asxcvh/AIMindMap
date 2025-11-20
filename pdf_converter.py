#!/usr/bin/env python3
"""
PDF转换器启动脚本
检查路径并运行mark2pdf转换
"""

import os
import sys
import subprocess
from pathlib import Path

def check_paths():
    """检查输入和输出路径"""
    input_path = Path("/Users/alexwood/Desktop/python/网页App/mindmap_generator/data/output")
    output_path = Path("/Users/alexwood/Desktop/python/网页App/mindmap_generator/data/pdf")
    
    print("🔍 检查路径...")
    
    # 检查输入路径
    if not input_path.exists():
        print(f"❌ 输入路径不存在: {input_path}")
        print(f"   请确保markdown文件位于: {input_path}")
        return False
    else:
        print(f"✅ 输入路径存在: {input_path}")
    
    # 检查输出路径
    if not output_path.exists():
        print(f"⚠️  输出路径不存在，将创建: {output_path}")
        output_path.mkdir(parents=True, exist_ok=True)
        print(f"✅ 输出路径已创建: {output_path}")
    else:
        print(f"✅ 输出路径存在: {output_path}")
    
    # 统计markdown文件数量
    md_files = list(input_path.glob("*.md"))
    print(f"📄 找到 {len(md_files)} 个markdown文件")
    
    if len(md_files) == 0:
        print("❌ 没有找到markdown文件")
        return False
    
    return True

def update_config():
    """更新配置文件"""
    config_path = Path(__file__).parent / "mark2pdf" / "config.json"
    
    config = {
        "input": {
            "path": "/Users/alexwood/Desktop/python/网页App/mindmap_generator/data/output",
            "extensions": [".md"]
        },
        "output": {
            "path": "/Users/alexwood/Desktop/python/网页App/mindmap_generator/data/pdf",
            "createDirIfNotExist": True,
            "maintainDirStructure": True
        },
        "options": {
            "concurrent": 4,
            "timeout": 60000,
            "format": "A3",
            "orientation": "landscape"
        },
        "features": {
            "incremental": False
        }
    }
    
    import json
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"✅ 配置文件已更新: {config_path}")

def run_conversion():
    """运行转换"""
    print("\n🚀 开始转换...")
    
    try:
        # 切换到mark2pdf目录
        mark2pdf_dir = Path(__file__).parent / "mark2pdf"
        os.chdir(mark2pdf_dir)
        
        # 运行转换
        result = subprocess.run(
            ["pnpm", "run", "start"],
            capture_output=True,
            text=True,
            timeout=300  # 5分钟超时
        )
        
        if result.returncode == 0:
            print("✅ 转换完成!")
            print(result.stdout)
        else:
            print("❌ 转换失败!")
            print("错误输出:", result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ 转换超时!")
        return False
    except Exception as e:
        print(f"❌ 运行错误: {e}")
        return False
    
    return True

def main():
    """主函数"""
    print("=" * 60)
    print("📚 PDF转换器启动脚本")
    print("=" * 60)
    
    # 检查路径
    if not check_paths():
        print("\n❌ 路径检查失败，退出")
        sys.exit(1)
    
    # 更新配置
    print("\n⚙️  更新配置文件...")
    update_config()
    
    # 运行转换
    if run_conversion():
        print("\n🎉 所有操作完成!")
        print("📁 PDF文件已保存到: /Users/alexwood/Desktop/python/网页App/mindmap_generator/data/pdf")
    else:
        print("\n❌ 转换失败!")
        sys.exit(1)

if __name__ == "__main__":
    main()