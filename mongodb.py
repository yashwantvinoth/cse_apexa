
from pymongo.mongo_client import MongoClient
from urllib.parse import quote_plus
from pymongo.server_api import ServerApi

username = quote_plus("dbuser")
password = quote_plus("DublinDublin@01")


uri = f"mongodb+srv://{username}:{password}@cluster0.icqglyf.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
uri = f"mongodb://4.172.248.47:27017"
# Create a new client and connect to the server
#client = MongoClient(uri, server_api=ServerApi('1'))
client = MongoClient(uri)

# Send a ping to confirm a successful connection
def ping():
    try:
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")

        mydb = client['ap_exam_repo']
        print(mydb.list_collection_names())


    except Exception as e:
        print(e)
    return

# list collection values
def list():
    mydb = client['ap_exam_repo']
    mycol = mydb['courses'] 
    print(mycol.find())

    for x in mycol.find():
      print(x)

    return


# insert user collection
def insert_user():
    client = MongoClient(uri)
    mydb = client['ap_exam_repo']
    mycol = mydb['courses'] 

    row1 = {
        'course': 'AP Calculus AB', 
        'unitsAndWeightings': {
            'Unit 1: Limits and Continuity': 11, 
            'Unit 2: Differentiation: Definition and Fundamental Properties': 11, 
            'Unit 3: Differentiation: Composite, Implicit, and Inverse Functions': 11,
            'Unit 4: Contextual Applications of Differentiation': 12.5,
            'Unit 5: Analytical Applications of Differentiation': 16.5,
            'Unit 6: Integration and Accumulation of Change': 18.5,
            'Unit 7: Differential Equations': 9,
            'Unit 8: Applications of Integration': 12.5
        }
    }
    mycol.insert_one(row1) 
    print ("Inserted successfully")
    return

def query():
    mydb = client['ap_exam_repo']
    mycol = mydb['users']

    myquery = {"user_name": "kumar"}
    mydoc = mycol.find(myquery)

    for x in mydoc:
      print(x)


def update():
    mydb = client['ap_exam_repo']
    mycol = mydb['users']

    myquery = {"user_name": "kumar"}
    newvalue = { "$set" : { "passwd":"newpassword" }}

    mycol.update_one(myquery, newvalue)

    for x in mycol.find():
      print(x)



#insert_user();
#list()
#query()
#update()

def createUser(username, password, securityQuestion1, securityQuestion2, securityQuestion3):
    mydb = client['ap_exam_repo']
    mycol = mydb['users']
    myquery = {"user_name": username}
    mydoc = mycol.find(myquery)
    if len(mydoc) != 0:
       return "User Already Exists"
    else:
        row1 = { "username": username, "password": password, "securityQuestion1": securityQuestion1, "securityQuestion2": securityQuestion2, "securityQuestion3": securityQuestion3}
        mycol.insert_one(row1)
        return "Successfully Created User"

mydb = client['ap_exam_repo']
mycol = mydb['courses'] 



AP_Research = {
    'course': 'AP Research',
    'unitsAndWeightings': {
        'Understanding Research': 10,
        'Planning and Conducting Research': 20,
        'Academic Paper': 40,
        'Presentation and Oral Defense': 30,
    }
}

AP_Seminar = {
    'course': 'AP Seminar',
    'unitsAndWeightings': {
        'Interdisciplinary Team Project': 20,
        'Individual Research-Based Essay and Presentation': 35,
        'Seminars': 45,
    }
}

AP_2D_Art_and_Design = {
    'course': 'AP 2-D Art and Design',
    'unitsAndWeightings': {
        'Unit 1: Skill Acquisition': 20,
        'Unit 2: Skill Application': 30,
        'Unit 3: Synthesis and Connection': 50,
    }
}

AP_3D_Art_and_Design = {
    'course': 'AP 3-D Art and Design',
    'unitsAndWeightings': {
        'Unit 1: Skill Acquisition': 20,
        'Unit 2: Skill Application': 30,
        'Unit 3: Synthesis and Connection': 50,
    }
}

AP_Drawing = {
    'course': 'AP Drawing',
    'unitsAndWeightings': {
        'Unit 1: Skill Acquisition': 20,
        'Unit 2: Skill Application': 30,
        'Unit 3: Synthesis and Connection': 50,
    }
}

