#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
社科形式化同质化系统 - 人心距模型

系统说明：
1. 将社科概念（人心距）作为工厂原料
2. 通过形式化处理生成可验证的模型假设
3. 设计最小可被攻击系统，便于验证和改进

人心距定义：
指人与人之间心理距离的度量，基于心理学的社会距离理论，
通过可量化维度构建形式化模型。
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional
from enum import Enum

class DistanceDimension(Enum):
    """人心距维度枚举"""
    SIMILARITY = "similarity"  # 相似度：价值观、兴趣爱好匹配度
    FAMILIARITY = "familiarity"  # 熟悉度：交往频率和深度
    INTIMACY = "intimacy"  # 亲密度：情感连接程度
    STATUS_DIFFERENCE = "status_difference"  # 地位差异：社会经济地位差距
    CULTURAL_DIFFERENCE = "cultural_difference"  # 文化差异：背景差异程度

@dataclass
class SocialConcept:
    """社科概念原料类"""
    name: str  # 概念名称
    dimensions: Dict[DistanceDimension, float]  # 各维度值 (0-1)
    context: Optional[str] = None  # 概念背景
    source: Optional[str] = None  # 概念来源

@dataclass
class FormulatedModel:
    """形式化模型产品类"""
    concept_name: str  # 原概念名称
    model_type: str  # 模型类型
    parameters: Dict[str, float]  # 模型参数
    assumptions: List[str]  # 模型假设
    prediction_formula: str  # 预测公式
    vulnerability_points: List[str]  # 可攻击点

class ConceptFactory:
    """社科概念加工厂"""
    
    def __init__(self):
        self.name = "人心距形式化加工厂"
        self.version = "1.0"
    
    def validate_raw_material(self, concept: SocialConcept) -> Tuple[bool, str]:
        """验证原料是否符合要求"""
        # 检查维度值是否在0-1范围内
        for dim, value in concept.dimensions.items():
            if not 0 <= value <= 1:
                return False, f"维度 {dim.value} 值 {value} 超出范围 [0,1]"
        
        # 检查是否包含必要维度
        required_dims = [DistanceDimension.SIMILARITY, DistanceDimension.FAMILIARITY]
        for dim in required_dims:
            if dim not in concept.dimensions:
                return False, f"缺少必要维度 {dim.value}"
        
        return True, "原料验证通过"
    
    def process_human_distance(self, concept: SocialConcept) -> FormulatedModel:
        """处理人心距概念，生成形式化模型"""
        # 验证原料
        is_valid, message = self.validate_raw_material(concept)
        if not is_valid:
            raise ValueError(f"原料验证失败: {message}")
        
        # 计算各维度权重（基于心理学研究的权重分配）
        weights = {
            DistanceDimension.SIMILARITY: 0.3,
            DistanceDimension.FAMILIARITY: 0.25,
            DistanceDimension.INTIMACY: 0.2,
            DistanceDimension.STATUS_DIFFERENCE: 0.15,
            DistanceDimension.CULTURAL_DIFFERENCE: 0.1
        }
        
        # 计算人心距综合值
        # 注意：地位差异和文化差异越大，人心距越大（需要取1-value）
        distance_score = 0.0
        
        for dim, value in concept.dimensions.items():
            if dim in [DistanceDimension.STATUS_DIFFERENCE, DistanceDimension.CULTURAL_DIFFERENCE]:
                # 差异维度：值越大，距离越大
                weighted_value = value * weights[dim]
            else:
                # 相似/熟悉/亲密维度：值越大，距离越小
                weighted_value = (1 - value) * weights[dim]
            
            distance_score += weighted_value
        
        # 生成模型参数
        parameters = {
            "distance_score": round(distance_score, 4),
            "similarity_weight": weights[DistanceDimension.SIMILARITY],
            "familiarity_weight": weights[DistanceDimension.FAMILIARITY],
            "intimacy_weight": weights[DistanceDimension.INTIMACY],
            "status_weight": weights[DistanceDimension.STATUS_DIFFERENCE],
            "cultural_weight": weights[DistanceDimension.CULTURAL_DIFFERENCE]
        }
        
        # 生成模型假设
        assumptions = [
            f"人心距与相似度呈负相关（相关系数: {-weights[DistanceDimension.SIMILARITY]}",
            f"人心距与熟悉度呈负相关（相关系数: {-weights[DistanceDimension.FAMILIARITY]}",
            f"人心距与地位差异呈正相关（相关系数: {weights[DistanceDimension.STATUS_DIFFERENCE]}",
            f"人心距综合值在0-1范围内，值越大表示心理距离越远",
            "模型权重基于社会心理学研究的经验值分配"
        ]
        
        # 预测公式
        prediction_formula = """H = (1-S)*w_S + (1-F)*w_F + (1-I)*w_I + D*w_D + C*w_C
        其中：
        H = 人心距综合值
        S = 相似度, F = 熟悉度, I = 亲密度
        D = 地位差异, C = 文化差异
        w_* = 各维度权重"""
        
        # 可攻击点设计
        vulnerability_points = [
            "维度权重分配缺乏实证数据支持",
            "假设各维度之间相互独立，忽略维度间的交互效应",
            "未考虑情境因素对人心距的调节作用",
            "维度测量方法的有效性未经验证",
            "文化差异的定义和测量存在文化偏见"
        ]
        
        return FormulatedModel(
            concept_name=concept.name,
            model_type="人心距形式化模型",
            parameters=parameters,
            assumptions=assumptions,
            prediction_formula=prediction_formula,
            vulnerability_points=vulnerability_points
        )
    
    def analyze_vulnerability(self, model: FormulatedModel) -> Dict[str, str]:
        """分析模型的可攻击点及其影响"""
        vulnerability_analysis = {}
        
        for i, point in enumerate(model.vulnerability_points, 1):
            if "权重分配" in point:
                impact = "可能导致模型预测偏差，影响不同维度对人心距的解释力"
                test_method = "通过实证研究重新标定权重，比较预测结果差异"
            elif "相互独立" in point:
                impact = "忽略维度间交互效应可能导致预测精度下降"
                test_method = "引入交互项重新建模，比较模型拟合度"
            elif "情境因素" in point:
                impact = "在不同情境下模型预测能力可能显著不同"
                test_method = "在多种情境下验证模型，分析情境调节效应"
            elif "测量方法" in point:
                impact = "维度测量的不准确会累积到最终结果中"
                test_method = "使用多种测量工具验证维度值的一致性"
            elif "文化偏见" in point:
                impact = "模型在跨文化应用中可能存在系统偏差"
                test_method = "在不同文化背景下测试模型的预测能力"
            else:
                impact = "未知影响"
                test_method = "需要进一步分析"
            
            vulnerability_analysis[f"攻击点_{i}"] = {
                "point": point,
                "impact": impact,
                "test_method": test_method
            }
        
        return vulnerability_analysis

