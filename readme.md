# BrreadVanApp

A flask MVC app for a bread van to notify streets when it will be passing through.


## Features 
**Driver:** Schedule drives to streets
**Resident:** View scheduled drives for their street
**Resident:** Request a stop
**Resident:** View a driver's status and location 

## Setup Instructions

1. **Clone the repository:**

```bash
git clone https://github.com/Shem-comp/breadvan-app.git

install dependencies:
pip install -r requirements.txt

##CLI Commands 

The CLI commands are defined in 'wsgu.py'. You can run them with the 'flask' command.

For example, to create a user:

```bash
flask user create bob bobpass

##Driver Commands

flask set-schedule() - Creates a schedule
flask update-schedule-datetime - Updates the date and time of a drive
flask update-route - Updates the route of a drive
flask update-location - Updates the driver's location
flask list-schedule - lists all the schedules of drivers 
flask view-schedule-as-driver - lets a driver view their schedule
flask cancel-schedule - Cancels a schedule
flask view-driver-history - View driver history
flask start-drive - Starts a drive
flask end-drive - ends a drive

##Resident Commands

flask request-stop - Creates a stop request
flask list-requests - Lists all resident request
Flask view-request - Lets a resident view their request
flask cancel-request - Cancels a request
flask view-schedules-as-resident - lets a resident view driver schedules
flask view-status - lets a resident view driver status
flask view-location - lets a resident view driver location 