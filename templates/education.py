"""Education Template - 教育演示模板"""
from typing import Dict, List, Optional


class EducationTemplate:
    """教育演示模板 - 清晰易懂风格"""
    
    def __init__(self):
        self.name = "education"
        self.default_slide_count = 5
    
    def get_subtitle(self) -> str:
        """获取副标题"""
        return "教学演示 | Educational Presentation"
    
    def get_toc_items(self) -> List[str]:
        """获取目录项"""
        return [
            "学习目标",
            "知识讲解",
            "案例分析",
            "实践操作",
            "复习总结"
        ]
    
    def generate_content_slides(self, topic: str, 
                                 slide_count: Optional[int] = None) -> List[Dict]:
        """生成内容幻灯片
        
        Args:
            topic: 演示主题
            slide_count: 幻灯片数量
            
        Returns:
            幻灯片列表
        """
        count = slide_count or self.default_slide_count
        
        slides = [
            {
                "type": "content",
                "title": "学习目标",
                "content": {
                    "bullet_points": [
                        f"掌握 {topic} 的基本概念",
                        "理解核心原理",
                        "学会实际应用",
                        "培养解决问题的能力"
                    ]
                }
            },
            {
                "type": "content",
                "title": "知识讲解",
                "content": {
                    "bullet_points": [
                        f"{topic} 的定义",
                        "基本原理与机制",
                        "关键知识点",
                        "常见误区"
                    ]
                }
            },
            {
                "type": "content",
                "title": "案例分析",
                "content": {
                    "bullet_points": [
                        "经典案例介绍",
                        "案例分析步骤",
                        "实际问题解决",
                        "经验教训总结"
                    ]
                }
            },
            {
                "type": "content",
                "title": "实践操作",
                "content": {
                    "bullet_points": [
                        "动手练习",
                        "步骤演示",
                        "常见问题处理",
                        "技巧与窍门"
                    ]
                }
            },
            {
                "type": "content",
                "title": "复习总结",
                "content": {
                    "bullet_points": [
                        "知识点回顾",
                        "重点难点复习",
                        "课后作业",
                        "拓展学习资源"
                    ]
                }
            }
        ]
        
        return slides[:count]
    
    def get_summary_points(self) -> List[str]:
        """获取总结要点"""
        return [
            "核心知识点回顾",
            "实际应用场景",
            "学习方法建议",
            "继续深入学习"
        ]
