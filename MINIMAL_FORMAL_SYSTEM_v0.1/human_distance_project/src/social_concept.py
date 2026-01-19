from distance_dimension import DistanceDimension

class SocialConcept:
    def __init__(self, name, dimensions):
        self.name = name
        self.dimensions = dimensions  # dict, key: DistanceDimension, value: float
    
    def __str__(self):
        return f"SocialConcept(name={self.name}, dimensions={self.dimensions})"