import numpy as np
from formulated_model import FormulatedModel
from distance_dimension import DistanceDimension

class SystemEvaluator:
    def __init__(self, model: FormulatedModel):
        self.model = model
        self.attack_points = [
            'weight_bias',
            'dimension_independence',
            'context_missing',
            'measurement_validity',
            'cultural_bias'
        ]
    
    def verify_weight_bias(self, sample_size=1000):
        # 验证权重偏差攻击点：测试权重变化对结果的敏感性
        results = []
        for _ in range(sample_size):
            dimensions = self.model.generate_random_dimensions()
            original_distance = self.model.calculate_distance(dimensions)
            
            # 轻微调整相似度权重
            modified_dimensions = dimensions.copy()
            modified_dimensions[DistanceDimension.SIMILARITY] *= 1.1
            modified_distance = self.model.calculate_distance(modified_dimensions)
            
            results.append(abs(modified_distance - original_distance))
        
        return {
            'attack_point': 'weight_bias',
            'sensitivity': np.mean(results),
            'max_sensitivity': np.max(results),
            'min_sensitivity': np.min(results)
        }
    
    def verify_dimension_independence(self, sample_size=1000):
        # 验证维度独立性假设：测试维度之间的相关性
        similarities = []
        familiarities = []
        distances = []
        
        for _ in range(sample_size):
            dimensions = self.model.generate_random_dimensions()
            distance = self.model.calculate_distance(dimensions)
            similarities.append(dimensions[DistanceDimension.SIMILARITY])
            familiarities.append(dimensions[DistanceDimension.FAMILIARITY])
            distances.append(distance)
        
        correlation = np.corrcoef(similarities, familiarities)[0, 1]
        
        return {
            'attack_point': 'dimension_independence',
            'similarity_familiarity_correlation': correlation,
            'sample_size': sample_size
        }
    
    def verify_context_missing(self, sample_size=100):
        # 验证情境因素缺失：比较不同情境模拟
        personal_context_distances = []
        professional_context_distances = []
        
        for _ in range(sample_size):
            # 个人情境：相似度和亲密性较高
            personal_dimensions = {
                DistanceDimension.SIMILARITY: np.random.uniform(0.7, 1.0),
                DistanceDimension.FAMILIARITY: np.random.uniform(0.6, 1.0),
                DistanceDimension.INTIMACY: np.random.uniform(0.6, 1.0),
                DistanceDimension.STATUS_DIFFERENCE: np.random.uniform(0.0, 0.3),
                DistanceDimension.CULTURAL_DIFFERENCE: np.random.uniform(0.0, 0.3)
            }
            
            # 职业情境：地位差异可能较大
            professional_dimensions = {
                DistanceDimension.SIMILARITY: np.random.uniform(0.3, 0.7),
                DistanceDimension.FAMILIARITY: np.random.uniform(0.2, 0.6),
                DistanceDimension.INTIMACY: np.random.uniform(0.1, 0.4),
                DistanceDimension.STATUS_DIFFERENCE: np.random.uniform(0.3, 0.8),
                DistanceDimension.CULTURAL_DIFFERENCE: np.random.uniform(0.2, 0.6)
            }
            
            personal_context_distances.append(self.model.calculate_distance(personal_dimensions))
            professional_context_distances.append(self.model.calculate_distance(professional_dimensions))
        
        return {
            'attack_point': 'context_missing',
            'personal_context_mean': np.mean(personal_context_distances),
            'professional_context_mean': np.mean(professional_context_distances),
            'context_difference': abs(np.mean(personal_context_distances) - np.mean(professional_context_distances))
        }
    
    def verify_all_attack_points(self):
        # 验证所有攻击点
        results = []
        results.append(self.verify_weight_bias())
        results.append(self.verify_dimension_independence())
        results.append(self.verify_context_missing())
        
        # 简化处理其他攻击点
        for attack_point in ['measurement_validity', 'cultural_bias']:
            results.append({
                'attack_point': attack_point,
                'status': 'verification_needed',
                'description': f'需要额外数据或实验来验证{attack_point}攻击点'
            })
        
        return results
    
    def generate_verification_report(self):
        # 生成验证报告
        report = {
            'timestamp': self._get_current_timestamp(),
            'model_config': self.model.config,
            'attack_point_verifications': self.verify_all_attack_points()
        }
        return report
    
    def _get_current_timestamp(self):
        from datetime import datetime
        return datetime.now().isoformat()