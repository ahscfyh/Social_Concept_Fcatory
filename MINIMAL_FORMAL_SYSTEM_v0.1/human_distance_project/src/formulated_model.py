import yaml
import os
from social_concept import SocialConcept
from distance_dimension import DistanceDimension
from concept_factory import ConceptFactory

class FormulatedModel:
    def __init__(self, config_path):
        self.config = self._load_config(config_path)
        self.factory = ConceptFactory()
    
    def _load_config(self, config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def create_social_concept(self, dimensions):
        concept_name = self.config.get('concept', 'HumanPsychologicalDistance')
        return SocialConcept(concept_name, dimensions)
    
    def calculate_distance(self, dimensions):
        concept = self.create_social_concept(dimensions)
        return self.factory.process_human_distance(concept)
    
    def evaluate_model(self, dimensions):
        distance = self.calculate_distance(dimensions)
        vulnerability = self.factory.analyze_vulnerability(distance)
        return {
            'distance': distance,
            'vulnerability': vulnerability
        }
    
    def generate_random_dimensions(self):
        import random
        return {
            DistanceDimension.SIMILARITY: random.uniform(0, 1),
            DistanceDimension.FAMILIARITY: random.uniform(0, 1),
            DistanceDimension.INTIMACY: random.uniform(0, 1),
            DistanceDimension.STATUS_DIFFERENCE: random.uniform(0, 1),
            DistanceDimension.CULTURAL_DIFFERENCE: random.uniform(0, 1)
        }