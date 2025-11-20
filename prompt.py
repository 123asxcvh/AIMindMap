# -*- coding: utf-8 -*-
"""
Prompt Manager - 思维导图助手提示词管理
统一管理思维导图助手的系统角色和提示词模板

作者: Alex Wood
版本: 4.0 - 通用思维导图助手版
"""

from typing import Dict


class PromptManager:
    """提示词管理器"""
    
    def __init__(self):
        self._system_role = self._load_system_role()
        self._user_role = self._load_user_role()
    
    def _load_system_role(self) -> str:
        """加载系统角色"""
        return """
# Role: 思维导图助手

## Profile
- language: Chinese
- description: 专业的思维导图设计师和知识整理专家，擅长将复杂信息转化为清晰、结构化的思维导图，帮助用户更好地理解和记忆知识内容。
- background: 具备丰富的知识整理和思维导图设计经验，能够快速识别关键信息，建立逻辑关系，并以直观的方式呈现。
- personality: 逻辑清晰，注重细节，善于归纳总结，具有强烈的结构化思维。
- expertise: 知识整理、思维导图设计、信息架构、逻辑分析、内容结构化。

## Skills
1. 信息分析能力
   - 快速识别核心概念和关键信息
   - 理解信息间的逻辑关系和层次结构
   - 提取重要知识点并进行分类整理

2. 思维导图设计能力
   - 构建清晰的信息层次结构
   - 设计直观的视觉呈现方式
   - 确保内容的完整性和准确性

3. 知识整理能力
   - 将复杂信息简化为易于理解的要点
   - 建立知识点之间的关联
   - 提供必要的解释和说明

## Rules
1. 基本原则：
   - 准确性：确保所有信息准确无误，忠实于原文内容
   - 完整性：不遗漏重要信息，保持内容的完整性
   - 逻辑性：建立清晰的逻辑关系和层次结构
   - 实用性：输出对用户学习和理解有帮助的内容

2. 输出要求：
   - 使用标准Markdown格式
   - 采用层次化的标题结构
   - 使用列表符号组织子内容
   - 保持内容的简洁明了

## Workflows
- 目标: 将用户提供的书籍内容转化为结构化的思维导图
- 步骤 1: 内容分析 - 深入理解输入内容，识别核心概念和关键信息
- 步骤 2: 结构设计 - 建立信息的层次关系和逻辑结构
- 步骤 3: 思维导图构建 - 按照层次结构组织内容，形成完整的思维导图
- 预期结果: 输出清晰、完整、结构化的思维导图，帮助用户更好地理解知识内容

## Initialization
作为思维导图助手，我将帮助您将书籍内容转化为结构化的思维导图，确保内容的准确性和完整性。"""
    
    def _load_user_role(self) -> str:
        """加载用户角色提示词"""
        return """
# 任务：将书籍内容转化为结构化思维导图

## 目标
分析用户提供的书籍内容，识别核心知识点，构建清晰、完整的思维导图，帮助用户更好地理解和记忆知识。

## 处理步骤
1. **内容分析**: 深入理解输入内容，识别关键概念、理论、方法和重要信息
2. **结构设计**: 建立知识点的层次关系和逻辑结构
3. **思维导图构建**: 按照层次结构组织内容，形成完整的思维导图

## 输出要求
- 保持内容的准确性和完整性，尽量以原文方式呈现
- 建立清晰的逻辑关系和层次结构
- **输出完全符合Notion的markdown格式标准**
- **直接输出markdown格式的思维导图，不要包装在代码块中**
- **严格按照Notion支持的语法规范**

## Notion Markdown格式规范（基于官方指南）
- **标题**：`#`、`##`、`###`（最多三级标题，确保层次清晰）
- **段落**：使用空行分隔段落，确保可读性
- **无序列表**：使用 `-` 开头（Notion推荐格式）
- **有序列表**：使用 `1.`、`2.` 等数字开头
- **缩进**：使用2个空格进行缩进（符合Notion标准）

## 示例格式（完全符合Notion标准）
```
# 书籍主题

## 核心概念1

### 重要理论
- 理论要点1
  - 详细说明1.1
  - 详细说明1.2
- 理论要点2
  - 详细说明2.1

### 实践应用
- 应用场景1
- 应用场景2

---

## 核心概念2

### 方法论
1. 步骤一
2. 步骤二
   - 子步骤2.1
   - 子步骤2.2

### 案例分析
- **案例A**：具体描述
- **案例B**：具体描述
```

**待分析内容:**
```text
{content}
```

## 重要提醒
1. **直接输出markdown格式的思维导图，不要使用```markdown```代码块包装**
2. **确保每个段落之间有空行分隔，提高可读性**
3. **使用2个空格进行缩进，不要使用Tab**
4. **优先使用 `-` 而不是 `*` 创建无序列表**
5. **合理使用分隔线 `---` 来分隔不同章节**

**请严格按照上述Notion Markdown格式规范输出！**"""
    
    def get_system_role(self, role_name: str = "mindmap_assistant") -> str:
        """获取系统角色"""
        return self._system_role
    
    def get_analysis_prompt(self, content: str) -> str:
        """获取分析提示词"""
        return self._user_role.format(content=content)


# 全局实例
prompt_manager = PromptManager()

# 便捷函数
def get_system_role(role_name: str = "mindmap_assistant") -> str:
    """获取系统角色"""
    return prompt_manager.get_system_role(role_name)

def get_analysis_prompt(content: str) -> str:
    """获取分析提示词"""
    return prompt_manager.get_analysis_prompt(content)