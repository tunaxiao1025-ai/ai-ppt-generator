"""Tests for Exporter Module"""
import pytest
import sys
import os
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.generator import AIPTGenerator
from core.exporter import PPTExporter


class TestPPTExporter:
    """测试 PPT 导出器"""
    
    def test_init(self):
        """测试初始化"""
        exporter = PPTExporter()
        assert exporter is not None
    
    def test_export_markdown(self):
        """测试导出 Markdown"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试演示", template="business")
        
        exporter = PPTExporter()
        markdown = exporter.export_markdown(outline)
        
        assert markdown is not None
        assert "# 测试演示" in markdown
        assert "## 封面" in markdown
        assert "## 目录" in markdown
    
    def test_export_html(self):
        """测试导出 HTML"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试演示", template="business")
        
        exporter = PPTExporter()
        html = exporter.export_html(outline, template="business")
        
        assert html is not None
        assert "<!DOCTYPE html>" in html
        assert "测试演示" in html
        assert "<html" in html
    
    def test_export_html_tech_template(self):
        """测试导出技术风格 HTML"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("技术演示", template="tech")
        
        exporter = PPTExporter()
        html = exporter.export_html(outline, template="tech")
        
        assert "Consolas" in html or "monospace" in html
    
    def test_export_html_education_template(self):
        """测试导出教育风格 HTML"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("教学演示", template="education")
        
        exporter = PPTExporter()
        html = exporter.export_html(outline, template="education")
        
        assert "Arial" in html or "sans-serif" in html
    
    def test_export_to_file_markdown(self):
        """测试导出到 Markdown 文件"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("文件测试", template="business")
        
        exporter = PPTExporter()
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            filename = f.name
        
        try:
            exporter.export_to_file(outline, filename, format="markdown")
            
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            assert "# 文件测试" in content
        finally:
            os.unlink(filename)
    
    def test_export_to_file_html(self):
        """测试导出到 HTML 文件"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("文件测试", template="business")
        
        exporter = PPTExporter()
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
            filename = f.name
        
        try:
            exporter.export_to_file(outline, filename, format="html")
            
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            assert "<!DOCTYPE html>" in content
        finally:
            os.unlink(filename)
    
    def test_invalid_format(self):
        """测试无效格式"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        exporter = PPTExporter()
        
        with pytest.raises(ValueError):
            exporter.export_to_file(outline, "test.txt", format="invalid")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