AP_Art_History = {
    'course': 'AP Art History',
    'unitsAndWeightings': {
        'Unit 1: Global Prehistory and Ancient Mediterranean': 10,
        'Unit 2: Early Europe and Colonial Americas': 15,
        'Unit 3: Later Europe and Americas': 15,
        'Unit 4: Indigenous Americas and Global Indigenous Cultures': 20,
        'Unit 5: Africa': 15,
        'Unit 6: West and Central Asia': 10,
        'Unit 7: South, East, and Southeast Asia': 10,
        'Unit 8: Oceania': 5,
    }
}
AP_Music_Theory = {
    'course': 'AP Music Theory',
    'unitsAndWeightings': {
        'Unit 1: Notational Skills': 15,
        'Unit 2: Aural Skills': 25,
        'Unit 3: Analytical Skills': 45,
        'Unit 4: Composition Skills': 15,
    }
}

AP_English_Language_and_Composition = {
    'course': 'AP English Language and Composition',
    'unitsAndWeightings': {
        'Unit 1: Rhetorical Analysis': 20,
        'Unit 2: Argumentation': 25,
        'Unit 3: Synthesis': 25,
        'Unit 4: Analytical Essay': 30,
    }
}

AP_English_Literature_and_Composition = {
    'course': 'AP English Literature and Composition',
    'unitsAndWeightings': {
        'Unit 1: Literary Analysis': 25,
        'Unit 2: Poetry Analysis': 25,
        'Unit 3: Prose Analysis': 25,
        'Unit 4: Analytical Essay': 25,
    }
}

AP_African_American_Studies = {
    'course': 'AP African American Studies',
    'unitsAndWeightings': {
        'Unit 1: Historical Context and Foundations': 20,
        'Unit 2: Cultural Context and Criticism': 30,
        'Unit 3: Literary Analysis': 25,
        'Unit 4: Research-Based Argument': 25,
    }
}
AP_Comparative_Government_and_Politics = {
    'course': 'AP Comparative Government and Politics',
    'unitsAndWeightings': {
        'Unit 1: Comparative Methods': 25,
        'Unit 2: Sovereignty, Authority, and Power': 25,
        'Unit 3: Political Institutions': 25,
        'Unit 4: Citizens, Society, and the State': 25,
    }
}

AP_European_History = {
    'course': 'AP European History',
    'unitsAndWeightings': {
        'Unit 1: Renaissance and Exploration': 15,
        'Unit 2: Age of Reformation': 10,
        'Unit 3: Absolutism and Constitutionalism': 15,
        'Unit 4: Scientific, Philosophical, and Political Developments': 20,
        'Unit 5: Conflict, Crisis, and Reaction in the Late 18th Century': 10,
        'Unit 6: Industrialization and its Effects': 10,
        'Unit 7: 19th Century Perspectives and Political Developments': 10,
        'Unit 8: 20th Century Global Conflicts': 10,
    }
}

AP_Human_Geography = {
    'course': 'AP Human Geography',
    'unitsAndWeightings': {
        'Unit 1: Thinking Geographically': 5,
        'Unit 2: Population and Migration': 13,
        'Unit 3: Cultural Patterns and Processes': 13,
        'Unit 4: Political Patterns and Processes': 13,
        'Unit 5: Agricultural and Rural Land Use': 13,
        'Unit 6: Industrialization and Economic Development': 13,
        'Unit 7: Cities and Urban Land Use': 13,
        'Unit 8: Globalization and Environmental Impacts': 13,
    }
}
AP_Comparative_Government_and_Politics = {
    'course': 'AP Comparative Government and Politics',
    'unitsAndWeightings': {
        'Unit 1: Comparative Methods': 25,
        'Unit 2: Sovereignty, Authority, and Power': 25,
        'Unit 3: Political Institutions': 25,
        'Unit 4: Citizens, Society, and the State': 25,
    }
}

AP_European_History = {
    'course': 'AP European History',
    'unitsAndWeightings': {
        'Unit 1: Renaissance and Exploration': 15,
        'Unit 2: Age of Reformation': 10,
        'Unit 3: Absolutism and Constitutionalism': 15,
        'Unit 4: Scientific, Philosophical, and Political Developments': 20,
        'Unit 5: Conflict, Crisis, and Reaction in the Late 18th Century': 10,
        'Unit 6: Industrialization and its Effects': 10,
        'Unit 7: 19th Century Perspectives and Political Developments': 10,
        'Unit 8: 20th Century Global Conflicts': 10,
    }
}

