from App.database import db
from .User import User 
from .StopRequest import StopRequest
from .DriveSchedule import DriveSchedule
from datetime import datetime

class Resident(User):
    
    resident_id = db.Column(db.Integer, db.ForeignKey ('user.id'), primary_key = True)

    address = db.Column(db.String(50), nullable = False) 

    def __init__(self, username, password, name, contact_num, email, address):
        super().__init__(username, password, name, contact_num, email)
        self.address = address

    def request_stop(self, drive_schedule):
       
       existing_request = StopRequest.query.filter_by(residentid = self.resident_id, scheduleid = drive_schedule.schedule_id).first()

       if existing_request:
           print("This request already exists")
           return 

       new_request = StopRequest(self.resident_id, drive_schedule.schedule_id, datetime.now(), "Request Logged", self.address)
       self.stop_requests.append(new_request)
       db.session.add(new_request)
       db.session.commit()

       return new_request
    
    def view_requests(self):

        if not self.stop_requests:
            print ("No requests found.")
            return

        
        return self.stop_requests
    
    def cancel_request(self,stop_request):
        
        stop_request.request_status = "Request cancelled"
        db.session.commit()
        
        return "Request was cancelled."
    
    def view_schedules(self,route):

        schedules = DriveSchedule.query.filter_by(route=route, driver_status = "Scheduled").all()

        if not schedules:
            print ("No upcoming schedules found for this route.")
            return

        for schedule in schedules:
            print (f"Schedule id: {schedule.schedule_id}\n"
            f"Name of van: {schedule.driver.vehicle.credentials}\n" 
            f"Date of Drive: {schedule.date_of_drive}\n" 
            f"Route: {schedule.route}\n")

        return 
    
    def view_status(self, request):
        
        return {"Driver Status: " : request.schedule.driver_status}

    def view_driver_location(self, schedule):

        lat = schedule.driver.vehicle.current_lat
        long = schedule.driver.vehicle.current_long

        if not lat and long:
            return "No location available"

        #location = schedule.driver.vehicle.get_location()
        return {"Driver Location: " : schedule.driver.vehicle.get_location()}

    def __repr__(self):
        return f"Resident ID: {self.resident_id}, Name: {self.name}"
    

