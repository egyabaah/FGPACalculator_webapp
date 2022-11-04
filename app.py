from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_session import Session
from tempfile import mkdtemp
from helpers import Grade, predictGrade
import string
import random
from cs50 import SQL

# Configure application
app = Flask(__name__)
app.secret_key = "REMOVED_BEFORE_PUBLISHING"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_FILE_DIR"] = mkdtemp()
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Connecting to database
# connection = None
# #connection = sqlite3.connect("grades.db")
# connection = sqlite3.connect('grades.db', check_same_thread=False)
# #     print("Connection successful")
# # except Error as e:
# #     print(f"The error '{e}' occured")
# # connection = create_connection("/grades.db")
db = SQL("sqlite:///grades.db")


#
@app.route("/", methods=["GET", "POST"])
def index():
    """
    Loads homepage
    """
    if request.method == "GET":
        # clears session
        session.clear()
        # Displays index.html
        return render_template("index.html")
    # elif request.method == "POST":
    #     cYear = request.form.get('level')
    #     cSem = request.form.get('sem')
    #     # print(request.form.getlist("level"))
    #     try:
    #         cSem = int(cSem)
    #         cYear = int(cYear)
    #     except:
    #         # display error
    #         pass
    #     aSem = cSem - 1
    #     if aSem == 2:
    #         aSem = "2nd Semester"
    #     else:
    #         aSem = "1st Semester"
    #     aYear = str(cYear) + "00"
    #     if cSem == 3:
    #         cYear += 1
    #         cSem = 1
    #     test1 = Grade()
    #     for i in range(1, cYear + 1):
    #         sem = dict()
    #         sem2 = dict()

    #         #test1.cgl = []

    #         for j in range(1, 3):
    #             if cSem == j and cYear == i:
    #                 break
    #             cgl = []
    #             print("year=", i, "sem", j)

    #             test1.userGrades["year" + str(i)] = sem
    #             test1.creditHours["year" + str(i)] = sem2

    #             cct = 0
    #             numCourses = request.form.get("numCourses" + str(i) + str(j))
    #             try:
    #                 numCourses = int(numCourses)
    #             except:
    #                 pass
    #                 # render apology
    #             count = 1
    #             while count < numCourses + 1:
    #                 grade = request.form.get("course" + str(i) + str(j) + str(count))

    #                 creditHour = request.form.get(
    #                     "chcourse" + str(i) + str(j) + str(count))
    #                 print(creditHour)
    #                 try:
    #                     creditHour = int(creditHour)
    #                 except:
    #                     #render apology
    #                     pass
    #                 if grade in test1.gpt[1].keys() and creditHour in test1.gpt.keys():
    #                     if grade in ["E", "F"]:
    #                         try:
    #                             courseid = "resitcourse" + str(i) + str(j) + str(count)
    #                             print(courseid)
    #                             resitgrade = request.form.getlist(courseid)
    #                             print(resitgrade)
    #                             for b in range(len(resitgrade)):
    #                                 if resitgrade[b] in test1.gpt[1].keys():
    #                                     print("imam =" + resitgrade[b])
    #                                     cgl.append(
    #                                     test1.gpt[creditHour][resitgrade[b]])
    #                                     cct += creditHour

    #                         except:
    #                             print('firsterror')
    #                             pass
    #                     print("We move and we move")
    #                     cgl.append(test1.gpt[creditHour][grade])
    #                     cct += creditHour
    #                 count += 1
    #             test1.creditHours["year" + str(i)]["sem"+ str(j)] = cct
    #             test1.userGrades["year" + str(i)]["sem"+str(j)] = cgl

    #     userGrades1 = test1.userGrades
    #     print(userGrades1)
    #     print(test1.creditHours)
    #     for years in userGrades1:
    #         print(years)
    #         test1.calculateGPA(years)

    #     test1.calculateCGPA()
    #     for c in test1.allClass:
    #         test1.classCalc(c)
    #     myvals = {}
    #     myvals["userGPA"] = test1.userGPA
    #     myvals["toGetClass"] = test1.toGetClass
    #     myvals["remainingGPA"] = test1.remainingGPA
    #     myvals["actualCGPA"] = test1.actualCGPA
    #     myvals["maxCGPA"] = test1.maxCGPA
    #     myvals["lostGPA"] = test1.lostGPA
    #     myvals["cYear"] = aYear
    #     myvals["cSem"] = aSem
    #     print(myvals)
    #     return render_template("results.html", myvals = myvals)


