# mark2pdf

一个功能强大的 Markdown 转 PDF 工具，支持批量转换和 PDF 合并功能。基于 Node.js 构建，提供高度可配置的文档转换解决方案。

## ✨ 主要特性

- 🚀 批量转换 Markdown 文件为 PDF
- 🌐 支持 HTML 文件转换为 PDF
- 📦 支持 PDF 文件合并
- 🎯 灵活的配置选项
- 📁 保持原始目录结构
- 🔄 并发处理提升效率
- 🎨 自定义 PDF 样式和布局
- 📊 详细的转换日志
- 🔍 智能文件过滤
- 🛡️ 健壮的错误处理机制
- 🧠 内存使用监控
- 🔒 完整的路径验证和安全检查
- 🧪 全面的单元测试和集成测试
- 📝 详细的类型定义和文档
- 🌏 完整的中文字体支持
- 🔤 HTML 实体编码自动解码

## 🚀 快速开始

### 环境要求

- Node.js >= 16.15.0
- pnpm (推荐) 或 npm

### 安装

```bash
# 进入项目目录
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"

# 安装依赖
pnpm install

# 构建项目
pnpm run build
```

### 基本使用

#### 转换 Markdown 文件为 PDF
```bash
# 使用默认配置转换当前目录的 markdown 文件
node dist/bin/mark2pdf.js convert

# 指定输入输出目录
node dist/bin/mark2pdf.js convert -i "../markdown" -o "../pdf"

# 启用详细输出查看转换过程
node dist/bin/mark2pdf.js convert --verbose

# 设置并发数和超时时间
node dist/bin/mark2pdf.js convert --concurrent 3 --timeout 30000
```

#### 转换 HTML 文件为 PDF
```bash
# 转换 HTML 文件
node dist/bin/mark2pdf.js html -i "../html" -o "../pdf"

# 自定义页面边距
node dist/bin/mark2pdf.js html --margin-top "2cm" --margin-bottom "1cm"
```

#### 合并 PDF 文件
```bash
# 合并 PDF 文件
node dist/bin/mark2pdf.js merge -i "../pdf" -o "../merged"

# 启用文件排序和压缩
node dist/bin/mark2pdf.js merge --sort-enabled true --compression-enabled true
```

#### 便捷脚本使用
```bash
# 使用项目根目录的转换脚本
cd "/Users/alexwood/Desktop/python/网页App/z哥"
./convert_markdown_to_pdf.sh

# 测试字体效果
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"
./test_font.sh
```

#### 开发环境使用
```bash
# 运行测试
pnpm test

# 类型检查
pnpm run type-check

# 构建项目
pnpm run build
```

## 🎯 实际项目使用指南

### 项目概述

本项目专门用于将 Z哥直播分析报告的 Markdown 文件转换为 PDF 格式，支持批量转换和文件合并功能。

### 快速开始

#### 1. 转换所有分析报告
```bash
# 方法1：使用便捷脚本（推荐）
cd "/Users/alexwood/Desktop/python/网页App/z哥"
./convert_markdown_to_pdf.sh

# 方法2：手动执行
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"
node dist/bin/mark2pdf.js convert -i "../markdown" -o "../pdf" --verbose
```

#### 2. 测试字体效果
```bash
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"
./test_font.sh
```

#### 3. 安装微软雅黑字体（可选）
```bash
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"
./download_fonts.sh
```

### 文件结构说明

```
/Users/alexwood/Desktop/python/网页App/z哥/
├── markdown/                    # 📝 源文件目录
│   ├── 【Z哥0810直播】轩轩，固态，机器人，光刻胶_原文_ML分析报告.md
│   ├── 【Z哥0727直播】华为昇腾384亮相，英伟达霸主地位或被挑战？_原文_ML分析报告.md
│   └── 【Z哥】我有个朋友是球鞋up主，想借他苏7开，不知如何开口怎么办_原文_ML分析报告.md
├── pdf/                         # 📄 转换后的PDF文件
├── merged/                      # 📚 合并后的PDF文件
├── convert_markdown_to_pdf.sh   # 🚀 便捷转换脚本
└── mark2pdf/                    # 🛠️ 转换工具
```

