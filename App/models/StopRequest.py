from App.database import db

class StopRequest(db.Model):


    request_id = db.Column(db.Integer, primary_key=True)

    residentid = db.Column(db.Integer, db.ForeignKey ('resident.resident_id'), nullable=False)
    scheduleid = db.Column(db.Integer, db.ForeignKey ('driveschedule.schedule_id'), nullable=False)
    request_time = db.Column(db.DateTime, nullable=False)
    request_status = db.Column(db.String(15), nullable = False)
    request_address = db.Column(db.String(100), nullable = False)

    schedule = db.relationship('DriveSchedule', backref = db.backref ('stop_requests',lazy=True))
    resident = db.relationship('Resident', backref = db.backref ('stop_requests',lazy=True))

    def __init__ (self, residentid, scheduleid, request_time, request_status, request_address):
        
        self.residentid = residentid
        self.scheduleid = scheduleid
        self.request_time = request_time
        self.request_status = request_status
        self.request_address = request_address

    def __repr__(self):
        return f"Request ID: {self.request_id}, Resident ID: {self.residentid}, Schedule ID: {self.scheduleid}, Request Time: {self.request_time}, Request Status: {self.request_status}, Request Address: {self.request_address}"
