from flask import Flask, render_template, request, redirect, url_for, session
import userFunctions
import pymongo
import algorithm
import datetime
import json

app = Flask(__name__, static_url_path='/static')
app.secret_key = 'DHSkey'  # Change this to a random secret key


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/info")
def info():
    return render_template("info.html")

@app.route("/aboutus")
def aboutus():
    return render_template("aboutUs.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('username') is not None:
        return redirect(url_for('settings'))
    else:
        error = None
        if request.method == 'POST':
            result = userFunctions.login(request.form['username'], request.form['password'])
            if result == "Login Successful":
                session['username'] = request.form['username']  # Store username in session
                return redirect(url_for('settings'))
            elif result == "Login Failed":
                error = "Invalid Credentials. Please try again."
            elif result == "User does not exist":
                error = "User does not exist. Please register."
        return render_template('login.html', error=error)

@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        result = userFunctions.create_user(request.form['username'], request.form['password'])
        print(result)
        if result == "User Already Exists":
            error = "Invalid Username -> User Already Exists"
            return render_template('register.html', error=error)
        else:
            session['username'] = request.form['username']
            return redirect(url_for('settings'))
    return render_template('register.html')

@app.route('/changePassword', methods=['GET', 'POST'])
def changePassword():
    if request.method == 'POST':
        result = userFunctions.changePassword(session['username'], request.form['currentPassword'], request.form['newPassword'])
        if result == "User password updated successfully":
            return redirect(url_for('settings'))
        else:
            return render_template('changePassword.html', error=result)
    elif session.get('username') is not None:
        return render_template('changePassword.html')
    else:
        return redirect(url_for('login'))

@app.route('/useAPEXA', methods=['GET', 'POST'])
def useAPEXA():
    if session.get('username') is not None:
        if session.get('username') == 'None':
            return redirect(url_for('login'))
        else:
            sstudy_schedule = userFunctions.getStudySchedule(session.get('username'))
            if sstudy_schedule == 'None':
                return redirect(url_for('settings'))
            
            date = (datetime.date(int(datetime.datetime.now().strftime("%Y")), int(datetime.datetime.now().strftime("%m")), int(datetime.datetime.now().strftime("%d")))).strftime('%m/%d/%Y')
            print (sstudy_schedule)
            study_schedule = eval(sstudy_schedule)
            for dayNumber in study_schedule['study_schedule']:
                if study_schedule['study_schedule'][dayNumber]['date'] == date:
                    today_info = study_schedule['study_schedule'][dayNumber]['courses']
            accessdateInfo = None
            accessDate = None
            if request.method == 'POST':
                for dayNumber in study_schedule['study_schedule']:
                    if study_schedule['study_schedule'][dayNumber]['date'] == request.form['accessDate']:
                        accessdateInfo = study_schedule['study_schedule'][dayNumber]['courses']
                        accessDate = study_schedule['study_schedule'][dayNumber]['date']

            print(today_info)
            print(date)
            username = session.get('username')
            return render_template('useAPEXA.html', study_schedule=study_schedule, username=username, cdate=date, today_info=today_info, accessDate=accessDate, accessdateInfo=accessdateInfo)
    else:
        return redirect(url_for('login'))


@app.route('/logout')
def logout():
    session.pop('username', None)
    print('You were successfully logged out', 'success')
    return redirect(url_for('login'))

def str_to_key_value(text):
    
  if not text:
    return {}  # Handle empty string case
  key, value = text.split(":", 1)  # Split at most once on ':'
  return {key.strip(): value.strip()}  # Remove leading/trailing whitespace

def convert_string_to_dict(text):
  try:
    # Remove extra quotes around the string
    cleaned_text = text.strip()[1:-1]
    # Parse the cleaned string as JSON and load it into a dictionary
    return json.loads(cleaned_text)
  except json.JSONDecodeError:
    raise ValueError("Invalid input format. Could not parse as JSON.")

@app.route('/deleteSchedule', methods=['GET', 'POST'])
def deleteSchedule():
    userFunctions.addStudySchedule(session.get('username'), 'None')
    return redirect(url_for('settings'))


@app.route('/settings', methods=['GET', 'POST'])
def settings():
    userFunctions.addStudySchedule(session.get('username'), 'None')
    if session.get('username') != 'None':
        if userFunctions.getStudySchedule(session.get('username')) != 'None':
            return redirect(url_for('useAPEXA'))
        if request.method == 'POST':
            scoursesAndDates = str(request.form['coursesAndDates'])
            preference = request.form['preferences']
            #print("coursesAndDates",scoursesAndDates)
            #print("preference", preference)

            coursesAndDates = eval(scoursesAndDates)
            print("coursesAndDates",coursesAndDates)
            
            for course in coursesAndDates:
                coursesAndDates[course] = coursesAndDates[course].split('_')

            study_schedule = algorithm.createSchedule(coursesAndDates, preference)
            username = session.get('username')
            userFunctions.addStudySchedule(username, study_schedule)
            print("Redirecting ..... useAPEXA")
            return redirect(url_for('useAPEXA'))
        elif request.method == 'GET':
            print ("first time)")
            username = session.get('username')
            return render_template('settings.html', username=username)
    else:
        return redirect(url_for('login'))





if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)