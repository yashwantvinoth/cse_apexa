import pymongo
from pymongo.mongo_client import MongoClient
from urllib.parse import quote_plus
from pymongo.server_api import ServerApi
import json

username = quote_plus("dbuser")
password = quote_plus("DublinDublin@01")
uri = f"mongodb+srv://{username}:{password}@cluster0.icqglyf.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
uri = f"mongodb://4.172.248.47:27017"
# Create a new client and connect to the server
#client = MongoClient(uri, server_api=ServerApi('1'))



def create_user(username, password):
    try:
        # Create a new client and connect to the server
        
        client = MongoClient(uri)  # Specify server API version

        # Establish connection to the MongoDB database
        mydb = client["ap_exam_repo"]

        mycol = mydb["users"]

        # Check for existing user with the same username
        existing_user = mycol.find_one({"username": username})

        if existing_user:
            return "User Already Exists"

        # Securely hash the password before storing it (replace with a strong hashing algorithm)

        # Create the new user document with the hashed password
        new_user = {"username": username, "password": password, 'study_schedule': 'None'}

        # Insert the new user document into the collection
        mycol.insert_one(new_user)

        return "Successfully created user."

    except pymongo.errors.ConnectionError:
        print("Error: Could not connect to MongoDB database. Check your connection details.")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")

    finally:
        # Close the connection to the database (optional, as pymongo may handle this automatically)
        client.close()


def login(username, password):
    client = MongoClient(uri)
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"username": username}
    mydoc = mycol.find(myquery)
    for info in mydoc:
        if info['password'] == password:
            return "Login Successful"
        else:
            return "Login Failed"
    return "User does not exist"

def changePassword(username, currentPassword, newPassword):
    client = MongoClient(uri)
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"username": username}
    mydoc = mycol.find(myquery)
    for info in mydoc:
        if info['password'] == currentPassword:
            # Define the new values for the document
            new_values = {"$set": {"password": newPassword}}  # Replace with your update
            # Perform the update
            result = mycol.update_one(myquery, new_values)
            # Print the result of the update
            if result.matched_count > 0:
                return "User password updated successfully"
        else:
            return "Update Failed -> Incorrect current password given"
        

def addStudySchedule(username, studySchedule):

    client = MongoClient(uri)
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"username": username}
    mydoc = mycol.find(myquery)
    for info in mydoc:
        print("info>>study_schedule", info.get('study_schedule', 'No study schedule found'))
        print(username, "converted_schedule===========>", studySchedule)  # Print converted schedule for verification
        
        if (studySchedule != 'None'):
             # Validate and convert `studySchedule` keys to strings
            converted_dict = {}
            for key, value in studySchedule.items():
                if not isinstance(key, str):
                    print(f"Converting key {key} of type {type(key)} to string.")
                    converted_dict[str(key)] = value
                else:
                    converted_dict[key] = value

            print("Update Dictionary (converted):", converted_dict)  # Print converted dict for verification


            result = mycol.update_one(myquery, {"$set": {"study_schedule": str(converted_dict)}})
        else:
            result = mycol.update_one(myquery, {"$set": {"study_schedule": 'None'}})
                                      
    print("Document updated successfully!")
    return "Document updated successfully!"


     
