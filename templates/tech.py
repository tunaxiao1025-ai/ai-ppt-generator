"""Tech Template - 技术演示模板"""
from typing import Dict, List, Optional


class TechTemplate:
    """技术演示模板 - 现代科技感风格"""
    
    def __init__(self):
        self.name = "tech"
        self.default_slide_count = 5
    
    def get_subtitle(self) -> str:
        """获取副标题"""
        return "技术分享 | Tech Presentation"
    
    def get_toc_items(self) -> List[str]:
        """获取目录项"""
        return [
            "概述",
            "技术架构",
            "核心功能",
            "实现细节",
            "性能优化"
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
                "title": "概述",
                "content": {
                    "bullet_points": [
                        f"{topic} 简介",
                        "技术背景与动机",
                        "目标与预期效果",
                        "应用场景"
                    ]
                }
            },
            {
                "type": "content",
                "title": "技术架构",
                "content": {
                    "bullet_points": [
                        "系统架构设计",
                        "技术栈选择",
                        "模块划分",
                        "数据流设计"
                    ]
                }
            },
            {
                "type": "content",
                "title": "核心功能",
                "content": {
                    "bullet_points": [
                        "主要功能特性",
                        "核心算法",
                        "API 设计",
                        "用户体验优化"
                    ]
                }
            },
            {
                "type": "content",
                "title": "实现细节",
                "content": {
                    "bullet_points": [
                        "关键代码片段",
                        "技术难点攻克",
                        "最佳实践",
                        "代码质量保证"
                    ]
                }
            },
            {
                "type": "content",
                "title": "性能优化",
                "content": {
                    "bullet_points": [
                        "性能瓶颈分析",
                        "优化策略",
                        "测试结果",
                        "未来改进方向"
                    ]
                }
            }
        ]
        
        return slides[:count]
    
    def get_summary_points(self) -> List[str]:
        """获取总结要点"""
        return [
            "技术创新点",
            "架构设计理念",
            "性能优化成果",
            "开源与贡献"
        ]
