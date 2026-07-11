import datetime

class User:
    def __init__(self, user_id, username, role, email):
        self.user_id = user_id
        self.username = username
        self.role = role
        self.email = email

class Incident:
    def __init__(self, incident_id, crime_type, location, description, reported_by):
        self.incident_id = incident_id
        self.crime_type = crime_type
        self.location = location
        self.description = description
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.reported_by = reported_by