class SystemEvaluator:
    """系统评估器"""
    
    @staticmethod
    def test_model_prediction(model: FormulatedModel, test_data: List[SocialConcept]) -> Dict:
        """测试模型预测能力"""
        factory = ConceptFactory()
        results = []
        
        for concept in test_data:
            try:
                test_model = factory.process_human_distance(concept)
                results.append({
                    "concept": concept.name,
                    "predicted_distance": test_model.parameters["distance_score"],
                    "status": "success"
                })
            except Exception as e:
                results.append({
                    "concept": concept.name,
                    "error": str(e),
                    "status": "error"
                })
        
        return {
            "test_cases": len(results),
            "success_rate": sum(1 for r in results if r["status"] == "success") / len(results),
            "results": results
        }

def main():
    """主函数"""
    print("=" * 60)
    print("社科形式化同质化系统 - 人心距模型")
    print("=" * 60)
    
    # 创建概念工厂
    factory = ConceptFactory()
    
    # 示例1：亲密关系的人心距
    close_relationship = SocialConcept(
        name="亲密关系人心距",
        dimensions={
            DistanceDimension.SIMILARITY: 0.85,
            DistanceDimension.FAMILIARITY: 0.92,
            DistanceDimension.INTIMACY: 0.88,
            DistanceDimension.STATUS_DIFFERENCE: 0.15,
            DistanceDimension.CULTURAL_DIFFERENCE: 0.10
        },
        context="情侣关系",
        source="社会心理学实证研究"
    )
    
    # 示例2：陌生人的人心距
    stranger_relationship = SocialConcept(
        name="陌生人人心距",
        dimensions={
            DistanceDimension.SIMILARITY: 0.25,
            DistanceDimension.FAMILIARITY: 0.05,
            DistanceDimension.INTIMACY: 0.02,
            DistanceDimension.STATUS_DIFFERENCE: 0.65,
            DistanceDimension.CULTURAL_DIFFERENCE: 0.70
        },
        context="初次见面",
        source="社会心理学理论"
    )
    
    # 处理概念
    print("\n1. 处理亲密关系概念...")
    close_model = factory.process_human_distance(close_relationship)
    print(f"   人心距综合值: {close_model.parameters['distance_score']:.4f}")
    print(f"   模型假设数量: {len(close_model.assumptions)}")
    
    print("\n2. 处理陌生人概念...")
    stranger_model = factory.process_human_distance(stranger_relationship)
    print(f"   人心距综合值: {stranger_model.parameters['distance_score']:.4f}")
    
    # 分析可攻击点
    print("\n3. 分析模型可攻击点...")
    vulnerability_analysis = factory.analyze_vulnerability(close_model)
    for key, info in vulnerability_analysis.items():
        print(f"   {key}: {info['point']}")
        print(f"      影响: {info['impact']}")
        print(f"      验证方法: {info['test_method']}")
    
    # 测试系统
    print("\n4. 系统预测测试...")
    evaluator = SystemEvaluator()
    test_data = [close_relationship, stranger_relationship]
    test_results = evaluator.test_model_prediction(close_model, test_data)
    print(f"   测试用例数: {test_results['test_cases']}")
    print(f"   成功率: {test_results['success_rate']:.2%}")
    
    print("\n=" * 60)
    print("最小可被攻击系统已构建完成")
    print("可攻击点已标识，可进行验证和改进")
    print("=" * 60)

if __name__ == "__main__":
    main()