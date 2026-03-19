"""Tests for Slide Manager Module"""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.generator import AIPTGenerator, PresentationOutline
from core.slide_manager import SlideManager


class TestSlideManager:
    """测试幻灯片管理器"""
    
    def test_init_with_outline(self):
        """测试使用大纲初始化"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        assert manager.outline is not None
        assert manager.get_slide_count() > 0
    
    def test_init_without_outline(self):
        """测试无大纲初始化"""
        manager = SlideManager()
        assert manager.outline is None
        assert manager.get_slide_count() == 0
    
    def test_set_outline(self):
        """测试设置大纲"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager()
        manager.set_outline(outline)
        
        assert manager.outline is not None
    
    def test_add_slide(self):
        """测试添加幻灯片"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        initial_count = manager.get_slide_count()
        
        manager.add_slide("content", "新幻灯片", {"points": ["a", "b"]})
        
        assert manager.get_slide_count() == initial_count + 1
    
    def test_add_slide_invalid_type(self):
        """测试添加无效类型幻灯片"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        with pytest.raises(ValueError):
            manager.add_slide("invalid", "测试", {})
    
    def test_add_slide_no_outline(self):
        """测试无大纲时添加幻灯片"""
        manager = SlideManager()
        
        with pytest.raises(ValueError):
            manager.add_slide("content", "测试", {})
    
    def test_remove_slide(self):
        """测试删除幻灯片"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        initial_count = manager.get_slide_count()
        
        manager.remove_slide(-1)  # 删除最后一页（除了标题页）
        
        assert manager.get_slide_count() == initial_count - 1
    
    def test_remove_slide_invalid_index(self):
        """测试删除无效索引"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        with pytest.raises(IndexError):
            manager.remove_slide(999)
    
    def test_reorder_slide(self):
        """测试重新排序"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        # 获取第二页和第三页的标题
        slides_before = [s["title"] for s in manager.get_all_slides()]
        
        manager.reorder_slide(2, 1)
        
        slides_after = [s["title"] for s in manager.get_all_slides()]
        
        assert slides_before != slides_after
    
    def test_get_slide(self):
        """测试获取幻灯片"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        slide = manager.get_slide(0)
        assert slide is not None
        assert "title" in slide
    
    def test_update_slide(self):
        """测试更新幻灯片"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        manager.update_slide(1, title="更新标题", content={"new": "content"})
        
        slide = manager.get_slide(1)
        assert slide["title"] == "更新标题"
    
    def test_get_slide_count(self):
        """测试获取幻灯片数量"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        count = manager.get_slide_count()
        assert count > 0
    
    def test_find_slide_by_title(self):
        """测试根据标题查找"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        index = manager.find_slide_by_title("封面")
        assert index is not None
        assert index == 0
    
    def test_find_slide_not_found(self):
        """测试查找不存在的标题"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        index = manager.find_slide_by_title("不存在的标题")
        assert index is None
    
    def test_get_slides_by_type(self):
        """测试根据类型获取"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        content_slides = manager.get_slides_by_type("content")
        assert isinstance(content_slides, list)
    
    def test_clear_slides(self):
        """测试清空幻灯片"""
        generator = AIPTGenerator()
        outline = generator.generate_outline("测试", template="business")
        
        manager = SlideManager(outline)
        
        assert manager.get_slide_count() > 1
        
        manager.clear()
        
        # 应该保留标题页
        assert manager.get_slide_count() == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
