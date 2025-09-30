from App.database import db

class Vehicle(db.Model):

    vehicle_id = db.Column(db.Integer, primary_key=True)
    
    insurance_num =db.Column(db.String(10), nullable=False, unique=True)
    license_plate = db.Column(db.String(15), nullable=False, unique=True)
    credentials = db.Column(db.String(100), nullable=False)
    current_lat = db.Column(db.Float)
    current_long = db.Column(db.Float)


    def __init__(self,insurance_num, license_plate, credentials):

        self.insurance_num = insurance_num
        self.license_plate = license_plate
        self.credentials = credentials 

    def update_location(self, lat, long):

        self.current_lat = lat
        self.current_long = long
        db.session.commit()

        return
    
    def get_location(self):

        if not self.current_lat and not self.current_long:
            return "No location available"

        location = self.current_lat, self.current_long
        return location
    