AP_Human_Geography = {
    'course': 'AP Human Geography',
    'unitsAndWeightings': {
        'Unit 1: Thinking Geographically': 5,
        'Unit 2: Population and Migration': 13,
        'Unit 3: Cultural Patterns and Processes': 13,
        'Unit 4: Political Patterns and Processes': 13,
        'Unit 5: Agricultural and Rural Land Use': 13,
        'Unit 6: Industrialization and Economic Development': 13,
        'Unit 7: Cities and Urban Land Use': 13,
        'Unit 8: Globalization and Environmental Impacts': 13,
    }
}
AP_Macroeconomics = {
    'course': 'AP Macroeconomics',
    'unitsAndWeightings': {
        'Unit 1: Basic Economic Concepts': 10,
        'Unit 2: Measurement of Economic Performance': 14,
        'Unit 3: National Income and Price Determination': 12.5,
        'Unit 4: Financial Sector': 17.5,
        'Unit 5: Long-Run Consequences of Stabilization Policies': 25,
        'Unit 6: Open Economy: International Trade and Finance': 17.5,
    }
}

AP_Microeconomics = {
    'course': 'AP Microeconomics',
    'unitsAndWeightings': {
        'Unit 1: Basic Economic Concepts': 11,
        'Unit 2: The Nature and Functions of Product Markets': 62.5,
        'Unit 3: Factor Markets': 14,
        'Unit 4: Market Failure and the Role of Government': 15,
    }
}

AP_Psychology = {
    'course': 'AP Psychology',
    'unitsAndWeightings': {
        'Unit 1: Scientific Foundations of Psychology': 12,
        'Unit 2: Biological Bases of Behavior': 9,
        'Unit 3: Sensation and Perception': 7,
        'Unit 4: Learning': 8,
        'Unit 5: Cognitive Psychology': 15,
        'Unit 6: Developmental Psychology': 8,
        'Unit 7: Motivation, Emotion, and Personality': 13,
        'Unit 8: Clinical Psychology': 14,
        'Unit 9: Social Psychology': 9,
    }
}

AP_United_States_Government_and_Politics = {
    'course': 'AP United States Government and Politics',
    'unitsAndWeightings': {
        'Unit 1: Foundations of American Democracy': 18.5,
        'Unit 2: Interactions Among Branches of Government': 30.5,
        'Unit 3: Civil Liberties and Civil Rights': 18.5,
        'Unit 4: American Political Ideologies and Beliefs': 12.5,
        'Unit 5: Political Participation': 12.5,
    }
}

AP_United_States_History = {
    'course': 'AP United States History',
    'unitsAndWeightings': {
        'Unit 1: Colonial America': 7,
        'Unit 2: The American Revolution': 5,
        'Unit 3: The Constitution and the New Republic': 7,
        'Unit 4: The Age of Jefferson': 5,
        'Unit 5: The Age of Jackson': 5,
        'Unit 6: Antebellum America': 11,
        'Unit 7: Civil War and Reconstruction': 13.5,
        'Unit 8: Industrialization and Gilded Age': 11,
        'Unit 9: Progressivism and Imperialism': 7,
        'Unit 10: World War I and the 1920s': 7,
        'Unit 11: The Great Depression and the New Deal': 9,
        'Unit 12: World War II': 11,
        'Unit 13: Postwar America and the Cold War': 11,
        'Unit 14: The 1960s and Civil Rights': 9,
        'Unit 15: The 1970s to the Present': 11,
    }
}

AP_World_History_Modern = {
    'course': 'AP World History: Modern',
    'unitsAndWeightings': {
        'Unit 1: The Global Tapestry': 9,
        'Unit 2: Networks of Exchange': 9,
        'Unit 3: Land-Based Empires': 13.5,
        'Unit 4: Transoceanic Interconnections': 13.5,
        'Unit 5: Revolutions': 9,
        'Unit 6: Consequences of Industrialization': 11,
        'Unit 7: Global Conflict': 13.5,
        'Unit 8: Cold War and Decolonization': 11,
        'Unit 9: Globalization': 9,
    }
}

