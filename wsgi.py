import click, pytest, sys
from flask.cli import with_appcontext, AppGroup
from datetime import datetime

from App.database import db, get_migrate
from App.models import (User, Driver, Resident, DriveSchedule, StopRequest, Vehicle)
from App.main import create_app
from App.controllers import ( create_user, get_all_users_json, get_all_users, initialize )


# This commands file allow you to create convenient CLI commands for testing controllers

app = create_app()
migrate = get_migrate(app)

# This command creates and initializes the database
@app.cli.command("init", help="Creates and initializes the database")
def init():

    initialize()

    FrankVan = Vehicle(insurance_num= '452165', license_plate='DEF475', credentials='Frankies')
    JoeVan = Vehicle(insurance_num= '234784', license_plate='LMN789', credentials='Joes')
    CandiceVan = Vehicle(insurance_num= '124780', license_plate='HTZ544', credentials='Candic Bakery')
    db.session.add_all([FrankVan, JoeVan, CandiceVan])
    db.session.commit()

    John = Resident(username='john', password='johnpass', name = 'John Smith', contact_num='868-698-7895', email='john@gmail.com', address='#4 tennis drive')
    Sally = Resident(username='sally', password='sallypass', name = 'Sally Rogers', contact_num='868-698-7455', email='sally@gmail.com', address='#7 tennis drive')
    Chris = Resident(username='chris', password='chrispass', name = 'Chris Hemsworth', contact_num='868-712-8326', email='chris@gmail.com', address='#46 almond avenue')
    Aisha = Resident(username='aisha', password='aishapass', name = 'Aisha Wills', contact_num='868-245-6102', email='aisha@gmail.com', address='#9 palm drive')
    Frank = Driver(username='frank', password='frankpass', name = 'Frank Peters', contact_num='868-912-3587', email='frank@gmail.com', driver_license=785451, vehicleid=FrankVan.vehicle_id)
    Joe = Driver(username='joe', password='joepass', name = 'Joe Taylor', contact_num='868-268-3587', email='joe@gmail.com', driver_license=496781, vehicleid=JoeVan.vehicle_id)
    Candice = Driver(username='candice', password='candicepass', name = 'Candice Seepersad', contact_num='868-834-5102', email='candice@gmail.com', driver_license=641306, vehicleid=CandiceVan.vehicle_id)

    db.session.add_all([John, Sally, Chris, Aisha, Frank, Joe, Candice])
    db.session.commit()
    
    print('database intialized')

@app.cli.command("set-schedule", help="Lets a driver set a drive schedule")
def set_schedule():
    drivers = Driver.query.all()
    print (drivers)
    driver_id = input("Enter the id of the driver setting the schedule: ")
    
    driver = Driver.query.get(driver_id)

    date = input("Enter the date and time of the drive (YYYY-MM-DD HH:MM): ")

    store_date = datetime.strptime(date, "%Y-%m-%d %H:%M")
    route = input("Enter the route of the drive: ")

    if driver:
        new_schedule = driver.set_schedule(store_date, route)
        print("Schedule set successfully as follows: ", new_schedule)
    else:
        print("Invalid driver ID.")

@app.cli.command("update-schedule-datetime", help = "Lets a driver update the date or time of a drive")
def update_datetime():

    drivers = Driver.query.all()
    print(drivers)

    driver_id = input("Enter the id of the driver updating a schedule")
    driver = Driver.query.get(driver_id)

    if driver:

        schedules = driver.view_schedules()

        if schedules:
            for schedule in schedules:
                print(schedule)

            schedule_id = input("Enter the id of the schedule to update: ")
            update_schedule = DriveSchedule.query.get(schedule_id)

            if update_schedule:

                date = input("Enter the new date and time of the drive (YYYY-MM-DD HH:MM): ")

                store_date = datetime.strptime(date, "%Y-%m-%d %H:%M")
                
                new_schedule = driver.update_datetime(update_schedule, store_date)
                print("The schedule was updated successfully as follows:" , new_schedule)
            else:
                print("Invalid schedule ID.")
        else:
            print("No schedules found for this driver.")
    else: 
        print("Invalid driver id")

@app.cli.command("update-route", help = "Lets a driver update the route of a drive")
def update_route():

    drivers = Driver.query.all()
    print(drivers)

    driver_id = input("Enter the id of the driver updating a schedule")
    driver = Driver.query.get(driver_id)

    if driver:

        schedules = driver.view_schedules()

        if schedules:
            for schedule in schedules:
                print(schedule)

            schedule_id = input("Enter the id of the schedule to update: ")
            update_schedule = DriveSchedule.query.get(schedule_id)

            if update_schedule:

                route = input("Enter the new route of the drive: ")
                
                new_schedule = driver.update_route(update_schedule, route)
                print("The schedule was updated successfully as follows:" , new_schedule)
            else:
                print("Invalid schedule ID.")
        else:
            print("No schedules found for this driver.")
    else: 
        print("Invalid driver id")

