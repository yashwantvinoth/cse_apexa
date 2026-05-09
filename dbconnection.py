
from pymongo.mongo_client import MongoClient
from urllib.parse import quote_plus
from pymongo.server_api import ServerApi
import crypter



epassword = b'gAAAAABmOw_8mje7w_4KH7We3YK6PUPaOf6EPEBVLy-hlX9fMttnLE30fciBpHG3uruJin98VbfzhAgsgPfEk2ddxXLOZ-qIyA=='
Key = b'O0SB4pZ9RP0ufw0-bE0Gk_LSwWA1t_TQaWJiQQpM-fk='

username = quote_plus("dbuser")
password = quote_plus(crypter.decrypt_config(epassword, Key))
from pymongo import MongoClient


uri = f"mongodb+srv://{username}:{password}@cluster0.icqglyf.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
uri = f"mongodb://4.172.248.47:27017"
# Create a new client and connect to the server
#client = MongoClient(uri, server_api=ServerApi('1'))
client = MongoClient(uri)

def createUser(username, password):
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"user_name": username}
    mydoc = mycol.find(myquery)
    userExists = False
    for info in mydoc:
        return "User Already Exists"
    row1 = { "username": username, "password": password}
    mycol.insert_one(row1)
    return "Successfully Created User"

def login(username, password):
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"username": username}
    mydoc = mycol.find(myquery)
    for info in mydoc:
        if crypter.decrypt_config(info['password'], Key) == password:
            return "Login Successful"
        else:
            return "Login Failed"
    return "User does not exist"
    
def recoverUser(username, securityQuestion1, securityQuestion2, securityQuestion3):
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"username": username}
    mydoc = mycol.find(myquery)
    for info in mydoc:
        if crypter.decrypt_config(info['securityQuestion1'], Key) == securityQuestion1 and crypter.decrypt_config(info['securityQuestion2'], Key) == securityQuestion2 and crypter.decrypt_config(info['securityQuestion3'], Key) == securityQuestion3:
            return "Password is: " + info['password']
        else:
            return "Incorrect Security Questions"
    return "User does not exist"



print(login('yasdfhwant', 'yashwansdft@22'))