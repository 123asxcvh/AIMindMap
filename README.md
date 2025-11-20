# Mindmap Generator

一个基于OpenAI接口调用Gemini API的PDF文档智能分析工具，专门用于将投资学教材PDF转换为结构化的思维导图式Markdown格式，并支持将Markdown转换为高质量的PDF思维导图，便于学习和复习。

## 功能特点

### 核心分析功能
- 🤖 **AI驱动分析**: 使用OpenAI接口调用Gemini API进行智能内容分析
- 📚 **专业领域**: 专门针对投资学教材进行结构化处理，生成思维导图式教学内容
- ⚡ **高效并发**: 异步处理架构，支持多窗口并发分析，大幅提升处理速度
- 🔄 **API轮换**: 支持多个API密钥智能轮换，提高调用成功率和稳定性
- 💾 **智能缓存**: 基于文件哈希的缓存机制，避免重复处理相同内容
- 🎯 **纯净输出**: 生成纯净的思维导图内容，无多余说明文字
- 🔧 **集中配置**: 通过config.py统一管理所有配置参数
- 🛡️ **错误处理**: 完善的异常处理、重试机制和失败恢复
- 📄 **固定分块**: 按固定页数分块处理，确保内容完整性

### 思维导图转换功能
- 🎨 **可视化转换**: 将Markdown思维导图转换为交互式HTML和高质量PDF
- 🖼️ **多种格式**: 支持HTML、PDF等多种输出格式
- 📱 **响应式设计**: 生成的思维导图支持多种设备和屏幕尺寸
- 🎯 **专业布局**: 使用markmap-cli生成专业的思维导图布局
- 💾 **转换缓存**: 智能缓存转换结果，避免重复转换相同文件
- 🔧 **自动依赖**: 自动检测和安装必要的转换依赖
- 📊 **批量处理**: 支持批量转换多个Markdown文件
- 🎨 **自定义样式**: 支持自定义PDF格式、页面方向和边距

## 项目结构

```
mindmap_generator/
├── data/                          # 数据目录
│   ├── input/                     # PDF文件存储
│   │   └── 投资学（原书第10版）滋维·博迪.pdf
│   ├── output/                    # Markdown思维导图输出
│   │   └── 投资学（原书第10版）滋维·博迪_窗口01_页1-10_分析报告.md
│   ├── markmap/                   # 思维导图转换输出
│   │   ├── cache.json             # 转换缓存文件
│   │   └── 投资学（原书第10版）滋维·博迪_窗口01_页1-10_分析报告.pdf
│   ├── cache/                     # API调用缓存
│   │   └── *.json                 # API调用结果缓存
│   └── logs/                      # 日志文件
│       └── mindmap_generator.log  # 运行日志
├── main.py                        # 主处理程序 (PDF分析)
├── markmap_converter.py           # 思维导图转换器 (Markdown → PDF)
├── config.py                      # 配置文件 (统一配置管理)
├── requirements.txt               # Python依赖包列表
├── package.json                   # Node.js依赖包列表
├── package-lock.json              # Node.js依赖锁定文件
└── README.md                     # 项目说明文档
```

## 安装依赖

### Python依赖
```bash
pip install -r requirements.txt
```

### Node.js依赖 (用于思维导图转换)
```bash
npm install
```

### 自动依赖检查
转换器会自动检测和安装必要的依赖，包括：
- `markmap-cli`: 思维导图生成工具
- `playwright`: 浏览器自动化工具
- `puppeteer`: PDF生成工具

## 配置说明

所有配置参数都集中在 `config.py` 文件中管理，支持自动验证和初始化。

### API配置
- **API密钥**: 支持多个Gemini API密钥，智能轮换使用
- **Base URL**: 使用代理服务 `https://123asxcvh-gemini-94.deno.dev/v1`
- **模型设置**: 使用 `gemini-2.5-flash` 模型
- **重试机制**: 最大重试次数为3次

### 处理配置
- **分块大小**: 每个窗口处理10页内容 (PAGES_PER_WINDOW)
- **并发控制**: 最大并发数为3个窗口同时处理
- **缓存机制**: 基于文件哈希的智能缓存系统

### 目录配置
- **输入目录**: `data/input/` - 存放PDF文件
- **输出目录**: `data/output/` - 存放分析结果
- **缓存目录**: `data/cache/` - 存放处理缓存
- **日志目录**: `data/logs/` - 存放日志文件