### 常用命令

#### 转换命令
```bash
# 基本转换
node dist/bin/mark2pdf.js convert

# 指定路径转换
node dist/bin/mark2pdf.js convert -i "../markdown" -o "../pdf"

# 详细输出模式
node dist/bin/mark2pdf.js convert --verbose

# 设置并发数
node dist/bin/mark2pdf.js convert --concurrent 3
```

#### 合并命令
```bash
# 合并所有PDF
node dist/bin/mark2pdf.js merge -i "../pdf" -o "../merged"

# 启用排序和压缩
node dist/bin/mark2pdf.js merge --sort-enabled true --compression-enabled true
```

### 字体配置

#### 当前字体状态
- **默认字体**：Hiragino Sans GB（冬青黑体）
- **字体路径**：`/System/Library/Fonts/Hiragino Sans GB.ttc`
- **字体效果**：优秀的中文显示效果

#### 安装微软雅黑字体
```bash
# 使用下载助手
./download_fonts.sh

# 手动安装步骤：
# 1. 从Windows系统复制 msyh.ttc 文件
# 2. 重命名为 MicrosoftYaHei.ttf
# 3. 放置到 assets/fonts/ 目录
```

### 故障排除

#### 常见问题
1. **字体显示问题**
   ```bash
   # 测试字体效果
   ./test_font.sh
   ```

2. **转换失败**
   ```bash
   # 启用详细输出查看错误
   node dist/bin/mark2pdf.js convert --verbose
   ```

3. **文件权限问题**
   ```bash
   # 检查文件权限
   ls -la ../markdown/
   ls -la ../pdf/
   ```

## 📖 详细使用指南

### 1. 安装和初始化

#### 1.1 安装依赖
```bash
# 克隆项目
git clone https://github.com/evanfang0054/mark2pdf.git
cd mark2pdf

# 安装依赖
pnpm install
```

#### 1.2 初始化配置
```bash
# 使用 CLI 向导初始化配置
mark2pdf init

# 或者手动创建配置文件
mark2pdf init --config ./my-config.json
```

### 2. CLI 工具使用

#### 2.1 基本命令
```bash
# 查看版本
mark2pdf --version

# 查看帮助
mark2pdf --help

# 查看子命令帮助
mark2pdf convert --help
mark2pdf html --help
mark2pdf merge --help
```

#### 2.2 转换 Markdown 为 PDF
```bash
# 使用默认配置转换
mark2pdf convert

# 指定输入输出目录
mark2pdf convert -i ./docs -o ./output

# 使用自定义配置文件
mark2pdf convert -c ./my-config.json

# 设置并发数和超时时间
mark2pdf convert --concurrent 5 --timeout 60000

# 启用详细输出
mark2pdf convert --verbose

# 自定义页面格式
mark2pdf convert --format A4 --orientation landscape
```

#### 2.3 转换 HTML 为 PDF
```bash
# 使用默认配置转换 HTML
mark2pdf html

# 指定输入输出目录
mark2pdf html -i ./html-files -o ./pdf-output

# 自定义页面边距
mark2pdf html --margin-top "2cm" --margin-bottom "1cm"

# 启用背景打印
mark2pdf html --print-background true

# 设置页面范围
mark2pdf html --page-ranges "1-5,8-10"
```

#### 2.4 合并 PDF 文件
```bash
# 使用默认配置合并 PDF
mark2pdf merge

# 指定输入输出目录
mark2pdf merge -i ./pdf-files -o ./merged-output

# 启用文件排序
mark2pdf merge --sort-enabled true --sort-method name --sort-direction asc

# 启用压缩
mark2pdf merge --compression-enabled true --compression-quality high

# 覆盖已存在文件
mark2pdf merge --overwrite true
```