AP_Computer_Science_A = {
    'course': 'AP Computer Science A',
    'unitsAndWeightings': {
        'Unit 1: Primitive Types': 12.5,
        'Unit 2: Using Objects': 17.5,
        'Unit 3: Boolean Expressions and if Statements': 17.5,
        'Unit 4: Iteration': 22.5,
        'Unit 5: Writing Classes': 12.5,
        'Unit 6: Arrays': 12.5,
    }
}

AP_Computer_Science_Principles = {
    'course': 'AP Computer Science Principles',
    'unitsAndWeightings': {
        'Unit 1: The Internet': 6,
        'Unit 2: Digital Information': 14,
        'Unit 3: Algorithms and Programming': 23,
        'Unit 4: Computer System': 14,
        'Unit 5: Impact of Computing': 14,
    }
}

AP_Calculus_AB = {
    'course': 'AP Calculus AB',
    'unitsAndWeightings': {
        'Unit 1: Limits and Continuity': 11,
        'Unit 2: Differentiation: Definition and Fundamental Properties': 13.5,
        'Unit 3: Differentiation: Composite, Implicit, and Inverse Functions': 11,
        'Unit 4: Contextual Applications of Differentiation': 12.5,
        'Unit 5: Analytical Applications of Differentiation': 12.5,
        'Unit 6: Integration and Accumulation of Change': 16.5,
        'Unit 7: Differential Equations': 7.5,
        'Unit 8: Applications of Integration': 12.5,
    }
}

AP_Calculus_BC = {
    'course': 'AP Calculus BC',
    'unitsAndWeightings': {
        'Unit 1: Limits and Continuity': 11,
        'Unit 2: Differentiation: Definition and Fundamental Properties': 13.5,
        'Unit 3: Differentiation: Composite, Implicit, and Inverse Functions': 11,
        'Unit 4: Contextual Applications of Differentiation': 12.5,
        'Unit 5: Analytical Applications of Differentiation': 12.5,
        'Unit 6: Integration and Accumulation of Change': 16.5,
        'Unit 7: Differential Equations': 7.5,
        'Unit 8: Applications of Integration': 12.5,
        'Unit 9: Parametric Equations, Polar Coordinates, and Vector-Valued Functions': 7.5,
    }
}

AP_Statistics = {
    'course': 'AP Statistics',
    'unitsAndWeightings': {
        'Unit 1: Exploring Data': 25,
        'Unit 2: Sampling and Experimentation': 12.5,
        'Unit 3: Anticipating Patterns': 25,
        'Unit 4: Statistical Inference': 35,
    }
}

AP_Biology = {
    'course': 'AP Biology',
    'unitsAndWeightings': {
        'Unit 1: Chemistry of Life': 9.5,
        'Unit 2: Cell Structure and Function': 11.5,
        'Unit 3: Cellular Energetics': 14,
        'Unit 4: Cell Communication and Cell Cycle': 14,
        'Unit 5: Heredity': 10.5,
        'Unit 6: Gene Expression and Regulation': 14,
        'Unit 7: Natural Selection': 12,
        'Unit 8: Ecology': 12,
    }
}

AP_Chemistry = {
    'course': 'AP Chemistry',
    'unitsAndWeightings': {
        'Unit 1: Atomic Structure and Properties': 8,
        'Unit 2: Molecular and Ionic Compound Structure and Properties': 8,
        'Unit 3: Intermolecular Forces and Properties': 20,
        'Unit 4: Chemical Reactions': 15,
        'Unit 5: Kinetics': 10,
        'Unit 6: Thermodynamics': 14,
        'Unit 7: Chemical Equilibrium': 10,
        'Unit 8: Acids and Bases': 10,
        'Unit 9: Applications of Thermodynamics': 12,
        'Unit 10: Electrochemistry': 12,
        'Unit 11: Nuclear Chemistry': 12,
    }
}

AP_Environmental_Science = {
    'course': 'AP Environmental Science',
    'unitsAndWeightings': {
        'Unit 1: The Living World: Ecosystems': 12.5,
        'Unit 2: The Living World: Biodiversity': 12.5,
        'Unit 3: Populations': 12.5,
        'Unit 4: Earth Systems and Resources': 12.5,
        'Unit 5: Land and Water Use': 12.5,
        'Unit 6: Energy Resources and Consumption': 12.5,
        'Unit 7: Atmospheric Pollution': 12.5,
        'Unit 8: Aquatic and Terrestrial Pollution': 12.5,
        'Unit 9: Global Change': 12.5,
    }
}