@app.cli.command("update-location", help = "Lets a driver updates van location")
def update_location():

    drivers = Driver.query.all()
    print(drivers)

    driver_id = input("Enter the id of the driver updating a schedule")
    driver = Driver.query.get(driver_id)

    if driver:

        schedules = driver.view_schedules()

        if schedules:
            for schedule in schedules:
                print(schedule)

            schedule_id = input("Enter the id of the schedule to update: ")
            schedule = DriveSchedule.query.get(schedule_id)

            if schedule:

                lat = input("Enter the latitude of the drive: ")
                long = input("Enter the longitude of the driver: ")
                
                driver.vehicle.update_location(lat, long)
                print("The location was updated successfully as follows:" , driver.vehicle.get_location())
            else:
                print("Invalid schedule ID.")
        else:
            print("No schedules found for this driver.")
    else: 
        print("Invalid driver id")

@app.cli.command("list-schedules", help="Lists all drive schedules")
def list_schedules():
    list_schedules = DriveSchedule.query.all()

    if not list_schedules:
        print("No schedules found.")
        return

    for schedule in list_schedules:
        print(schedule)

@app.cli.command("view-schedule-as-driver", help="Lets a driver view a schedule")
def view_schedule_as_driver():

    drivers = Driver.query.all()
    print (drivers)
    driver_id = input("Enter the id of the driver viewing their schedules: ")

    driver = Driver.query.get(driver_id) 
    if driver:
        schedules = driver.view_schedules()
        if schedules:

            for schedule in schedules:
                print(schedule)
        else:
            print("No schedules found for this driver.")
    else:
        print("Invalid driver ID.")

@app.cli.command("cancel-schedule", help="Lets a driver cancel a drive schedule")
def cancel_schedule():

    drivers = Driver.query.all()
    print (drivers)
    driver_id = input("Enter the id of the driver cancelling a schedule: ")
    
    driver = Driver.query.get(driver_id)

    if driver:
        schedules = driver.view_schedules()
        if schedules:

            for schedule in schedules:
                print(schedule)

            schedule_id = input("Enter the id of the schedule to cancel: ")
            schedule_to_cancel = DriveSchedule.query.get(schedule_id)

            if schedule_to_cancel:
                message = driver.cancel_schedule(schedule_to_cancel)
                print(message)

            else:
                print("Invalid Schedule ID.")

        else:
            print("No schedules found for this driver.")         
    else:
        print("Invalid driver ID.")

@app.cli.command("view-drive-history", help = "Lets a driver view drive history")
def view_history():

    drivers = Driver.query.all()
    print (drivers)
    driver_id = input("Enter the id of the driver viewing their schedules: ")

    driver = Driver.query.get(driver_id) 
    if driver:
        schedules = driver.view_drive_history()
        if schedules:
            for schedule in schedules:
                print(schedule)
        
    else:
        print("Invalid driver ID.")

@app.cli.command("start-drive", help="Lets a driver start a drive")
def start_drive():

    drivers = Driver.query.all()
    print(drivers)
    driver_id = input("Enter the id of the driver starting the drive: ")

    driver = Driver.query.get(driver_id)
    
    if driver:
        schedules = driver.view_schedules()
        if schedules:
            for schedule in schedules:
                print(schedule)
            
        schedule_id = input("Enter the id of the schedule for the drive that has to start: ")
        schedule_to_start = DriveSchedule.query.get(schedule_id)

        if schedule_to_start:
            driver.start_drive(schedule_to_start)
            print("Drive has started.")
        else:
            print("Invalid schedule id.")
    else:
        print("Invalid driver id.")

@app.cli.command("end-drive", help="Lets a driver end a drive")
def end_drive():

    drivers = Driver.query.all()
    print(drivers)
    driver_id = input("Enter the id of the driver ending the drive: ")

    driver = Driver.query.get(driver_id)
    
    if driver:
        schedules = driver.view_schedules()
        if schedules:
           for schedule in schedules:
            print(schedule)
            
        schedule_id = input("Enter the id of the schedule for the drive that has to end: ")
        schedule_to_end = DriveSchedule.query.get(schedule_id)

        if schedule_to_end:
            driver.end_drive(schedule_to_end)
            print("Drive has ended.")

        else:
            print("Invalid schedule id.")
    else:
        print("Invalid driver id.")

