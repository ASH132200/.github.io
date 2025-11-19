class GDP:
    def __init__(self, region, population, gdp, growth_rate):
        self.region = region
        self.population = population
        self.gdp = gdp
        self.growth_rate = growth_rate

    def to_dict(self):
        return {
            'region': self.region,
            'population': self.population,
            'gdp': self.gdp,
            'growth_rate': self.growth_rate
        }