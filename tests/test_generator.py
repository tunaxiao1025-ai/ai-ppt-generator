"""Tests for Generator Module"""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.generator import AIPTGenerator, PresentationOutline


class TestAIPTGenerator:
    """测试 AIPT 生成器"""
    
    def test_init(self):
        """测试初始化"""
        generator = AIPTGenerator()
        assert generator is not None
        assert generator.TEMPLATES == ["business", "tech", "education"]
    
    def test_generate_outline_business(self):
        """测试生成商业模板大纲"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("产品发布会", template="business")
        
        assert outline is not None
        assert outline.title == "产品发布会"
        assert outline.template == "business"
        assert len(outline.slides) > 0
        
        # 验证有标题页
        assert outline.slides[0]["type"] == "title"
        assert outline.slides[0]["content"]["main_title"] == "产品发布会"
    
    def test_generate_outline_tech(self):
        """测试生成技术模板大纲"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("Python 教程", template="tech")
        
        assert outline is not None
        assert outline.template == "tech"
        assert len(outline.slides) > 0
    
    def test_generate_outline_education(self):
        """测试生成教育模板大纲"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("数学基础", template="education")
        
        assert outline is not None
        assert outline.template == "education"
        assert len(outline.slides) > 0
    
    def test_invalid_template(self):
        """测试无效模板"""
        generator = AIPTGenerator()
        
        with pytest.raises(ValueError):
            generator.generate_outline("测试", template="invalid")
    
    def test_custom_slide_count(self):
        """测试自定义幻灯片数量"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business", slide_count=3)
        
        # 内容页数量应等于 slide_count
        content_slides = [s for s in outline.slides if s["type"] == "content"]
        assert len(content_slides) == 3
    
    def test_generate_custom_outline(self):
        """测试生成自定义大纲"""
        generator = AIPTGenerator()
        sections = ["第一章", "第二章", "第三章"]
        outline = generator.generate_custom_outline("自定义主题", sections, template="tech")
        
        assert outline is not None
        assert outline.title == "自定义主题"
        
        # 验证内容页数量等于章节数
        content_slides = [s for s in outline.slides if s["type"] == "content"]
        assert len(content_slides) == 3
    
    def test_outline_to_dict(self):
        """测试大纲转字典"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        data = outline.to_dict()
        
        assert "title" in data
        assert "template" in data
        assert "slides" in data
        assert isinstance(data["slides"], list)


class TestPresentationOutline:
    """测试 PresentationOutline 类"""
    
    def test_add_slide(self):
        """测试添加幻灯片"""
        outline = PresentationOutline("测试", "business")
        
        outline.add_slide("content", "测试标题", {"points": ["a", "b"]})
        
        assert len(outline.slides) == 1
        assert outline.slides[0]["type"] == "content"
        assert outline.slides[0]["title"] == "测试标题"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