# Example usage
#username = "yashwant"
#studySchedule = {'totalStrictWeeks': 1, 'firstDay': 'Friday', 'study_schedule': {1: {'date': '05/17/2024', 'day': 'Friday', 'courses': {'AP Calculus AB': {'Unit 6: Integration and Accumulation of Change': '100.0%', 'Unit 2: Differentiation: Definition and Fundamental Properties': '100.0%', 'Unit 8: Applications of Integration': '19.44%'}, 'AP Calculus BC': {'Unit 6: Integration and Accumulation of Change': '57.39%'}}, 'numberOfCourses': 2, 'numberOfUnits': 4}, 2: {'date': '05/18/2024', 'day': 'Saturday', 'courses': {'AP Calculus AB': {'Unit 8: Applications of Integration': '80.56%', 'Unit 5: Analytical Applications of Differentiation': '100.0%', 'Unit 4: Contextual Applications of Differentiation': '80.56%'}, 'AP Calculus BC': {'Unit 6: Integration and Accumulation of Change': '42.61%', 'Unit 2: Differentiation: Definition and Fundamental Properties': '18.18%'}}, 'numberOfCourses': 2, 'numberOfUnits': 5}, 3: {'date': '05/19/2024', 'day': 'Sunday', 'courses': {'AP Calculus AB': {'Unit 4: Contextual Applications of Differentiation': '19.44%', 'Unit 3: Differentiation: Composite, Implicit, and Inverse Functions': '100.0%', 'Unit 1: Limits and Continuity': '100.0%', 'Unit 7: Differential Equations': '100.0%'}, 'AP Calculus BC': {'Unit 2: Differentiation: Definition and Fundamental Properties': '70.63%'}}, 'numberOfCourses': 2, 'numberOfUnits': 5}, 4: {'date': '05/20/2024', 'day': 'Monday', 'courses': {'AP Calculus AB': {'AP Exam': '100%'}, 'AP Calculus BC': {'Unit 2: Differentiation: Definition and Fundamental Properties': '11.19%', 'Unit 8: Applications of Integration': '64.39%'}}, 'numberOfCourses': 2, 'numberOfUnits': 3}, 5: {'date': '05/21/2024', 'day': 'Tuesday', 'courses': {'AP Calculus BC': {'Unit 8: Applications of Integration': '35.61%', 'Unit 5: Analytical Applications of Differentiation': '40.91%'}}, 'numberOfCourses': 1, 'numberOfUnits': 2}, 6: {'date': '05/22/2024', 'day': 'Wednesday', 'courses': {'AP Calculus BC': {'Unit 5: Analytical Applications of Differentiation': '59.09%', 'Unit 4: Contextual Applications of Differentiation': '17.42%'}}, 'numberOfCourses': 1, 'numberOfUnits': 2}, 7: {'date': '05/23/2024', 'day': 'Thursday', 'courses': {'AP Calculus BC': {'Unit 4: Contextual Applications of Differentiation': '76.52%'}}, 'numberOfCourses': 1, 'numberOfUnits': 1}, 8: {'date': '05/24/2024', 'day': 'Friday', 'courses': {'AP Calculus BC': {'Unit 4: Contextual Applications of Differentiation': '6.06%', 'Unit 3: Differentiation: Composite, Implicit, and Inverse Functions': '76.86%'}}, 'numberOfCourses': 1, 'numberOfUnits': 2}, 9: {'date': '05/25/2024', 'day': 'Saturday', 'courses': {'AP Calculus BC': {'Unit 3: Differentiation: Composite, Implicit, and Inverse Functions': '23.14%', 'Unit 1: Limits and Continuity': '60.33%'}}, 'numberOfCourses': 1, 'numberOfUnits': 2}, 10: {'date': '05/26/2024', 'day': 'Sunday', 'courses': {'AP Calculus BC': {'Unit 1: Limits and Continuity': '39.67%', 'Unit 9: Parametric Equations, Polar Coordinates, and Vector-Valued Functions': '68.83%'}}, 'numberOfCourses': 1, 'numberOfUnits': 2}, 11: {'date': '05/27/2024', 'day': 'Monday', 'courses': {'AP Calculus BC': {'Unit 9: Parametric Equations, Polar Coordinates, and Vector-Valued Functions': '31.17%', 'Unit 7: Differential Equations': '100.0%'}}, 'numberOfCourses': 1, 'numberOfUnits': 2}, 12: {'date': '05/28/2024', 'day': 'Tuesday', 'courses': {'AP Calculus BC': {'AP Exam': '100%'}}, 'numberOfCourses': 1, 'numberOfUnits': 1}}} 
# This will be converted to {"1": "Math", "2": "Science"}
#addStudySchedule(username, studySchedule)



def getStudySchedule(username):
    client = MongoClient(uri)
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"username": username}
    mydoc = mycol.find(myquery)
    for info in mydoc:
        return info['study_schedule']