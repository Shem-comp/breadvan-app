from App.database import db
from .User import User
from .DriveSchedule import DriveSchedule
from datetime import datetime


class Driver(User):

    driver_id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)

    vehicleid = db.Column(db.Integer, db.ForeignKey('vehicle.vehicle_id'), nullable = False)
    driver_license = db.Column(db.String(20), unique = True)

    drives = db.relationship('DriveSchedule', backref = 'driver', lazy = True)
    vehicle = db.relationship('Vehicle', backref = 'driver', lazy = True)

    
    def __init__(self, username, password, name, contact_num, email, driver_license, vehicleid):

        super().__init__(username, password, name, contact_num, email)
        self.driver_license = driver_license
        self.vehicleid = vehicleid

    def set_schedule(self, date, route):

        existing_schedule = DriveSchedule.query.filter_by(driverid = self.driver_id, date_of_drive = date, route = route).first()

        if existing_schedule:
            print ("Schedule already exists.")
            return

        new_schedule = DriveSchedule(self.driver_id, date, None , None, route)

        new_schedule.driver_status = "Scheduled"
        self.drives.append(new_schedule)
        db.session.add(new_schedule)
        db.session.commit()

        return new_schedule
    
    def update_datetime(self, schedule, new_datetime):

        schedule.date_of_drive = new_datetime
        db.session.commit()

        return schedule
    
    def update_route(self, schedule, route):

        schedule.route = route
        db.session.commit()

        return schedule
    
    def view_schedules(self):
    
        return self.drives
    
    def cancel_schedule(self, drive_schedule):

        drive_schedule.driver_status = "Drive Cancelled."
        db.session.commit()

        
        return "Drive was cancelled."
    
    def view_drive_history (self):

        schedules = DriveSchedule.query.filter(DriveSchedule.driverid == self.driver_id, DriveSchedule.driver_status == "Drive ended."). all()

        if not schedules:
            print("No completed drives found for this driver.")
            return
        
        return schedules

    def start_drive(self, drive_schedule):

        drive_schedule.start_time = datetime.now()
        drive_schedule.driver_status = "Drive in progress."
        db.session.commit()

        return
    
    def end_drive(self, drive_schedule):

        drive_schedule.end_time = datetime.now()
        drive_schedule.driver_status = "Drive ended."
        db.session.commit()

        return
    
    def __repr__(self):
        return f"Driver('{self.name}' - '{self.driver_id}')"
