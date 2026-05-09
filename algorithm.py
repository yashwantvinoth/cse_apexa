
from pymongo.mongo_client import MongoClient
from urllib.parse import quote_plus
from pymongo.server_api import ServerApi
import crypter
import datetime
from datetime import timedelta
import json
from pymongo import MongoClient
import copy


epassword = b'gAAAAABmOw_8mje7w_4KH7We3YK6PUPaOf6EPEBVLy-hlX9fMttnLE30fciBpHG3uruJin98VbfzhAgsgPfEk2ddxXLOZ-qIyA=='
Key = b'O0SB4pZ9RP0ufw0-bE0Gk_LSwWA1t_TQaWJiQQpM-fk='

username = quote_plus("dbuser")
password = quote_plus(crypter.decrypt_config(epassword, Key))


uri = f"mongodb+srv://{username}:{password}@cluster0.icqglyf.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
uri = f"mongodb://4.172.248.47:27017"
# Create a new client and connect to the server
#client = MongoClient(uri, server_api=ServerApi('1'))
client = MongoClient(uri)



def date_converter(part, value):
    if part == 'year':
        return int(value)
    elif part == 'month' or part == 'day':
        return int(value)

def calculate_total_days(date1, date2):
    if date1 < date2:
        return None
    return (date1 - date2).days

def fetch_course_data(course):
    mydb = client['ap_exam_repo']
    mycol = mydb['courses']
    myquery = {"course": course}
    mydoc = mycol.find(myquery)
    for doc in mydoc:
        return doc  # Assuming each course has exactly one document

def prepare_schedule(courses_and_dates):
    study_schedule = {}
    for course, dates in courses_and_dates.items():
        date1 = datetime.datetime(date_converter('year', dates[2]), date_converter('month', dates[0]), date_converter('day', dates[1]))
        date2 = datetime.datetime.now()
        total_days = calculate_total_days(date1, date2) + 2
        print ("total_days",total_days)
        if total_days is None:
            return None, "Invalid Input Date"

        if total_days >= 56:
            return None, "Too much time, unnecessary for review"
        
        course_data = fetch_course_data(course)
        if not course_data:
            continue

        sorted_units = dict(sorted(course_data['unitsAndWeightings'].items(), key=lambda item: item[1], reverse=True))
        units = list(sorted_units.keys())

        weights = [int(weight) for weight in sorted_units.values()]
        total_weight = sum(weights)
        new_weights = [weight / total_weight * total_days for weight in weights]
        
        print (weights, total_weight, new_weights)
        for i in range(1, total_days + 2):
            cdate = (date2 + timedelta(days=i-1)).strftime('%m/%d/%Y')
            day = (date2 + timedelta(days=i-1)).strftime('%A')
            study_schedule.setdefault(i, {'date': cdate, 'day': day, 'courses': {}})
            study_schedule[i]['courses'][course] = {}
            
            used_time = 0
            updated_weights = []

            for j, weight in enumerate(new_weights):
                if weight >= 0:
                    time_to_assign = min(weight, 1.0 - used_time)  # Limit assignment to 1.0
                    updated_weights.append(weight - time_to_assign)
                    if time_to_assign != 0:
                        study_schedule[i]['courses'][course].update({units[j]: str(round(time_to_assign / weights[j]*100, 2)) + '%'})
                    used_time += time_to_assign
                else:
                    updated_weights.append(weight)
            new_weights = updated_weights

        study_schedule[total_days + 1]['courses'][course] = {'AP Exam': '100%'}
    return study_schedule, None

def dateConverter(typeOfTime, value):
    if typeOfTime == 'month':
        if value == 'January':
            return 1
        elif value == 'February':
            return 2
        elif value == 'March':
            return 3
        elif value == 'April':
            return 4
        elif value == 'May':
            return 5
        elif value == 'June':
            return 6
        elif value == 'July':
            return 7
        elif value == 'August':
            return 8
        elif value == 'September':
            return 9
        elif value == 'October':
            return 10
        elif value == 'November':
            return 11
        elif value == 'December':
            return 12
    elif typeOfTime == 'day' or typeOfTime == 'year':
        return int(value)
    