@app.route("/fgpa-result", methods=["GET", "POST"])
def fgparesult():
    """
    Displays results for after calculating user's FGPA
    """
    # If method is "POST"
    if request.method == "POST":
        # Gets users last completed Level; added extra 1
        cYear = request.form.get('level')
        # Gets users last completed Semester; added extra 1
        cSem = request.form.get('sem')
        # print(request.form.getlist("level"))

        # Coverts cYear and cSem to integers
        try:
            cSem = int(cSem)
            cYear = int(cYear)
        except:
            # display error
            pass

        # Checks if user ticked that its his first year and has no grades
        firstyear = request.form.get("year")
        # If user is a fresher(first year) with no grades,
        if firstyear:
            # Assign cYear and cSem to 0 and
            cSem = 0
            cYear = 0
            # String for of level and semesters; will be displayed in /fgpa-result page
            aYear = " 100"
            aSem = " with 0 completed semesters"
        else:
            # String for of last completed level and semesters; will be displayed in /fgpa-result page
            aSem = cSem - 1
            if aSem == 2:
                aSem = "2nd Semester"
            else:
                aSem = "1st Semester"
            aYear = str(cYear) + "00"
        # If cSem is 3 increase cYear by 1 and make cSem 1; changing to next  level for range
        if cSem == 3:
            cYear += 1
            cSem = 1
        # Intialise test1 to Grade class
        test1 = Grade()
        # Run loop through all user completed years/levels
        for i in range(1, cYear + 1):
            # Empty dictionary to hold individual semester's grades and credit hours
            semgrades = dict()
            semCh = dict()

            #test1.cgl = []

            # Run loop through all completed semesters within each year or level
            for j in range(1, 3):
                # Exit loop after last semester in last completed level/year by user
                if cSem == j and cYear == i:
                    break
                # print("year=", i, "sem", j)

                # Creates dictionary to hold current semester's grades
                test1.userGrades["year" + str(i)] = semgrades
                # Creates dictionary to hold current semester's credit hours
                test1.creditHours["year" + str(i)] = semCh
                # List to hold numerical values of grades for a particular semester
                cgl = []
                # Variable to hold sum of users credit hours for current semester
                cct = 0
                # Gets total number of courses specified by user for current semester; string
                numCourses = request.form.get("numCourses" + str(i) + str(j))
                # Coverts numCourses to integer
                try:
                    numCourses = int(numCourses)
                except:
                    pass
                    # render apology
                # Initialise count to 1; Will be used to get individual course info
                count = 1
                # Runs loop through all courses for current semester
                while count < numCourses + 1:
                    # Get grade for current course
                    grade = request.form.get(
                        "course" + str(i) + str(j) + str(count))

                    # Get credit hour for current course
                    creditHour = request.form.get(
                        "chcourse" + str(i) + str(j) + str(count))
                    # print(creditHour)
                    # Converts creditHour to integer
                    try:
                        creditHour = int(creditHour)
                    except:
                        # render apology
                        pass
                    # If grade and credit hour is part of already hard coded grades and credit hours respectively.
                    if grade in test1.gpt[1].keys() and creditHour in test1.gpt.keys():
                        # Checks if current course's grade is 'E' or 'F'; user failed current course
                        if grade in ["E", "F"]:
                            # If user failed check if they have written resit
                            try:
                                # key of resit for current course in form data(js Object) receive
                                courseid = "resitcourse" + \
                                    str(i) + str(j) + str(count)
                                # print(courseid)
                                # Gets current course resit list if user has written one or more
                                resitgrade = request.form.getlist(courseid)
                                # print(resitgrade)
                                # Loop through current course's resit list
                                for b in range(len(resitgrade)):
                                    # If current resit grade part of already hard coded grades
                                    if resitgrade[b] in test1.gpt[1].keys():
                                        # print("imam =" + resitgrade[b])
                                        # Adds numerical value of current resit grade to cgl
                                        cgl.append(
                                            test1.gpt[creditHour][resitgrade[b]])
                                        # Adds numerical value of current resit credit hour to cct
                                        cct += creditHour

                            except:
                                # print('firsterror')
                                # Pass if there is any error
                                pass
                        # print("We move and we move")
                        # Adds numerical value of current course's grade to cgl
                        cgl.append(test1.gpt[creditHour][grade])
                        # Adds numerical value of current course's credit hour to cct
                        cct += creditHour
                    # increase count by 1; move to the next course
                    count += 1
                # Sets test1.creditHours for current sem to cct
                test1.creditHours["year" + str(i)]["sem" + str(j)] = cct
                # Sets test1.userGrades for current sem to cgl
                test1.userGrades["year" + str(i)]["sem"+str(j)] = cgl
        # Assign test1.userGrades to userGrades1
        userGrades1 = test1.userGrades
        # print(userGrades1)
        # print(test1.creditHours)

        # Calculate GPA for individual semesters
        for years in userGrades1:
            # print(years)
            test1.calculateGPA(years)
        # Calculates users current CGPA
        test1.calculateCGPA()
        # Calculates remaining FGPA user must get in order to complete with a specific class
        for c in test1.allClass:
            test1.classCalc(c)
        # Calculates GPA user must get for individual sems in order to complete with a specified class
        for c in test1.toGetClass:
            # print(c)
            test1.calcGradeToGetClass(test1.toGetClass[c], c)
        # Initialise myvals to an empty dictionary; Holds all info tha will be displayed in next page
        myvals = {}
        # Give myvals values from test1
        myvals["userGPA"] = test1.userGPA
        myvals["toGetClass"] = test1.toGetClass
        myvals["remainingGPA"] = test1.remainingGPA
        myvals["actualCGPA"] = test1.actualCGPA
        myvals["maxCGPA"] = test1.maxCGPA
        myvals["lostGPA"] = test1.lostGPA
        # Gives string of level/year and semester to myvals
        myvals["cYear"] = aYear
        myvals["cSem"] = aSem
        # print("userGPA=", test1.userGPA)
        # print("userCGPA=", test1.userCGPA)
        # print("userCurrentCGPA=", test1.userCurrentCGPA)
        # print(myvals)

        # Variable to hold all letters and numbers and special characters
        letters = string.ascii_lowercase
        letters += string.ascii_uppercase
        letters += "1234567489!@#$%^&*()_+{}<>?/.,"
        # try:
        # Gets session id of user
        user = session.get("user_id")
        # Username of current user
        username = ''
        # If user has no session id; new user
        if user == None:
            # Automatically generate a username(15 character string) for use
            username = "".join(random.choice(letters) for i in range(15))
            # Insert user data into database
            db.execute("INSERT INTO users(currentfgpa, username) VALUES(?, ?)",
                       test1.actualCGPA, username)
        # If user is not a new user,
        else:
            # Gets username
            username = db.execute("SELECT * FROM users WHERE id = ?", user)
            username = username[0]["username"]
            # print("username= ", username)
            # Updates user data in table user in database
            db.execute("UPDATE users SET (currentfgpa) = ? WHERE username = ?",
                       test1.actualCGPA, username)
        # Gets user_id from database
        rows = db.execute(
            "SELECT * FROM users  WHERE  username = ? ", username)
        # Sets session[user_id] to user_id in database
        session["user_id"] = rows[0]["id"]
        # Adds username and user_id to my vals dictionary
        myvals["username"] = username
        myvals["user_id"] = session["user_id"]

        # Loop through all classes
        for c in test1.allClass:
            # If GPA in uncompletedGPA for current class is None; Meaning user can't graduate with current class
            if test1.uncompletedGPA[c] == None:
                # Insert 'N/A' into current class's table current semesters column in database if user can't make it
                db.execute("INSERT INTO ? (user_id, GPA, CGPA) VALUES(?, ?, ?)",
                           c, session["user_id"],  "N/A", "N/A")
            # If GPA in uncompletedGPA for current class is not None; Meaning user can graduate with current class
            else:
                # Loop through years in test1.uncompletedGPA
                for year in test1.uncompletedGPA[c]:
                    # Loop through semesters in test1.uncompletedGPA[years]
                    for val in test1.uncompletedGPA[c][year]:
                        # print(test1.uncompletedGPA)
                        # print("table= ", c)

                        # Insert user_id, current sem's year, current sem, GPA in test1.uncompleted GPA for current semester, FGPA for current sem  into current class's table's user_id, year, sem, GPA, CGPA column in database respectively
                        db.execute("INSERT INTO ? (user_id, year, sem, GPA, CGPA) VALUES(?, ?, ?, ?, ?)", c,
                                   session["user_id"], year, val, test1.uncompletedGPA[c][year][val], test1.uncompletedFGPA[c][year][val])
        # connection.commit()
        # Display results.html with my vals as parameters
        return render_template("results.html", myvals=myvals)
    # Redirect user to homepage if request method is "GET"
    else:
        return redirect('/')

    #    return render_template
    # (results.html)

