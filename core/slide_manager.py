"""Slide Manager Module - 幻灯片管理"""
from typing import Dict, List, Optional
from .generator import PresentationOutline


class SlideManager:
    """幻灯片管理器"""
    
    SLIDE_TYPES = ["title", "toc", "content", "summary", "qa"]
    
    def __init__(self, outline: Optional[PresentationOutline] = None):
        """初始化幻灯片管理器
        
        Args:
            outline: 演示文稿大纲，None 则创建新的
        """
        self.outline = outline
    
    def set_outline(self, outline: PresentationOutline):
        """设置大纲"""
        self.outline = outline
    
    def add_slide(self, slide_type: str, title: str, content: Dict, 
                  position: Optional[int] = None):
        """添加幻灯片
        
        Args:
            slide_type: 幻灯片类型
            title: 幻灯片标题
            content: 幻灯片内容
            position: 插入位置，None 表示末尾
        """
        if self.outline is None:
            raise ValueError("No outline set. Use set_outline() first.")
        
        if slide_type not in self.SLIDE_TYPES:
            raise ValueError(f"Invalid slide type: {slide_type}")
        
        slide = {
            "type": slide_type,
            "title": title,
            "content": content
        }
        
        if position is None:
            self.outline.slides.append(slide)
        else:
            self.outline.slides.insert(position, slide)
    
    def remove_slide(self, index: int):
        """删除幻灯片
        
        Args:
            index: 幻灯片索引（支持负数索引）
        """
        if self.outline is None:
            raise ValueError("No outline set. Use set_outline() first.")
        
        # 处理负数索引
        if index < 0:
            index = len(self.outline.slides) + index
        
        if 0 <= index < len(self.outline.slides):
            self.outline.slides.pop(index)
        else:
            raise IndexError(f"Slide index out of range: {index}")
    
    def reorder_slide(self, old_index: int, new_index: int):
        """重新排序幻灯片
        
        Args:
            old_index: 原始位置
            new_index: 新位置
        """
        if self.outline is None:
            raise ValueError("No outline set. Use set_outline() first.")
        
        slides = self.outline.slides
        if 0 <= old_index < len(slides) and 0 <= new_index < len(slides):
            slide = slides.pop(old_index)
            slides.insert(new_index, slide)
        else:
            raise IndexError("Slide index out of range")
    
    def get_slide(self, index: int) -> Dict:
        """获取幻灯片
        
        Args:
            index: 幻灯片索引
            
        Returns:
            幻灯片数据
        """
        if self.outline is None:
            raise ValueError("No outline set. Use set_outline() first.")
        
        return self.outline.slides[index]
    
    def update_slide(self, index: int, title: Optional[str] = None, 
                    content: Optional[Dict] = None):
        """更新幻灯片
        
        Args:
            index: 幻灯片索引
            title: 新标题
            content: 新内容
        """
        if self.outline is None:
            raise ValueError("No outline set. Use set_outline() first.")
        
        if 0 <= index < len(self.outline.slides):
            if title is not None:
                self.outline.slides[index]["title"] = title
            if content is not None:
                self.outline.slides[index]["content"] = content
        else:
            raise IndexError(f"Slide index out of range: {index}")
    
    def get_slide_count(self) -> int:
        """获取幻灯片数量"""
        if self.outline is None:
            return 0
        return len(self.outline.slides)
    
    def get_all_slides(self) -> List[Dict]:
        """获取所有幻灯片"""
        if self.outline is None:
            return []
        return self.outline.slides.copy()
    
    def find_slide_by_title(self, title: str) -> Optional[int]:
        """根据标题查找幻灯片
        
        Args:
            title: 幻灯片标题
            
        Returns:
            幻灯片索引，未找到返回 None
        """
        if self.outline is None:
            return None
        
        for i, slide in enumerate(self.outline.slides):
            if slide["title"] == title:
                return i
        return None
    
    def get_slides_by_type(self, slide_type: str) -> List[Dict]:
        """根据类型获取幻灯片
        
        Args:
            slide_type: 幻灯片类型
            
        Returns:
            匹配的幻灯片列表
        """
        if self.outline is None:
            return []
        
        return [s for s in self.outline.slides if s["type"] == slide_type]
    
    def clear(self):
        """清空所有幻灯片（保留标题页）"""
        if self.outline is not None and len(self.outline.slides) > 0:
            # 保留第一页（标题页）
            self.outline.slides = [self.outline.slides[0]]