def createSchedule(coursesAndDates, preference):
    mydb = client['ap_exam_repo']
    mycol = mydb['courses']
    study_schedule = {}

    for course in coursesAndDates.keys():
        print("==>Course:", course)

        #Finding how many days the user has until the test for each AP course
        date1 = datetime.date(dateConverter('year', coursesAndDates[course][2]), dateConverter('month', coursesAndDates[course][0]), dateConverter('day', coursesAndDates[course][1]))
        date2 = datetime.date(int(datetime.datetime.now().strftime("%Y")), int(datetime.datetime.now().strftime("%m")), int(datetime.datetime.now().strftime("%d")))
        totalDays = 0

        if date1 < date2:
            return "Invalid Input Date"
        else:
            print (date1, "  -  ", date2)
            totalDays = (date1 - date2).days
        print("totalDays", totalDays)
    #print (totalDays)daysList = []
        daysList = []
        for i in range(0, int(str(totalDays)[0])+1):
            daysList.append((date2 + timedelta(days=i)).strftime("%A"))

        if daysList[0] == 'Sunday':
            totalStrictWeeks = 0
        else:
            totalStrictWeeks = 1


        for item in daysList:
            if item == 'Sunday':
                totalStrictWeeks += 1

        for i in range(0, totalDays+1):
            daysList.append

        if totalDays < 56:
            myquery = {"course": course}
            mydoc = mycol.find(myquery)
            info = ''
            for i in mydoc:
                info = i
            
            osorted_units = dict(sorted(info['unitsAndWeightings'].items(), key=lambda item: item[1]))
            if (preference == 'yes'):
                sorted_units = {}
                for key, value in reversed(osorted_units.items()):
                    sorted_units[key] = value
                print(sorted_units)
            else:
                sorted_units = {}
                for key, value in (osorted_units.items()):
                    sorted_units[key] = value
                print(sorted_units)


            units = list(sorted_units.keys())
            totalunits = int(len(units))
            weights = list(sorted_units.values())
            new_weights = []
            totalWeight = 0
            for i in range(0, totalunits):
                totalWeight = totalWeight + int(weights[i])
            #print(totalWeight)
            for i in range(0, totalunits):
                weights[i] = int(weights[i])/totalWeight
                weights[i] = ((weights[i])) * totalDays
                new_weights.append(weights[i])

            # Create a schedule for the current course within the loop
            for i in range(1, totalDays+2):
                cdate = str((date2 + timedelta(days=i-1)).strftime('%m/%d/%Y'))
                day = (datetime.datetime.now()+timedelta(days=i-1)).strftime('%A')
                print ("course", course)

                
                study_schedule.setdefault(i, {'date': cdate, 'day': day, 'courses': {}})
                study_schedule[i]['courses'][course] = {}
                print(study_schedule)

                used_time = 0
                updated_weights = []
                
                #print (new_weights)
                #print(new_weights) 

                for j, weight in enumerate(new_weights):
                    if weight >= 0:
                        time_to_assign = min(weight, 1.0 - used_time)  # Limit assignment to 1.0
                        updated_weights.append(weight - time_to_assign)
                        if time_to_assign != 0:
                            study_schedule[i]['courses'][course].update({units[j]: str(round(time_to_assign / weights[j]*100, 2)) + '%'})
                        used_time += time_to_assign
                    else:
                        updated_weights.append(weight)
                new_weights = updated_weights
                # ... rest of the weight calculation and schedule building logic for the course ...
            study_schedule[totalDays+1]['courses'][course].update({'AP Exam': '100%'})
        else:
            return "Too much time, unnecessary for review"
        
    for i in range(1, len(study_schedule)+1):
        courseCounter = 0
        unitCounter = 0
        for course in study_schedule[i]['courses']:
            courseCounter += 1
            for unit in study_schedule[i]['courses'][course]:
                unitCounter += 1
        study_schedule[i].update({'numberOfCourses': courseCounter})
        study_schedule[i].update({'numberOfUnits': unitCounter})

    print('counter', courseCounter)
    

    return {'totalStrictWeeks': totalStrictWeeks, 'firstDay': daysList[0], 'study_schedule': study_schedule}

# Example usage
#study_schedule = createSchedule({'AP Calculus AB': ['May', '19', '2024'], 'AP Calculus BC': ['May', '19', '2024']}, 'no')
#study_schedule = prepare_schedule({'Course1': ['05', '20', '2024'], 'Course2': ['05', '18', '2024']})
#print(json.dumps(study_schedule, indent=4))
