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


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        session.clear()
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
    if request.method == "POST":
        cYear = request.form.get('level')
        cSem = request.form.get('sem')
        # print(request.form.getlist("level"))
        try:
            cSem = int(cSem)
            cYear = int(cYear)
        except:
            # display error
            pass

        firstyear = request.form.get("year")
        if firstyear:
            cSem = 0
            cYear = 0
            aYear = " 100"
            aSem = " with 0 completed semesters"
        else:
            aSem = cSem - 1
            if aSem == 2:
                aSem = "2nd Semester"
            else:
                aSem = "1st Semester"
            aYear = str(cYear) + "00"
        if cSem == 3:
            cYear += 1
            cSem = 1
        test1 = Grade()
        for i in range(1, cYear + 1):
            sem = dict()
            sem2 = dict()

            #test1.cgl = []

            for j in range(1, 3):
                if cSem == j and cYear == i:
                    break
                cgl = []
                # print("year=", i, "sem", j)

                test1.userGrades["year" + str(i)] = sem
                test1.creditHours["year" + str(i)] = sem2

                cct = 0
                numCourses = request.form.get("numCourses" + str(i) + str(j))
                try:
                    numCourses = int(numCourses)
                except:
                    pass
                    # render apology
                count = 1
                while count < numCourses + 1:
                    grade = request.form.get("course" + str(i) + str(j) + str(count))

                    creditHour = request.form.get(
                        "chcourse" + str(i) + str(j) + str(count))
                    # print(creditHour)
                    try:
                        creditHour = int(creditHour)
                    except:
                        #render apology
                        pass
                    if grade in test1.gpt[1].keys() and creditHour in test1.gpt.keys():
                        if grade in ["E", "F"]:
                            try:
                                courseid = "resitcourse" + str(i) + str(j) + str(count)
                                # print(courseid)
                                resitgrade = request.form.getlist(courseid)
                                # print(resitgrade)
                                for b in range(len(resitgrade)):
                                    if resitgrade[b] in test1.gpt[1].keys():
                                        # print("imam =" + resitgrade[b])
                                        cgl.append(
                                        test1.gpt[creditHour][resitgrade[b]])
                                        cct += creditHour

                            except:
                                print('firsterror')
                                pass
                        # print("We move and we move")
                        cgl.append(test1.gpt[creditHour][grade])
                        cct += creditHour
                    count += 1
                test1.creditHours["year" + str(i)]["sem"+ str(j)] = cct
                test1.userGrades["year" + str(i)]["sem"+str(j)] = cgl



        userGrades1 = test1.userGrades
        print(userGrades1)
        # print(test1.creditHours)
        for years in userGrades1:
            # print(years)
            test1.calculateGPA(years)

        test1.calculateCGPA()
        for c in test1.allClass:
            test1.classCalc(c)

        for c in test1.toGetClass:
            # print(c)
            test1.calcGradeToGetClass(test1.toGetClass[c], c)

        myvals = {}
        myvals["userGPA"] = test1.userGPA
        myvals["toGetClass"] = test1.toGetClass
        myvals["remainingGPA"] = test1.remainingGPA
        myvals["actualCGPA"] = test1.actualCGPA
        myvals["maxCGPA"] = test1.maxCGPA
        myvals["lostGPA"] = test1.lostGPA
        myvals["cYear"] = aYear
        myvals["cSem"] = aSem
        # print("userGPA=", test1.userGPA)
        # print("userCGPA=", test1.userCGPA)
        # print("userCurrentCGPA=", test1.userCurrentCGPA)
        # print(myvals)
        letters = string.ascii_lowercase
        letters += string.ascii_uppercase
        letters += "1234567489!@#$%^&*()_+{}<>?/.,"
        # try:
        user = session.get("user_id")
        if user == None:
            username = "".join(random.choice(letters) for i in range(15))
            db.execute("INSERT INTO users(currentfgpa, username) VALUES(?, ?)", test1.actualCGPA, username)
        else:
            username = db.execute("SELECT * FROM users WHERE id = ?", user)
            username = username[0]["username"]
            # print("username= ", username)
            db.execute("UPDATE users SET (currentfgpa) = ? WHERE username = ?", test1.actualCGPA, username)
        rows = db.execute("SELECT * FROM users  WHERE  username = ? ", username)
        session["user_id"] = rows[0]["id"]

        for c in test1.allClass:
            if test1.uncompletedGPA[c] == None:
                db.execute("INSERT INTO ? (user_id, GPA, CGPA) VALUES(?, ?, ?)", c, session["user_id"],  "N/A", "N/A")
            else:
                for year in test1.uncompletedGPA[c]:
                    for val in test1.uncompletedGPA[c][year]:
                        print(test1.uncompletedGPA)
                        print("table= ", c)
                        db.execute("INSERT INTO ? (user_id, year, sem, GPA, CGPA) VALUES(?, ?, ?, ?, ?)", c, session["user_id"], year, val, test1.uncompletedGPA[c][year][val], test1.uncompletedFGPA[c][year][val])
        # connection.commit()

        return render_template("results.html", myvals = myvals)



    #    return render_template
    # (results.html)

