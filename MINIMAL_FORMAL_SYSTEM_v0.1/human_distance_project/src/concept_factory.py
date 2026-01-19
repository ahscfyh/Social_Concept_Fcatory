from social_concept import SocialConcept
from distance_dimension import DistanceDimension

class ConceptFactory:
    def process_human_distance(self, concept: SocialConcept):
        d = concept.dimensions
        H = (1 - d[DistanceDimension.SIMILARITY]) * 0.3 + \
            (1 - d[DistanceDimension.FAMILIARITY]) * 0.25 + \
            (1 - d[DistanceDimension.INTIMACY]) * 0.2 + \
            d[DistanceDimension.STATUS_DIFFERENCE] * 0.15 + \
            d[DistanceDimension.CULTURAL_DIFFERENCE] * 0.1
        return H

    def analyze_vulnerability(self, H):
        # 输出针对攻击点的简单分析模板
        return {
            "weight_bias": H * 0.1,
            "dimension_interaction": H * 0.05,
            "context_missing": H * 0.05
        }