### 3. 配置文件详解

#### 3.1 配置文件位置
- **主配置**: `config.json` (Markdown 转 PDF)
- **HTML 配置**: `html2pdf.config.json` (HTML 转 PDF)
- **合并配置**: `merge.config.json` (PDF 合并)

#### 3.2 配置文件示例

##### Markdown 转 PDF 配置 (config.json)
```json
{
  "input": {
    "path": "../markdown",
    "extensions": [".md"]
  },
  "output": {
    "path": "../pdf",
    "createDirIfNotExist": true,
    "maintainDirStructure": true
  },
  "options": {
    "concurrent": 3,
    "timeout": 30000,
    "format": "A4",
    "orientation": "portrait"
  },
  "features": {
    "incremental": false
  }
}
```

##### HTML 转 PDF 配置 (html2pdf.config.json)
```json
{
  "input": {
    "path": "../html",
    "extensions": [".html"]
  },
  "output": {
    "path": "../pdf",
    "createDirIfNotExist": true,
    "maintainDirStructure": true
  },
  "options": {
    "format": "A4",
    "margin": {
      "top": "1cm",
      "right": "1cm",
      "bottom": "1cm",
      "left": "1cm"
    },
    "printBackground": true,
    "scale": 1,
    "landscape": false,
    "pageRanges": "",
    "headerTemplate": "",
    "footerTemplate": "",
    "timeout": 30000
  }
}
```

##### PDF 合并配置 (merge.config.json)
```json
{
  "input": {
    "path": "../pdf",
    "extensions": [".pdf"]
  },
  "output": {
    "path": "../merged",
    "createDirIfNotExist": true
  },
  "options": {
    "sort": {
      "enabled": true,
      "method": "name",
      "direction": "asc"
    },
    "compression": {
      "enabled": true,
      "quality": "medium"
    },
    "overwrite": true
  }
}
```

### 4. 实际使用场景

#### 4.1 批量转换 Z哥直播分析报告
```bash
# 转换所有 markdown 分析报告
cd "/Users/alexwood/Desktop/python/网页App/z哥"
./convert_markdown_to_pdf.sh

# 或者手动指定路径
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"
node dist/bin/mark2pdf.js convert -i "../markdown" -o "../pdf" --verbose
```

#### 4.2 生成技术文档 PDF
```bash
# 转换文档并指定格式
node dist/bin/mark2pdf.js convert --format A4 --orientation portrait

# 设置并发数和超时
node dist/bin/mark2pdf.js convert --concurrent 3 --timeout 30000
```

#### 4.3 合并多个 PDF
```bash
# 合并所有分析报告为完整文档
node dist/bin/mark2pdf.js merge -i "../pdf" -o "../merged"

# 按文件名排序合并
node dist/bin/mark2pdf.js merge --sort-enabled true --sort-method name
```

#### 4.4 测试字体效果
```bash
# 测试中文字体显示效果
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"
./test_font.sh
```

### 5. 高级功能

#### 5.1 过滤器和通配符
```json
{
  "input": {
    "path": "./docs",
    "extensions": [".md"],
    "filters": {
      "include": [".*.md"],
      "exclude": ["*draft*", "*temp*"]
    }
  }
}
```

#### 5.2 自定义样式
```css
/* assets/custom-style.css */
@page {
  size: A4;
  margin: 2cm;
}

body {
  font-family: 'Arial', sans-serif;
  line-height: 1.6;
}

h1 {
  color: #333;
  border-bottom: 2px solid #333;
}

code {
  background-color: #f4f4f4;
  padding: 2px 4px;
}
```

#### 5.3 环境变量配置
```bash
# .env 文件
MARK2PDF_INPUT_PATH=./docs
MARK2PDF_OUTPUT_PATH=./output
MARK2PDF_CONCURRENT=4
MARK2PDF_TIMEOUT=60000
```

