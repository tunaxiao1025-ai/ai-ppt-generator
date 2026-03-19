"""Templates Module"""
from .business import BusinessTemplate
from .tech import TechTemplate
from .education import EducationTemplate


TEMPLATES = {
    "business": BusinessTemplate(),
    "tech": TechTemplate(),
    "education": EducationTemplate()
}


def get_template(name: str):
    """获取模板实例
    
    Args:
        name: 模板名称
        
    Returns:
        模板对象
    """
    if name not in TEMPLATES:
        raise ValueError(f"Template not found: {name}")
    return TEMPLATES[name]


def list_templates():
    """列出所有可用模板"""
    return list(TEMPLATES.keys())


__all__ = ['get_template', 'list_templates', 'BusinessTemplate', 'TechTemplate', 'EducationTemplate']
