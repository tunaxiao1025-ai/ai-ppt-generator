"""Business Template - 商业演示模板"""
from typing import Dict, List, Optional


class BusinessTemplate:
    """商业演示模板 - 专业简洁风格"""
    
    def __init__(self):
        self.name = "business"
        self.default_slide_count = 5
    
    def get_subtitle(self) -> str:
        """获取副标题"""
        return "商业演示 | Business Presentation"
    
    def get_toc_items(self) -> List[str]:
        """获取目录项"""
        return [
            "背景介绍",
            "市场分析",
            "解决方案",
            "实施方案",
            "预期成果"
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
                "title": "背景介绍",
                "content": {
                    "bullet_points": [
                        f"{topic} 的行业背景",
                        "当前市场现状与挑战",
                        "为什么要关注这个问题",
                        "抓住机遇的重要性"
                    ]
                }
            },
            {
                "type": "content",
                "title": "市场分析",
                "content": {
                    "bullet_points": [
                        "目标市场规模与增长趋势",
                        "竞争对手分析",
                        "用户需求洞察",
                        "市场机会与威胁"
                    ]
                }
            },
            {
                "type": "content",
                "title": "解决方案",
                "content": {
                    "bullet_points": [
                        f"{topic} 的核心方案",
                        "方案创新点与优势",
                        "技术实现路径",
                        "差异化竞争优势"
                    ]
                }
            },
            {
                "type": "content",
                "title": "实施方案",
                "content": {
                    "bullet_points": [
                        "项目阶段规划",
                        "关键里程碑",
                        "资源需求与预算",
                        "团队分工与职责"
                    ]
                }
            },
            {
                "type": "content",
                "title": "预期成果",
                "content": {
                    "bullet_points": [
                        "业务指标预期",
                        "ROI 分析",
                        "长期价值创造",
                        "下一步计划"
                    ]
                }
            }
        ]
        
        return slides[:count]
    
    def get_summary_points(self) -> List[str]:
        """获取总结要点"""
        return [
            "抓住市场机遇",
            "创新解决方案",
            "明确实施路径",
            "期待合作共赢"
        ]