### 6. 故障排除

#### 6.1 常见问题
```bash
# 检查配置文件
mark2pdf convert --verbose

# 验证输入输出路径
mark2pdf convert --input ./docs --output ./output

# 检查文件权限
ls -la ./docs ./output
```

#### 6.2 调试模式
```bash
# 启用详细输出
mark2pdf convert --verbose

# 检查配置加载
mark2pdf convert --config ./config.json --verbose
```

### 7. 性能优化

#### 7.1 批量处理优化
```bash
# 根据系统性能调整并发数
mark2pdf convert --concurrent 4

# 启用增量转换
mark2pdf convert --config ./config.json  # 在配置文件中设置 "incremental": true

# 启用重试机制
mark2pdf convert --config ./config.json  # 在配置文件中设置 "features.retry": 2
```

#### 7.2 内存优化
```bash
# 限制并发数减少内存使用
mark2pdf convert --concurrent 2

# 设置较短的超时时间
mark2pdf convert --timeout 15000
```

### 8. 自动化脚本

#### 8.1 实际项目构建脚本
```bash
#!/bin/bash
# convert_markdown_to_pdf.sh

echo "🚀 开始转换 Z哥直播分析报告..."

# 进入 mark2pdf 目录
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"

# 转换 Markdown 为 PDF
echo "📝 转换 Markdown 文件..."
node dist/bin/mark2pdf.js convert -i "../markdown" -o "../pdf" --verbose

# 合并所有 PDF
echo "📦 合并 PDF 文件..."
node dist/bin/mark2pdf.js merge -i "../pdf" -o "../merged" --sort-enabled true

echo "✅ 文档构建完成！"
echo "📁 PDF 文件保存在: ../pdf/"
echo "📁 合并文件保存在: ../merged/"
```

#### 8.2 字体测试脚本
```bash
#!/bin/bash
# test_font.sh

echo "🔤 字体测试工具"
echo "================================"

# 创建测试目录
mkdir -p ../pdf/font_test

echo "📝 正在生成字体测试PDF..."

# 转换测试文档
node dist/bin/mark2pdf.js convert \
  -i "." \
  -o "../pdf/font_test" \
  --verbose

echo ""
echo "✅ 字体测试完成！"
echo "📁 测试PDF已保存到: ../pdf/font_test/"
echo ""
echo "💡 当前使用的字体信息："
echo "   - 系统会自动选择可用的中文字体"
echo "   - 如果安装了微软雅黑，会优先使用"
echo "   - 否则使用系统默认字体（如 Hiragino Sans GB）"
echo ""
echo "🔍 查看测试结果："
echo "   open ../pdf/font_test/test_font.pdf"
```

## ⚙️ 配置说明

### Markdown 转 PDF 配置

在 `config.json` 中配置：

```json
{
  "input": {
    "path": "./public/md",      // Markdown 文件目录
    "extensions": [".md"]       // 支持的文件扩展名
  },
  "output": {
    "path": "./dist/pdf",       // 输出目录
    "createDirIfNotExist": true,  // 自动创建目录
    "maintainDirStructure": true  // 保持目录结构
  },
  "options": {
    "concurrent": 3,            // 并发处理数量
    "timeout": 30000,          // 处理超时时间（毫秒）
    "format": "A4",            // 页面格式
    "orientation": "portrait"   // 页面方向
  }
}
```

### HTML 转 PDF 配置

在 `html2pdf.config.json` 中配置：