@app.cli.command("request-stop", help = "Lets a resident requests a stop")
def request_stop():

    residents = Resident.query.all()
    print(residents)
    
    resident_id = input("Enter the id of the resident requesting a stop: ")
    resident = Resident.query.get(resident_id)

    if resident:

        schedules = DriveSchedule.query.filter_by(driver_status = "Scheduled").all()

        if schedules:
            for schedule in schedules:
                print(schedule)

            schedule_id = input("Enter the id of the schedule the resident is requesting: ")
            schedule_to_stop = DriveSchedule.query.get(schedule_id)

            if schedule_to_stop:

                request = resident.request_stop(schedule_to_stop)
                print ("Request: ", request, "set successfully")

            else:
                print("Invalid schedule id.")
        else:
            print("No upcoming schedules found.")

    else:
        print("Invalid resident id.")

@app.cli.command("list-requests", help = "Lists all the stop requests")
def list_requests():
    requests = StopRequest.query.all()

    if not requests:
        print ("No requests found.")
    
    for request in requests:
        print(request)

@app.cli.command("view-requests", help = "Lets a resident view their stop requests")
def view_request():

    residents = Resident.query.all()
    print (residents)

    resident_id = input("Enter the id of the resident who would like to view their requests: ")
    resident = Resident.query.get(resident_id)

    if resident:

       requests = resident.view_requests()
       for request in requests:
           print(request)

    else:
        print("Invalid resident id.")

@app.cli.command("cancel-request", help = "Lets a resident cancel a stop request")
def cancel_request():

    residents = Resident.query.all()
    print(residents)

    resident_id = input("Enter the id of the resident making the cancellation: ")
    resident = Resident.query.get(resident_id)

    if resident:
        requests = resident.view_requests() 

        if requests:

            for request in requests:
                print(request)
            
            request_id = input("Enter the id of the request to cancel: ")
            request_to_cancel = StopRequest.query.get(request_id)

            if request_to_cancel:
                message = resident.cancel_request(request_to_cancel)
                print (message)
            else:
                print ("Invalid request id")
        else:
            print("No request found for this resident")

    else: 
        print("Invalid resident id")

@app.cli.command("view-schedules-as-resident", help = "Lets a resident view upcoming schedules for a route")
def view_schedules_as_resident(): 

    residents = Resident.query.all()
    print(residents)

    resident_id = input("Enter the id of the resident viewing the schedule: ")
    route = input ("Enter the route of the schedules: ")

    resident = Resident.query.get(resident_id)

    if resident: 
        
        resident.view_schedules(route)

    else:

        print("Invalid resident id")

@app.cli.command("view-status", help = "Lets a view view the status of a driver")
def view_status():

    residents = Resident.query.all()
    print(residents)

    resident_id = input("Enter the id of the resident viewing the status: ")
    resident = Resident.query.get(resident_id)

    if resident:

        requests = StopRequest.query.all()

        if requests:
            for request in requests:
                print(request)

            request_id = input("Enter the id of the request for the status: ")
            request = StopRequest.query.get(request_id)

            if request:
                message = resident.view_status(request)
                print(message)
            else:
                print("Invalid request id.")
        else: 
            print("No requests found")
    else:
        print("Invalid resident id.")

@app.cli.command("view-location", help = "Lets a resident view a driver's location")
def view_location():

    residents = Resident.query.all()
    print(residents)

    resident_id = input("Enter the id of the resident viewing the location: ")
    resident = Resident.query.get(resident_id)

    if resident:

        schedules = DriveSchedule.query.all()

        if schedules:
            for schedule in schedules:
                print(schedule)

            schedule_id = input("Enter the id of the schedule to view location: ")
            schedule = DriveSchedule.query.get(schedule_id)

            if schedule:
                message = resident.view_driver_location(schedule)
                print(message)
            else:
                print("Invalid schedule id.")
        else: 
            print("No schedules found")
    else:
        print("Invalid resident id.")


    
'''
User Commands
'''

# Commands can be organized using groups

# create a group, it would be the first argument of the comand
# eg : flask user <command>
user_cli = AppGroup('user', help='User object commands') 

# Then define the command and any parameters and annotate it with the group (@)
@user_cli.command("create", help="Creates a user")
@click.argument("username", default="rob")
@click.argument("password", default="robpass")
@click.argument( "name", default= "John Smith")
@click.argument("contact_num", default = "868-3569874")
@click.argument("email", default="BobSmith@gmail.com")

def create_user_command(username, password, name, contact_num, email):
    create_user(username, password, name, contact_num, email)
    print(f'{username} created!')

# this command will be : flask user create bob bobpass

@user_cli.command("list", help="Lists users in the database")
@click.argument("format", default="string")
def list_user_command(format):
    if format == 'string':
        print(get_all_users())
    else:
        print(get_all_users_json())

app.cli.add_command(user_cli) # add the group to the cli

'''
Test Commands
'''

test = AppGroup('test', help='Testing commands') 

@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))
    

app.cli.add_command(test)