AP_Physics_1_Algebra_Based = {
    'course': 'AP Physics 1: Algebra-Based',
    'unitsAndWeightings': {
        'Unit 1: Kinematics': 15,
        'Unit 2: Dynamics: Newton’s Laws': 18,
        'Unit 3: Circular Motion and Gravitation': 10,
        'Unit 4: Energy': 15,
        'Unit 5: Momentum': 13,
        'Unit 6: Simple Harmonic Motion': 10,
        'Unit 7: Torque and Rotational Motion': 10,
        'Unit 8: Electric Charge and Electric Force': 10,
        'Unit 9: DC Circuits': 10,
        'Unit 10: Mechanical Waves and Sound': 10,
        'Unit 11: Reflection and Refraction of Light': 10,
        'Unit 12: Geometric Optics': 10,
    }
}

AP_Physics_2_Algebra_Based = {
    'course': 'AP Physics 2: Algebra-Based',
    'unitsAndWeightings': {
        'Unit 1: Fluids': 14,
        'Unit 2: Thermodynamics': 14,
        'Unit 3: Electric Force, Field, and Potential': 14,
        'Unit 4: Electric Circuits': 14,
        'Unit 5: Magnetism and Electromagnetic Induction': 14,
        'Unit 6: Geometric and Physical Optics': 14,
        'Unit 7: Quantum, Atomic, and Nuclear Physics': 14,
    }
}

AP_Physics_C_Electricity_and_Magnetism = {
    'course': 'AP Physics C: Electricity and Magnetism',
    'unitsAndWeightings': {
        'Unit 1: Electrostatics': 25,
        'Unit 2: Conductors, Capacitors, Dielectrics': 25,
        'Unit 3: Electric Circuits': 25,
        'Unit 4: Magnetic Fields': 25,
        'Unit 5: Electromagnetism': 25,
    }
}

AP_Physics_C_Mechanics = {
    'course': 'AP Physics C: Mechanics',
    'unitsAndWeightings': {
        'Unit 1: Kinematics': 25,
        'Unit 2: Newton’s Laws of Motion': 25,
        'Unit 3: Work, Energy, and Power': 25,
        'Unit 4: Systems of Particles and Linear Momentum': 25,
        'Unit 5: Circular Motion and Rotation': 25,
    }
}

AP_Chinese_Language_and_Culture = {
    'course': 'AP Chinese Language and Culture',
    'unitsAndWeightings': {
        'Unit 1: Global Challenges': 25,
        'Unit 2: Industrialization and Economic Development': 30,
        'Unit 3: Cultural and Intellectual Developments': 25,
        'Unit 4: Nationalism and Independence Movements': 15,
        'Unit 5: Demographic and Environmental Developments': 15,
    }
}

AP_French_Language_and_Culture = {
    'course': 'AP French Language and Culture',
    'unitsAndWeightings': {
        'Unit 1: Personal and Public Identities': 14.5,
        'Unit 2: Families and Communities': 12.5,
        'Unit 3: Science and Technology': 12.5,
        'Unit 4: Global Challenges': 12.5,
        'Unit 5: Contemporary Life': 14.5,
    }
}

AP_German_Language_and_Culture = {
    'course': 'AP German Language and Culture',
    'unitsAndWeightings': {
        'Unit 1: Beauty and Aesthetics': 14.5,
        'Unit 2: Contemporary Life': 14.5,
        'Unit 3: Families and Communities': 12.5,
        'Unit 4: Science and Technology': 12.5,
        'Unit 5: Personal and Public Identities': 14.5,
    }
}

AP_Italian_Language_and_Culture = {
    'course': 'AP Italian Language and Culture',
    'unitsAndWeightings': {
        'Unit 1: Global Challenges': 12.5,
        'Unit 2: Science and Technology': 12.5,
        'Unit 3: Contemporary Life': 14.5,
        'Unit 4: Personal and Public Identities': 14.5,
        'Unit 5: Families and Communities': 14.5,
    }
}

