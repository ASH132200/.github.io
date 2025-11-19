class Specialty:
    def __init__(self, name, type, description, longitude, latitude):
        self.name = name
        self.type = type
        self.description = description
        self.longitude = longitude
        self.latitude = latitude

    def to_dict(self):
        return {
            'name': self.name,
            'type': self.type,
            'description': self.description,
            'longitude': self.longitude,
            'latitude': self.latitude
        }