```json
{
  "input": {
    "path": "./public/html",    // HTML 文件目录
    "extensions": [".html"]     // 支持的文件扩展名
  },
  "output": {
    "path": "./dist/pdf",       // 输出目录
    "createDirIfNotExist": true,  // 自动创建目录
    "maintainDirStructure": true  // 保持目录结构
  },
  "options": {
    "format": "A4",            // 页面格式 (A4, Letter 等)
    "margin": {                // 页面边距
      "top": "1cm",
      "right": "1cm",
      "bottom": "1cm",
      "left": "1cm"
    },
    "printBackground": true,    // 是否打印背景
    "scale": 1,                // 缩放比例
    "landscape": false,         // 是否横向打印
    "pageRanges": "",          // 页面范围 (例如: "1-5, 8")
    "headerTemplate": "",      // 页眉模板
    "footerTemplate": "",      // 页脚模板
    "timeout": 30000           // 超时时间 (毫秒)
  }
}
```

### PDF 合并配置

在 `merge.config.json` 中配置：

```json
{
  "input": {
    "path": "./dist/pdf",      // PDF 文件目录
    "extensions": [".pdf"]     // 文件扩展名
  },
  "output": {
    "path": "./dist/mergePdf", // 输出目录
    "createDirIfNotExist": true // 自动创建目录
  },
  "options": {
    "sort": {
      "enabled": true,         // 启用排序
      "method": "name",        // 排序方式：name/date/size
      "direction": "asc"       // 排序方向：asc/desc
    },
    "compression": {
      "enabled": true,         // 启用压缩
      "quality": "medium"      // 压缩质量：low/medium/high
    },
    "overwrite": true          // 覆盖已存在文件
  }
}
```

### 样式自定义

通过修改 `assets/pdf-style.css` 文件，可以自定义 PDF 输出样式：

- 字体、颜色和间距
- 标题和段落样式
- 表格、代码块和引用样式
- 页眉页脚设置
- 分页控制

### 中文字体支持

项目内置完整的中文字体支持系统，自动检测和使用系统字体：

**支持的字体格式：**
- TrueType 字体 (.ttf)
- TrueType Collection (.ttc)

**自动字体检测优先级：**
1. **项目内字体**（最高优先级）：
   - `assets/fonts/MicrosoftYaHei.ttf` - 微软雅黑
   - `assets/fonts/SimHei.ttf` - 黑体
   - `assets/fonts/PingFang.ttf` - 苹方

2. **macOS 系统字体**：
   - `PingFang.ttc` - 苹方
   - `Hiragino Sans GB.ttc` - 冬青黑体（当前默认使用）
   - `STHeiti.ttc` - 华文黑体

3. **用户安装字体**：
   - `~/Library/Fonts/MicrosoftYaHei.ttf`

**字体回退机制：**
- 自动检测系统字体并加载
- 字体加载失败时回退到 Helvetica
- 提供详细的字体加载日志

**安装微软雅黑字体：**
```bash
# 方法1：使用下载助手
cd "/Users/alexwood/Desktop/python/网页App/z哥/mark2pdf"
./download_fonts.sh

# 方法2：手动安装
# 1. 从Windows系统复制 msyh.ttc 文件
# 2. 重命名为 MicrosoftYaHei.ttf
# 3. 放置到 assets/fonts/ 目录
```

### HTML 实体解码

项目内置完整的 HTML 实体解码功能，确保代码块和特殊字符正确显示：

**支持的实体类型：**
- 十六进制实体：`&#x1F600;` → 😄
- 十进制实体：`&#169;` → ©
- 命名实体：`&copy;` → ©、`&nbsp;` → 空格

**支持的常见实体：**
- 引号：`&quot;` → `"`、`&apos;` → `'`、`&#39;` → `'`
- 比较符号：`&lt;` → `<`、`&gt;` → `>`
- 特殊符号：`&copy;`、`&reg;`、`&trade;`、`&euro;`、`&pound;`、`&yen;`
- 数学符号：`&deg;`、`&plusmn;`、`&times;`、`&divide;`
- 空格：`&nbsp;` → 空格

**使用场景：**
- 代码块中的引号和特殊字符
- 数学公式和科学符号
- 版权和商标符号
- Unicode 表情符号
- 多语言文本内容