AP_Japanese_Language_and_Culture = {
    'course': 'AP Japanese Language and Culture',
    'unitsAndWeightings': {
        'Unit 1: Global Challenges': 12.5,
        'Unit 2: Contemporary Life': 14.5,
        'Unit 3: Families and Communities': 12.5,
        'Unit 4: Personal and Public Identities': 14.5,
        'Unit 5: Science and Technology': 12.5,
    }
}

AP_Latin = {
    'course': 'AP Latin',
    'unitsAndWeightings': {
        'Unit 1: Interpretive Communication': 30,
        'Unit 2: Interpretive Communication: Analyzing Latin Poetry': 20,
        'Unit 3: Interpretive Communication: Analyzing Latin Prose': 20,
        'Unit 4: Interpersonal and Presentational Communication': 30,
    }
}

AP_Spanish_Language_and_Culture = {
    'course': 'AP Spanish Language and Culture',
    'unitsAndWeightings': {
        'Unit 1: Beauty and Aesthetics': 14.5,
        'Unit 2: Contemporary Life': 14.5,
        'Unit 3: Families and Communities': 12.5,
        'Unit 4: Science and Technology': 12.5,
        'Unit 5: Personal and Public Identities': 14.5,
    }
}

AP_Spanish_Literature_and_Culture = {
    'course': 'AP Spanish Literature and Culture',
    'unitsAndWeightings': {
        'Unit 1: Contextualizing Literary Works': 12.5,
        'Unit 2: Analyzing Literary Works': 50,
        'Unit 3: Synthesizing Literary Works': 30,
    }
}

AP_Psychology = {
    'course': 'AP Psychology',
    'unitsAndWeightings': {
        'Unit 1: Scientific Foundations of Psychology': 12,
        'Unit 2: Biological Bases of Behavior': 9,
        'Unit 3: Sensation and Perception': 7,
        'Unit 4: Learning': 8,
        'Unit 5: Cognitive Psychology': 15,
        'Unit 6: Developmental Psychology': 8,
        'Unit 7: Motivation, Emotion, and Personality': 13,
        'Unit 8: Clinical Psychology': 14,
        'Unit 9: Social Psychology': 9,
    }
}

mycol.insert_one(AP_Research)
mycol.insert_one(AP_Seminar)
mycol.insert_one(AP_2D_Art_and_Design)
mycol.insert_one(AP_3D_Art_and_Design)
mycol.insert_one(AP_Drawing)
mycol.insert_one(AP_Art_History)
mycol.insert_one(AP_Music_Theory)
mycol.insert_one(AP_English_Language_and_Composition)
mycol.insert_one(AP_English_Literature_and_Composition)
mycol.insert_one(AP_African_American_Studies)
mycol.insert_one(AP_Comparative_Government_and_Politics)
mycol.insert_one(AP_European_History)
mycol.insert_one(AP_Human_Geography)
mycol.insert_one(AP_Macroeconomics)
mycol.insert_one(AP_Microeconomics)
mycol.insert_one(AP_Psychology)
mycol.insert_one(AP_United_States_Government_and_Politics)
mycol.insert_one(AP_United_States_History)
mycol.insert_one(AP_World_History_Modern)
mycol.insert_one(AP_Computer_Science_A)
mycol.insert_one(AP_Computer_Science_Principles)
mycol.insert_one(AP_Calculus_AB)
mycol.insert_one(AP_Calculus_BC)
mycol.insert_one(AP_Statistics)
mycol.insert_one(AP_Biology)
mycol.insert_one(AP_Chemistry)
mycol.insert_one(AP_Environmental_Science)
mycol.insert_one(AP_Physics_1_Algebra_Based)
mycol.insert_one(AP_Physics_2_Algebra_Based)
mycol.insert_one(AP_Physics_C_Electricity_and_Magnetism)
mycol.insert_one(AP_Physics_C_Mechanics)
mycol.insert_one(AP_Chinese_Language_and_Culture)
mycol.insert_one(AP_French_Language_and_Culture)
mycol.insert_one(AP_German_Language_and_Culture)
mycol.insert_one(AP_Italian_Language_and_Culture)
mycol.insert_one(AP_Japanese_Language_and_Culture)
mycol.insert_one(AP_Latin)
mycol.insert_one(AP_Spanish_Language_and_Culture)
mycol.insert_one(AP_Spanish_Literature_and_Culture)

#x = mycol.delete_many({})

print ("Inserted successfully")