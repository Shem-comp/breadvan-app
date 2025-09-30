from App.database import db


class DriveSchedule (db.Model):

    __tablename__ = 'driveschedule'

    schedule_id = db.Column(db.Integer, primary_key=True)

    driverid = db.Column(db.Integer, db.ForeignKey('driver.driver_id'), nullable=False)
    date_of_drive = db.Column(db.DateTime, nullable = False)
    start_time = db.Column(db.DateTime, nullable = True)
    end_time = db.Column(db.DateTime, nullable = True)
    driver_status = db.Column(db.String(15), nullable = True, default = "Off Duty")
    route = db.Column(db.String(100), nullable = False)

    def __init__(self, driverid, date_of_drive, start_time, end_time, route):
        
        self.driverid = driverid
        self.date_of_drive = date_of_drive 
        self.start_time =  start_time
        self.end_time = end_time
        self.route = route

    def __repr__(self):
        return f"Schedule ID: {self.schedule_id}, Driver ID: {self.driverid}, Date of Drive: {self.date_of_drive}, Start Time: {self.start_time}, End Time: {self.end_time}, Route: {self.route}, Status: {self.driver_status}"
    