## 🔍 高级功能

### 文件过滤

- 支持通配符模式排除文件
- 基于文件大小的过滤
- 目录级别的排除

### 性能优化

- 并发处理提升转换效率
- 文件压缩选项
- 可配置的超时处理
- 内存使用监控

### 错误处理

- 详细的错误日志记录
- 转换失败时的错误报告
- 全局异常捕获机制
- 优雅退出处理

## 📝 最佳实践

1. **配置优化**
   - 根据机器性能调整并发数
   - 合理设置超时时间
   - 按需配置压缩选项

2. **目录结构**
   - 保持 Markdown 文件组织整洁
   - 使用有意义的文件命名
   - 避免过深的目录层级

3. **性能建议**
   - 大量文件转换时适当降低并发数
   - 对大文件考虑启用压缩
   - 定期清理临时文件

4. **样式定制**
   - 使用 CSS 变量简化样式管理
   - 针对特定内容类型优化样式
   - 测试不同设备上的渲染效果

## 🏗️ 架构设计

### 核心模块

- **配置管理**：处理配置文件加载和验证
- **转换引擎**：负责 Markdown 到 PDF 的转换（使用 pdfkit）
- **合并引擎**：处理多个 PDF 文件的合并（使用 pdf-lib）
- **服务层**：协调批量处理和资源管理
- **工具类**：提供文件操作、日志记录等通用功能

### 设计模式

- **工厂模式**：创建转换器和合并器实例
- **策略模式**：支持不同的排序和过滤策略
- **观察者模式**：通过事件机制处理异步操作
- **单例模式**：配置和日志管理

### 数据流

``` bash
配置加载 → 文件扫描 → 批量处理 → 转换/合并 → 输出结果
```

## 🧩 技术栈

### 核心依赖
- `pdfkit`: Markdown 转 PDF 引擎
- `pdf-lib`: PDF 操作和合并
- `marked`: Markdown 解析器
- `commander`: 命令行参数解析
- `chalk` & `ora`: 终端输出美化
- `zod`: 数据验证和类型安全

### 开发工具
- **构建工具**: esbuild + TypeScript
- **测试框架**: Vitest + Istanbul 覆盖率
- **包管理**: pnpm
- **运行时**: Node.js >= 16.15.0
- **路径别名**: 支持 `@/` 别名导入

### 开发依赖
- `tsx`: TypeScript 执行器
- `typescript`: 类型系统
- `vitest`: 测试框架
- `@vitest/coverage-istanbul`: 覆盖率报告
- `esbuild`: 高性能构建工具
- `dotenv`: 环境变量管理

## 🔧 开发指南

### 项目结构

``` bash
/Users/alexwood/Desktop/python/网页App/z哥/
├── markdown/                  # Z哥直播分析报告 Markdown 文件
│   ├── 【Z哥0810直播】轩轩，固态，机器人，光刻胶_原文_ML分析报告.md
│   ├── 【Z哥0727直播】华为昇腾384亮相，英伟达霸主地位或被挑战？_原文_ML分析报告.md
│   └── 【Z哥】我有个朋友是球鞋up主，想借他苏7开，不知如何开口怎么办_原文_ML分析报告.md
├── pdf/                       # 转换后的 PDF 文件输出目录
├── merged/                    # 合并后的 PDF 文件目录
├── convert_markdown_to_pdf.sh # 便捷转换脚本
└── mark2pdf/                  # mark2pdf 工具目录
    ├── assets/                # 静态资源
    │   ├── fonts/             # 中文字体文件
    │   │   ├── MicrosoftYaHei.ttf  # 微软雅黑（可选）
    │   │   ├── SimHei.ttf          # 黑体（可选）
    │   │   └── PingFang.ttf        # 苹方（可选）
    │   └── pdf-style.css      # PDF 样式文件
    ├── config.json            # 转换配置
    ├── html2pdf.config.json   # HTML转PDF配置
    ├── merge.config.json      # 合并配置
    ├── download_fonts.sh      # 字体下载助手
    ├── test_font.sh           # 字体测试脚本
    ├── src/                   # 源代码
    │   ├── bin/               # CLI 工具
    │   │   └── mark2pdf.ts    # 主入口文件
    │   ├── config/            # 配置管理
    │   ├── core/              # 核心功能
    │   ├── scripts/           # 脚本入口
    │   ├── services/          # 服务层
    │   ├── utils/             # 工具函数
    │   └── cli/               # CLI 命令处理
    ├── dist/                  # 构建输出
    │   └── bin/               # CLI 工具
    ├── tests/                 # 测试文件
    ├── package.json           # 项目配置
    ├── tsconfig.json          # TypeScript 配置
    └── vitest.config.ts       # 测试配置
```