### 输出配置
- **文件后缀**: `_分析报告.md` - 输出文件命名规范
- **日志级别**: INFO - 日志记录级别
- **编码格式**: UTF-8 - 文件编码格式

### 转换器配置
- **PDF格式**: A4 - 默认PDF页面格式
- **页面方向**: landscape - 横向布局，适合思维导图显示
- **页面边距**: 1cm - PDF页面边距设置
- **输入路径**: `data/output/` - Markdown文件输入目录
- **输出路径**: `data/markmap/` - 转换结果输出目录
- **缓存文件**: `data/markmap/cache.json` - 转换缓存管理
- **自动安装**: 自动检测和安装转换依赖

## 使用方法

### 基本用法

#### 1. PDF分析 (生成Markdown思维导图)
```bash
# 运行程序，使用默认配置
python main.py
```

程序会自动使用 `config.py` 中的默认配置，无需交互式输入。

#### 2. 思维导图转换 (Markdown → PDF)
```bash
# 转换所有Markdown文件为PDF思维导图
python markmap_converter.py
```

转换器会自动：
- 扫描 `data/output/` 目录中的所有Markdown文件
- 将每个文件转换为交互式HTML和PDF格式
- 输出到 `data/markmap/` 目录
- 使用智能缓存避免重复转换

### 默认配置

程序启动后会显示以下默认配置：

```
🧠 PDF知识点提取与分析工具 (v3.4 - 固定页数分块)
============================================================

📋 使用默认配置:
   - 输入路径: data/input
   - 输出目录: data/output
   - 每窗口页数: 10
   - AI模型: gemini-2.5-flash
============================================================
```

### 配置参数说明

- **输入路径**: 程序会自动扫描 `data/input/` 目录中的所有PDF文件
- **输出目录**: 分析结果保存到 `data/output/` 目录
- **每窗口页数**: 每个处理窗口包含10页PDF内容
- **AI模型**: 使用 `gemini-2.5-flash` 模型进行分析

### 自定义配置

如需修改配置，请编辑 `config.py` 文件中的相应参数：

#### PDF分析配置
```python
# 修改输入输出目录
INPUT_DIR = "your_input_directory"
OUTPUT_DIR = "your_output_directory"

# 修改每窗口页数
PAGES_PER_WINDOW = 15

# 修改AI模型
MODEL_NAME = "gemini-2.5-flash"
```

#### 转换器配置
```python
# 修改PDF格式和方向
DEFAULT_PDF_FORMAT = "A4"  # 或 "A3", "Letter"
DEFAULT_PAGE_ORIENTATION = "landscape"  # 或 "portrait"
DEFAULT_PAGE_MARGIN = "1cm"

# 修改输入输出路径
DEFAULT_MARKDOWN_PATH = "data/output"  # Markdown文件输入目录
DEFAULT_CONVERTER_OUTPUT_DIR = "data/markmap"  # 转换结果输出目录

# 修改文件匹配模式
DEFAULT_FILE_PATTERN = "*.md"  # 匹配的Markdown文件模式
```


## 处理流程

### PDF分析流程
1. **配置初始化**: 加载config.py配置，验证API密钥和目录结构
2. **PDF扫描**: 自动扫描输入目录中的所有PDF文件
3. **PDF读取**: 使用PyPDF提取每页文本内容
4. **固定分块**: 按固定页数将PDF分割为多个处理窗口
5. **异步并发**: 多个窗口并发处理，提高处理效率
6. **API轮换**: 通过多个API密钥智能轮换调用Gemini API
7. **AI分析**: 使用专业提示词生成纯净的思维导图式教学内容
8. **智能缓存**: 基于文件哈希保存处理结果，避免重复处理
9. **文件输出**: 为每个窗口生成独立的Markdown文件

### 思维导图转换流程
1. **依赖检查**: 自动检测和安装markmap-cli、playwright等必要依赖
2. **文件扫描**: 扫描Markdown文件目录，匹配指定模式的文件
3. **缓存检查**: 检查文件是否已转换，避免重复处理
4. **HTML生成**: 使用markmap-cli将Markdown转换为交互式HTML
5. **PDF转换**: 使用playwright将HTML转换为高质量PDF
6. **缓存更新**: 更新转换缓存，记录处理状态
7. **结果输出**: 将HTML和PDF文件保存到指定目录

## 输出格式

