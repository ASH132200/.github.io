class Attraction:
    def __init__(self, name, description, longitude, latitude):
        self.name = name
        self.description = description
        self.longitude = longitude
        self.latitude = latitude

    def to_dict(self):
        return {
            'name': self.name,
            'description': self.description,
            'longitude': self.longitude,
            'latitude': self.latitude
        }