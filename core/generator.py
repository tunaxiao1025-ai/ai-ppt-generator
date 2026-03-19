"""PPT Outline Generator Module"""
from typing import Dict, List, Optional
from templates import get_template


class PresentationOutline:
    """演示文稿大纲"""
    
    def __init__(self, title: str, template: str = "business"):
        self.title = title
        self.template = template
        self.slides: List[Dict] = []
    
    def add_slide(self, slide_type: str, title: str, content: Dict):
        """添加幻灯片"""
        self.slides.append({
            "type": slide_type,
            "title": title,
            "content": content
        })
    
    def to_dict(self) -> Dict:
        return {
            "title": self.title,
            "template": self.template,
            "slides": self.slides
        }


class AIPTGenerator:
    """AI PPT 生成器"""
    
    TEMPLATES = ["business", "tech", "education"]
    
    def __init__(self):
        self.template_registry = {}
    
    def generate_outline(self, topic: str, template: str = "business", 
                        slide_count: Optional[int] = None) -> PresentationOutline:
        """生成演示文稿大纲
        
        Args:
            topic: 演示主题
            template: 模板类型
            slide_count: 幻灯片数量，None 表示使用模板默认值
            
        Returns:
            PresentationOutline 对象
        """
        if template not in self.TEMPLATES:
            raise ValueError(f"Unknown template: {template}. Choose from {self.TEMPLATES}")
        
        template_obj = get_template(template)
        
        outline = PresentationOutline(topic, template)
        
        # 生成标题页
        outline.add_slide("title", "封面", {
            "main_title": topic,
            "subtitle": template_obj.get_subtitle()
        })
        
        # 生成目录页
        outline.add_slide("toc", "目录", {
            "toc_items": template_obj.get_toc_items()
        })
        
        # 生成内容幻灯片
        content_slides = template_obj.generate_content_slides(topic, slide_count)
        for slide in content_slides:
            outline.add_slide(slide["type"], slide["title"], slide["content"])
        
        # 生成总结页
        outline.add_slide("summary", "总结", {
            "points": template_obj.get_summary_points()
        })
        
        # 生成问答页
        outline.add_slide("qa", "问答", {
            "message": "谢谢！欢迎提问"
        })
        
        return outline
    
    def generate_custom_outline(self, topic: str, sections: List[str], 
                                template: str = "business") -> PresentationOutline:
        """根据自定义章节生成大纲
        
        Args:
            topic: 演示主题
            sections: 自定义章节列表
            template: 模板类型
            
        Returns:
            PresentationOutline 对象
        """
        if template not in self.TEMPLATES:
            raise ValueError(f"Unknown template: {template}")
        
        template_obj = get_template(template)
        
        outline = PresentationOutline(topic, template)
        
        # 标题页
        outline.add_slide("title", "封面", {
            "main_title": topic,
            "subtitle": template_obj.get_subtitle()
        })
        
        # 目录页
        outline.add_slide("toc", "目录", {
            "toc_items": sections
        })
        
        # 内容页
        for section in sections:
            outline.add_slide("content", section, {
                "bullet_points": [
                    f"{section} 要点 1",
                    f"{section} 要点 2",
                    f"{section} 要点 3"
                ]
            })
        
        # 总结页
        outline.add_slide("summary", "总结", {
            "points": [f"回顾 {s}" for s in sections]
        })
        
        # 问答页
        outline.add_slide("qa", "问答", {
            "message": "谢谢！欢迎提问"
        })
        
        return outline