# @app.route("/grade-predictor", methods=["GET", "POST"])
# def gradepredictor():
#     if request.method == "POST":

@app.route("/gpa-and-grade-predictor-results", methods=["GET", "POST"])
def gpaandgradepredictorresults():
    if request.method== "POST":
        filledform = request.form.get("filledform")
        if filledform == "No":
            user = session.get("user_id")
            desiredclass = request.form.get("desired-class")
            if desiredclass == "fclass":
                classname = "First Class"
            if desiredclass == "suclass":
                classname = "Second Class (Upper Division)"
            if desiredclass == "slclass":
                classname = "Second Class (Lower Division)"
            if desiredclass == "tclass":
                classname = "Third Class"
            if desiredclass == "pclass":
                classname = "Pass"
            if user == None:
                return redirect("/")
            rows = db.execute("SELECT * FROM ? WHERE user_id = ?",desiredclass, user)
            if len(rows) < 1:
                # error
                return redirect("/")
            if rows[0]["GPA"] == "N/A":
                uncompletedGPA = "N/A"
            else:
                uncompletedGPA = {}
                for i in range(len(rows)):
                    sem = dict()

                    uncompletedGPA.get(rows[i]["year"])
                    if uncompletedGPA.get(rows[i]["year"]) == None:
                        uncompletedGPA[rows[i]["year"]] = sem
                    # print("mannbvxssf= ", uncompletedGPA)
                    uncompletedGPA[rows[i]["year"]][rows[i]["sem"]] = rows[i]["GPA"]
            # print(uncompletedGPA)
            # if uncompletedGPA == "N/A":
            #     return render_template
            return render_template("gpapage.html", uncompletedGPA = uncompletedGPA, classname = classname)
    if request.method == "GET":
        user = session.get("user_id")
        if user != None:
            form = {"filledform": "No", "desired-class": "fclass"}
            return redirect(url_for('gradepredictorresults', form = form, code=307))

@app.route("/grade-predictor", methods=["GET", "POST"])
def gradepredictor():
    if request.method == "GET":
        return render_template("gradepredict.html")
    if request.method == "POST":
        GPA = request.form.get("GPA")
        # print("GPA=", GPA)
        try:
            GPA = float(GPA)
        except:
            #print error
            pass
        coursecount = request.form.get("coursecount")
        try:
            coursecount = int(coursecount)
        except:
            #print error
            pass
        threech = request.form.get("threech")
        try:
            threech = int(threech)
        except:
            #error
            pass
        twoch = request.form.get("twoch")
        try:
            twoch = int(twoch)
        except:
            #error
            pass
        onech = request.form.get("onech")
        try:
            onech = int(onech)
        except:
            #error
            pass
        if onech+twoch+threech == coursecount and GPA <= 4.0:
            test2 = predictGrade()
            test2.numCourse = coursecount
            test2.GPA = GPA
            # test2 = predictGrade()
            test2.addCredithour(threech, twoch, onech)

            # print("totalch = ", test2.totalch)
            test2.predictOne()
            test2.predictTwo()
            test2.predictThree()
            results = test2.predictedgradesletters
            gpasum = test2.gpasum
            chcourse = test2.chcourse
            return render_template("predictgradesresults.html", results = results, chcourse = chcourse, gpasum=gpasum)