# @app.route("/grade-predictor", methods=["GET", "POST"])
# def gradepredictor():
#     if request.method == "POST":


@app.route("/gpa-and-grade-predictor-results", methods=["GET", "POST"])
def gpaandgradepredictorresults():
    # If request method is POST
    if request.method == "POST":
        # Gets filledform value from form
        filledform = request.form.get("filledform")
        # If filledform value is "No"
        if filledform == "No":
            # Gets user id from form
            user = request.form.get("user_id")
            # Gets class user wishes to get from form
            desiredclass = request.form.get("desired-class")
            # Variable to hold name of class; Eg. First Class
            classname = ""
            # Sets classname to class user chose
            if desiredclass == "fclass":
                classname = "First Class"
            elif desiredclass == "suclass":
                classname = "Second Class (Upper Division)"
            elif desiredclass == "slclass":
                classname = "Second Class (Lower Division)"
            elif desiredclass == "tclass":
                classname = "Third Class"
            elif desiredclass == "pclass":
                classname = "Pass"
            # Redirect to homepage if user id cannot be found
            if user == None:
                return redirect("/")
            # Gets user's required GPA for desired class from database
            rows = db.execute(
                "SELECT * FROM ? WHERE user_id = ?", desiredclass, user)
            # Redirect to homepage if no data is received from database
            if len(rows) < 1:
                # error
                return redirect("/")
            # Variable to hold required GPA for uncompleted semesters
            uncompletedGPA = ""

            # Sets uncompletedGPA to "N/A" If GPA column of first row of database query is "N/A"; User can't graduate with chosen class
            if rows[0]["GPA"] == "N/A":
                uncompletedGPA = "N/A"
            # If user can graduate with chosen class,
            else:
                # Sets uncompletedGPA to dictionary; Holds required GPA for individual semesters
                uncompletedGPA = {}
                # Runs loop through database query results
                for i in range(len(rows)):
                    # empty dictionary
                    sem = dict()

                    # uncompletedGPA.get(rows[i]["year"])

                    # Adds key year of current semester with dictionary as value to uncompletedGPA if not added
                    if uncompletedGPA.get(rows[i]["year"]) == None:
                        uncompletedGPA[rows[i]["year"]] = sem
                    # print("mannbvxssf= ", uncompletedGPA)

                    # Adds current semester's GPA to uncompletedGPA
                    uncompletedGPA[rows[i]["year"]
                                   ][rows[i]["sem"]] = rows[i]["GPA"]
            # print(uncompletedGPA)
            # if uncompletedGPA == "N/A":
            #     return render_template

            # Displays gpapage.html
            return render_template("gpapage.html", uncompletedGPA=uncompletedGPA, classname=classname, user_id=user)
    if request.method == "GET":
        # Redirect user to homepage if request method is GET
        return redirect("/")
        # user = session.get("user_id")
        # if user != None:
        #     form = {"filledform": "No", "desired-class": "fclass"}
        #     return redirect(url_for('gradepredictorresults', form=form, code=307))