### 扩展指南

1. **添加新功能**
   - 在 `src/core` 中实现核心逻辑
   - 在 `src/services` 中添加服务层封装
   - 更新配置模式以支持新选项

2. **自定义转换器**
   - 继承 `PdfConverter` 类
   - 重写 `convert` 方法
   - 在服务层中使用新的转换器

3. **插件系统**
   - 实现插件加载机制
   - 定义插件接口和生命周期钩子
   - 支持第三方插件扩展功能

4. **字体支持扩展**
   - 在 `PdfConverter.ts` 的 `_getChineseFontInfo()` 方法中添加新字体路径
   - 支持更多字体格式和编码
   - 添加字体验证和兼容性检查

5. **HTML 实体解码扩展**
   - 在 `PdfConverter.ts` 的 `_decodeHtmlEntities()` 方法中添加新的实体类型
   - 支持更多 Unicode 字符和符号
   - 优化解码性能和错误处理

### 调试技巧

- 使用 `logger.setLevel('debug')` 启用详细日志
- 监控内存使用情况以优化大文件处理
- 使用 Node.js 调试工具分析性能瓶颈
- 测试字体加载和 HTML 实体解码功能
- 验证路径验证和安全检查机制

## 🧪 测试和质量保证

### 测试覆盖

项目包含全面的测试套件，确保代码质量和功能稳定性：

- **单元测试**: 62个测试用例，覆盖所有核心功能
- **集成测试**: 验证整个系统的工作流程
- **路径验证测试**: 确保文件操作的安全性
- **配置加载测试**: 验证配置文件解析和验证
- **CLI工具测试**: 验证命令行接口功能

### 运行测试

```bash
# 运行所有测试
pnpm test

# 生成覆盖率报告
pnpm run test:coverage

# 运行UI测试界面
pnpm run test:ui
```

### 代码质量检查

```bash
# TypeScript 类型检查
pnpm run type-check

# 构建项目
pnpm run build

# 清理构建文件
pnpm run clean
```

### 测试架构

- **测试框架**: Vitest
- **覆盖率报告**: Istanbul
- **Mock设置**: 完整的依赖模拟
- **路径别名**: 支持 `@/` 别名导入
- **环境隔离**: 独立的测试环境配置

## 🔒 安全特性

### 路径验证系统

- **路径遍历防护**: 防止 `../` 攻击
- **安全路径检查**: 排除危险系统目录
- **权限验证**: 检查文件读写权限
- **格式验证**: 确保路径格式正确

### 输入验证

- **配置验证**: 使用 Zod 进行严格验证
- **文件扩展名验证**: 确保只处理允许的文件类型
- **边界检查**: 防止缓冲区溢出
- **类型安全**: 完整的 TypeScript 类型定义

### 错误处理

- **全局异常捕获**: 防止未处理的异常
- **优雅降级**: 在错误情况下保持功能可用
- **详细日志**: 便于问题诊断和调试
- **资源清理**: 确保临时文件正确清理
