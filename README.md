# AI PPT Generator - OpenClaw Skill

AI PPT 生成器 - 自动生成 PPT 大纲、模板支持、导出 Markdown/HTML 格式

## 功能

- **PPT 大纲生成** - 基于主题自动生成结构化演示文稿大纲
- **多种模板支持** - 商业、技术、教育等多种演示风格
- **导出格式** - 支持 Markdown 和 HTML 格式导出
- **幻灯片管理** - 添加、删除、重新排序幻灯片

## 安装

```bash
pip install -r requirements.txt
```

## 使用方法

```python
from ai_ppt_generator import AIPTGenerator

# 初始化生成器
generator = AIPTGenerator()

# 生成大纲
outline = generator.generate_outline("Python 教程", template="education")
print(outline)

# 导出为 Markdown
markdown = generator.export_markdown(outline)
print(markdown)

# 导出为 HTML
html = generator.export_html(outline, template="business")
print(html)
```

## 项目结构

```
ai-ppt-generator/
├── core/           # 核心模块
│   ├── __init__.py
│   ├── generator.py
│   ├── exporter.py
│   └── slide_manager.py
├── templates/      # 模板定义
│   ├── __init__.py
│   ├── business.py
│   ├── tech.py
│   └── education.py
├── tests/          # 测试
│   ├── __init__.py
│   ├── test_generator.py
│   ├── test_exporter.py
│   └── test_slide_manager.py
├── SKILL.md
└── requirements.txt
```

## 模板类型

- **business** - 商业演示风格，专业简洁
- **tech** - 技术演示风格，现代科技感
- **education** - 教育演示风格，清晰易懂