### Markdown思维导图输出
生成的Markdown文件特点：
- **纯净内容**: 只包含思维导图内容，无多余说明文字
- **思维导图结构**: 多层级标题和无序列表组合
- **专业内容**: 投资学专业知识的结构化呈现
- **教学导向**: 适合学习和复习的教学内容
- **文件命名**: `文件名_窗口XX_页X-Y_分析报告.md`

### 思维导图转换输出
转换器生成的文件包括：
- **HTML文件**: 交互式思维导图，支持缩放、拖拽等操作
- **PDF文件**: 高质量PDF格式，适合打印和分享
- **文件命名**: 与原始Markdown文件同名，扩展名分别为`.html`和`.pdf`
- **输出位置**: `data/markmap/` 目录

### 输出示例结构
```markdown
# 《投资学》 - 窗口 1 (页 1-10)

## 投资学基础概念
### 投资的定义
- **投资**: 将资金投入某种资产以期获得未来收益的行为
- **风险与收益**: 投资的核心权衡关系

### 投资工具分类
#### 股票投资
- 普通股
- 优先股
#### 债券投资
- 政府债券
- 企业债券
```

### 输出特点

- **无冗余信息**: AI直接输出思维导图内容，不包含"根据您的要求..."等说明文字
- **结构化格式**: 严格按照Markdown语法规范，确保在任何渲染器中正确显示
- **层级清晰**: 使用多级标题和列表展现知识点的层次关系
- **重点突出**: 关键术语和概念使用粗体标记

## 注意事项

### PDF分析注意事项
- **API密钥**: 需要有效的Google Gemini API密钥，支持多个密钥轮换
- **API限制**: 处理大量文件时注意API调用频率限制
- **缓存管理**: 建议定期清理缓存文件（手动删除cache目录）
- **文件编码**: 所有输出文件使用UTF-8编码
- **内存使用**: 大文件处理时注意内存占用
- **网络连接**: 需要稳定的网络连接访问API服务
- **配置修改**: 修改配置请编辑config.py文件
- **纯净输出**: 程序已优化提示词，确保AI只输出思维导图内容，无多余说明

### 转换器注意事项
- **Node.js环境**: 需要安装Node.js 16+版本
- **依赖安装**: 首次运行会自动安装markmap-cli和playwright
- **浏览器依赖**: playwright需要下载浏览器，首次运行时间较长
- **转换缓存**: 转换器使用智能缓存，相同文件不会重复转换
- **PDF格式**: 默认使用横向布局，适合思维导图显示
- **文件权限**: 确保输出目录有写入权限
- **内存占用**: 大文件转换时注意内存使用
- **网络连接**: 依赖安装需要网络连接

## 快速开始

### 完整工作流程
1. **准备PDF文件**: 将需要分析的PDF文件放入 `data/input/` 目录
2. **安装依赖**: 运行 `pip install -r requirements.txt` 和 `npm install`
3. **配置API密钥**: 在 `config.py` 中设置您的Gemini API密钥
4. **生成思维导图**: 执行 `python main.py` 生成Markdown思维导图
5. **转换为PDF**: 执行 `python markmap_converter.py` 转换为PDF格式
6. **查看结果**: 
   - Markdown文件: `data/output/` 目录
   - PDF思维导图: `data/markmap/` 目录

### 分步执行
```bash
# 步骤1: 安装依赖
pip install -r requirements.txt
npm install

# 步骤2: 分析PDF生成思维导图
python main.py

# 步骤3: 转换为PDF格式
python markmap_converter.py
```

## 技术栈

### 核心分析技术
- **Python 3.8+**: 主要编程语言
- **异步编程**: asyncio + aiofiles 实现高效并发处理
- **HTTP客户端**: httpx 支持异步HTTP请求
- **PDF处理**: PyPDF 提取PDF文本内容
- **API接口**: OpenAI兼容接口调用Gemini API
- **缓存系统**: JSON格式的智能缓存机制
- **日志系统**: Python logging 模块
- **进度显示**: tqdm 异步进度条
- **配置管理**: 集中式配置文件管理

### 思维导图转换技术
- **Node.js**: 思维导图转换运行环境
- **markmap-cli**: 专业的思维导图生成工具
- **playwright**: 浏览器自动化，用于HTML到PDF转换
- **puppeteer**: 备选PDF生成方案
- **文件哈希**: 基于MD5的缓存管理
- **依赖管理**: 自动检测和安装转换依赖
- **多格式输出**: 支持HTML和PDF双格式输出

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。
