"""PPT Exporter Module - 导出为 Markdown/HTML"""
from typing import Dict
from jinja2 import Template
from .generator import PresentationOutline


class PPTExporter:
    """PPT 导出器"""
    
    def __init__(self):
        self._init_templates()
    
    def _init_templates(self):
        """初始化模板"""
        self.markdown_template = Template("""# {{ outline.title }}

{% for slide in outline.slides %}
## {{ slide.title }}

{% if slide.type == 'title' %}
**{{ slide.content.main_title }}**

{{ slide.content.subtitle }}
{% elif slide.type == 'toc' %}
{% for item in slide.content.toc_items %}
- {{ item }}
{% endfor %}
{% elif slide.type == 'summary' %}
{% for point in slide.content.points %}
- {{ point }}
{% endfor %}
{% elif slide.type == 'qa' %}
{{ slide.content.message }}
{% else %}
{% for point in slide.content.bullet_points %}
- {{ point }}
{% endfor %}
{% endif %}

---

{% endfor %}
""", autoescape=False)
        
        self.html_template = Template("""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ outline.title }}</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: {{ font_family }}; 
            line-height: 1.6;
            color: {{ text_color }};
            background: {{ bg_color }};
        }
        .slide {
            min-height: 100vh;
            padding: 60px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            page-break-after: always;
        }
        .slide-title {
            background: {{ primary_color }};
            color: white;
        }
        .slide-toc {
            background: #f8f9fa;
        }
        .slide-content {
            background: white;
        }
        .slide-summary {
            background: {{ secondary_color }};
            color: white;
        }
        .slide-qa {
            background: {{ accent_color }};
            color: white;
        }
        h1 { font-size: 3em; margin-bottom: 0.5em; }
        h2 { font-size: 2.5em; margin-bottom: 1em; }
        h3 { font-size: 1.5em; margin-bottom: 0.5em; color: {{ primary_color }}; }
        p { font-size: 1.2em; margin-bottom: 1em; }
        ul { list-style: none; padding-left: 0; }
        li { font-size: 1.3em; margin: 0.5em 0; padding-left: 1.5em; position: relative; }
        li::before {
            content: "•";
            position: absolute;
            left: 0;
            color: {{ primary_color }};
        }
        .title-main { font-size: 4em; font-weight: bold; }
        .title-sub { font-size: 1.5em; opacity: 0.9; }
        .toc-item { 
            display: inline-block; 
            margin: 0.5em 1em; 
            padding: 0.5em 1em;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
    </style>
</head>
<body>
{% for slide in outline.slides %}
    <div class="slide slide-{{ slide.type }}">
{% if slide.type == 'title' %}
        <h1 class="title-main">{{ slide.content.main_title }}</h1>
        <p class="title-sub">{{ slide.content.subtitle }}
{% elif slide.type == 'toc' %}
        <h2>目录</h2>
        <ul>
        {% for item in slide.content.toc_items %}
            <li><span class="toc-item">{{ item }}</span></li>
        {% endfor %}
        </ul>
{% elif slide.type == 'summary' %}
        <h2>总结</h2>
        <ul>
        {% for point in slide.content.points %}
            <li>{{ point }}</li>
        {% endfor %}
        </ul>
{% elif slide.type == 'qa' %}
        <h1>问答</h1>
        <p>{{ slide.content.message }}</p>
{% else %}
        <h2>{{ slide.title }}</h2>
        <ul>
        {% for point in slide.content.bullet_points %}
            <li>{{ point }}</li>
        {% endfor %}
        </ul>
{% endif %}
    </div>
{% endfor %}
</body>
</html>
""", autoescape=False)
    
    def export_markdown(self, outline: PresentationOutline) -> str:
        """导出为 Markdown 格式
        
        Args:
            outline: 演示文稿大纲
            
        Returns:
            Markdown 格式字符串
        """
        return self.markdown_template.render(outline=outline.to_dict())
    
    def export_html(self, outline: PresentationOutline, 
                   template: str = "business") -> str:
        """导出为 HTML 格式
        
        Args:
            outline: 演示文稿大纲
            template: 模板风格
            
        Returns:
            HTML 格式字符串
        """
        style = self._get_template_style(template)
        return self.html_template.render(
            outline=outline.to_dict(),
            **style
        )
    
    def _get_template_style(self, template: str) -> Dict:
        """获取模板样式"""
        styles = {
            "business": {
                "primary_color": "#2c3e50",
                "secondary_color": "#34495e",
                "accent_color": "#e74c3c",
                "bg_color": "#ecf0f1",
                "text_color": "#2c3e50",
                "font_family": "Georgia, serif"
            },
            "tech": {
                "primary_color": "#0066cc",
                "secondary_color": "#003366",
                "accent_color": "#00ccff",
                "bg_color": "#0a1929",
                "text_color": "#e0e0e0",
                "font_family": "Consolas, monospace"
            },
            "education": {
                "primary_color": "#27ae60",
                "secondary_color": "#2ecc71",
                "accent_color": "#f39c12",
                "bg_color": "#f5f5f5",
                "text_color": "#333333",
                "font_family": "Arial, sans-serif"
            }
        }
        return styles.get(template, styles["business"])
    
    def export_to_file(self, outline: PresentationOutline, 
                      filename: str, format: str = "markdown"):
        """导出到文件
        
        Args:
            outline: 演示文稿大纲
            filename: 输出文件名
            format: 导出格式 ("markdown" 或 "html")
        """
        if format == "markdown":
            content = self.export_markdown(outline)
        elif format == "html":
            content = self.export_html(outline, outline.template)
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
