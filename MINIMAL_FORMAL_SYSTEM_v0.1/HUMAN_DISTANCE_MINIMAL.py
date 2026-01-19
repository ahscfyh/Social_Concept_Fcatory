#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
心理分离函数(PSF)形式化系统 v0.1 - 极简实现

这是一个最小可被攻击的形式化系统，仅包含核心功能：
1. 心理分离函数(PSF)的形式化定义
2. 核心性质的实现
3. 可计算的近似模型
4. 最小时间演化模型
5. 明确的边界声明
"""

from enum import Enum
from typing import Dict, Tuple, Optional

class PSFDimension(Enum):
    """心理分离函数(PSF)维度枚举"""
    SIMILARITY = "similarity"      # 相似度 (0-1)
    FAMILIARITY = "familiarity"      # 熟悉度 (0-1)
    INTIMACY = "intimacy"          # 亲密度 (0-1)
    STATUS_DIFFERENCE = "status_difference"  # 地位差异 (0-1)
    CULTURAL_DIFFERENCE = "cultural_difference"  # 文化差异 (0-1)

class PSFFormalSystem:
    """心理分离函数(PSF)形式化系统的极简实现"""
    
    def __init__(self):
        # 核心权重分配（基于社会心理学经验值）
        self.weights = {
            PSFDimension.SIMILARITY: 0.3,
            PSFDimension.FAMILIARITY: 0.25,
            PSFDimension.INTIMACY: 0.2,
            PSFDimension.STATUS_DIFFERENCE: 0.15,
            PSFDimension.CULTURAL_DIFFERENCE: 0.1
        }
        # 时间演化模型参数
        self.alpha = 0.15  # 响应系数
        self.beta = 0.05   # 衰减系数
        self.baseline_psf = 0.5  # 基线分离度
    
    def calculate_psf(self, dimensions: Dict[PSFDimension, float]) -> float:
        """计算心理分离函数(PSF)
        
        Args:
            dimensions: 包含各维度值的字典 (0-1)
            
        Returns:
            float: PSF综合值 (0-1)
        """
        total = 0.0
        
        for dim, value in dimensions.items():
            # 验证输入范围
            if not 0 <= value <= 1:
                raise ValueError(f"维度值必须在0-1之间: {dim.value} = {value}")
            
            # 应用权重
            weight = self.weights[dim]
            
            # 计算维度贡献
            if dim in [PSFDimension.STATUS_DIFFERENCE, PSFDimension.CULTURAL_DIFFERENCE]:
                # 差异维度：值越大，PSF越大
                contribution = value * weight
            else:
                # 相似维度：值越大，PSF越小
                contribution = (1 - value) * weight
            
            total += contribution
        
        # 确保结果在0-1范围内
        return max(0.0, min(1.0, round(total, 4)))
    
    def evolve_psf(self, current_psf: float, interaction: float, alpha: Optional[float] = None, beta: Optional[float] = None) -> float:
        """最小时间演化模型
        
        Args:
            current_psf: 当前PSF值 (0-1)
            interaction: 交互强度 (-1到1)
            alpha: 响应系数，默认使用系统值
            beta: 衰减系数，默认使用系统值
            
        Returns:
            float: 下一时刻的PSF值 (0-1)
        """
        if alpha is None:
            alpha = self.alpha
        if beta is None:
            beta = self.beta
        
        # 应用更新公式
        next_psf = current_psf + alpha * (interaction - beta * (current_psf - self.baseline_psf))
        
        # 确保结果在0-1范围内
        return max(0.0, min(1.0, round(next_psf, 4)))
    
    def get_properties(self) -> Dict[str, str]:
        """获取系统的核心性质"""
        return {
            "单调性": "相似度/熟悉度/亲密度与PSF呈负相关；地位/文化差异与PSF呈正相关",
            "响应性": "个体间交互会影响PSF的维度值，进而改变PSF",
            "极值性": "存在最小值0（完全亲密）和最大值1（完全陌生）",
            "非对称性": "PSF(u, v) ≠ PSF(v, u)（一般情况下）",
            "同一性": "PSF(u, u) = 0，个体对自身的分离度为0"
        }
    
    def get_boundaries(self) -> Dict[str, Tuple[list, list]]:
        """获取系统的适用边界"""
        return {
            "有效场景": [
                "日常人际关系评估",
                "社交网络分析",
                "团队凝聚力评估",
                "心理咨询中的关系分析"
            ],
            "失效场景": [
                "极端情境（如紧急救援、战争）",
                "病理性人际关系（如精神疾病患者）",
                "跨文化极端差异（如原始部落与现代社会）",
                "瞬间决策场景（如一见钟情）"
            ]
        }
    
    def get_counterexamples(self) -> Dict[str, str]:
        """获取系统的反例"""
        return {
            "欢喜冤家": "高相似度+高冲突频率→PSF小，系统可能误判",
            "表面亲密": "高熟悉度+低情感连接→PSF大，系统可能误判",
            "患难见真情": "低熟悉度+共同危机→PSF急剧减小，系统初始预测偏差"
        }
    
    def get_vulnerabilities(self) -> Dict[str, str]:
        """获取系统的可攻击点"""
        return {
            "权重分配": "权重基于经验值，缺乏大规模实证数据支持",
            "维度独立性": "假设各维度相互独立，忽略了维度间的交互效应",
            "情境缺失": "未考虑情境因素对PSF的强烈调节作用",
            "测量有效性": "维度测量方法的有效性和可靠性未经验证",
            "文化偏见": "权重分配可能存在文化偏见，在非西方文化中适用性未知"
        }

def main():
    """演示极简系统的使用"""
    print("心理分离函数(PSF)形式化系统 v0.1")
    print("=" * 40)
    
    # 创建系统实例
    system = PSFFormalSystem()
    
    # 示例1：亲密关系
    print("\n1. 亲密关系示例：")
    close_dimensions = {
        PSFDimension.SIMILARITY: 0.85,
        PSFDimension.FAMILIARITY: 0.92,
        PSFDimension.INTIMACY: 0.88,
        PSFDimension.STATUS_DIFFERENCE: 0.15,
        PSFDimension.CULTURAL_DIFFERENCE: 0.10
    }
    close_psf = system.calculate_psf(close_dimensions)
    print(f"   PSF值: {close_psf}")
    print(f"   解释: {'亲密' if close_psf < 0.3 else '一般' if close_psf < 0.7 else '疏远'}")
    
    # 示例2：陌生关系
    print("\n2. 陌生关系示例：")
    stranger_dimensions = {
        PSFDimension.SIMILARITY: 0.25,
        PSFDimension.FAMILIARITY: 0.05,
        PSFDimension.INTIMACY: 0.02,
        PSFDimension.STATUS_DIFFERENCE: 0.65,
        PSFDimension.CULTURAL_DIFFERENCE: 0.70
    }
    stranger_psf = system.calculate_psf(stranger_dimensions)
    print(f"   PSF值: {stranger_psf}")
    print(f"   解释: {'亲密' if stranger_psf < 0.3 else '一般' if stranger_psf < 0.7 else '疏远'}")
    
    # 示例3：时间演化模型
    print("\n3. 时间演化模型示例：")
    current_psf = 0.5  # 基线PSF
    print(f"   初始PSF值: {current_psf}")
    
    # 正向交互（合作）
    next_psf = system.evolve_psf(current_psf, interaction=0.3)
    print(f"   正向交互后PSF值: {next_psf}")
    
    # 负向交互（冲突）
    conflict_psf = system.evolve_psf(next_psf, interaction=-0.2)
    print(f"   负向交互后PSF值: {conflict_psf}")
    
    # 无交互（回归基线）
    baseline_psf = system.evolve_psf(conflict_psf, interaction=0.0)
    print(f"   无交互后PSF值: {baseline_psf}")
    
    # 显示核心性质
    print("\n4. 核心性质：")
    for name, desc in system.get_properties().items():
        print(f"   {name}: {desc}")
    
    # 显示可攻击点
    print("\n5. 可攻击点：")
    for point, issue in system.get_vulnerabilities().items():
        print(f"   {point}: {issue}")
    
    # 显示反例
    print("\n6. 反例：")
    for example, desc in system.get_counterexamples().items():
        print(f"   {example}: {desc}")
    
    print("\n" + "=" * 40)
    print("系统已完成 - 最小可被攻击的形式化系统")

if __name__ == "__main__":
    main()