@app.route("/grade-predictor", methods=["GET", "POST"])
def gradepredictor():
    # Display gradepredict.html if request method is "GET"
    if request.method == "GET":
        return render_template("gradepredict.html")
    # Else if request method is "POST"
    if request.method == "POST":
        # Gets GPA from form
        GPA = request.form.get("GPA")
        # print("GPA=", GPA)
        # Convert GPA to float
        try:
            GPA = float(GPA)
        except:
            # print error
            pass
        # Gets number of courses from form and converts it to integer
        try:
            coursecount = request.form.get("coursecount")
            coursecount = int(coursecount)
        except:
            # print error
            pass
        # Gets number of 3 credit hours courses from form and converts it to integer
        try:
            threech = request.form.get("threech")
            threech = int(threech)
        except:
            # error
            pass
        # Gets number of 2 credit hours courses from form and converts it to integer
        try:
            twoch = request.form.get("twoch")
            twoch = int(twoch)
        except:
            # error
            pass
        # Gets number of 1 credit hours courses from form and converts it to integer
        try:
            onech = request.form.get("onech")
            onech = int(onech)
        except:
            # error
            pass
        # Checks if number of courses equal sum of number of courses of individual credit hours
        # And also checks if GPA is not greater than 4.0
        if onech+twoch+threech == coursecount and GPA <= 4.0:
            # Assign test2 to predictGrade class
            test2 = predictGrade()
            # Sets test2.numCourse to coursecount
            test2.numCourse = coursecount
            # Sets test2.GPA to GPA
            test2.GPA = GPA
            # test2 = predictGrade()
            #
            # Adds credit hours
            test2.addCredithour(threech, twoch, onech)

            # print("totalch = ", test2.totalch)

            # Predict grades
            test2.predictOne()
            test2.predictTwo()
            test2.predictThree()
            # Assign results to test2.predictedgradesletters
            results = test2.predictedgradesletters
            # Assign gpasum to test2.gpasum
            gpasum = test2.gpasum
            # Assign chcourse to test2.chcourse
            chcourse = test2.chcourse
            # Sends old form data as argument to new page
            oldformdata = {"GPA": GPA, "coursecount": coursecount, "threech": threech, "twoch": twoch, "onech": onech }
            return render_template("gradepredict.html", results=results, chcourse=chcourse, gpasum=gpasum, oldformdata= oldformdata)
            # return render_template("predictgradesresults.html", results=results, chcourse=chcourse, gpasum=gpasum)
