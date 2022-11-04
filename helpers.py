# -*- coding: utf-8 -*-
"""
Created on Mon Jan  3 19:31:19 2022

@author: gyabe
"""
import random


class Grade(object):
    """
    A class that calculates the GPA, CGPA and FGPA with the help of its methods,\
    if given the required grades.
    """

    def __init__(self):

        # Grades and their respective Grade point for their respective credit hours
        # NB: self.gpt is constant dictionary that doesnt change
        self.gpt = {
            3: {"A": 12, "B+": 10.5, "B": 9,
                "C+": 7.5, "C": 6, "D+": 4.5, "D": 3,
                "E": 1.5, "F": 0
                }, 2: {
                "A": 8.0, "B+": 7.0, "B": 6.0,
                "C+": 5.0, "C": 4.0, "D+": 3.0,
                "D": 2.0, "E": 1.0, "F": 0.0
            }, 1: {
                "A": 4.0, "B+": 3.5, "B": 3.0,
                "C+": 2.5, "C": 2.0, "D+": 1.5,
                "D": 1.0, "E": 0.5, "F": 0.0
            }}

        # Dictionary that contains sub ddictionaries within which grade points for their respective sems is saved in a list
        self.userGrades = {}

        # Dictionary that contains the required FGPA to get a specific class
        self.allClass = {
            "fclass": 3.6,
            "suclass": 3.0,
            "slclass": 2.0,
            "tclass": 1.50,
            "pclass": 1.00
        }

        # Dictionary that holds the minimum FGPA that a student must get in order to get a specific class
        self.toGetClass = {}
        dict1 = dict()
        dict2 = dict()
        dict3 = dict()
        dict4 = dict()
        dict5 = dict()

        # Holds minimum GPA a student must get in a particular sem in order to achieve a specific class.
        self.uncompletedGPA = {"fclass": dict1, "suclass": dict2,
                               "slclass": dict3, "tclass": dict4, "pclass": dict5}
        dict1 = dict()
        dict2 = dict()
        dict3 = dict()
        dict4 = dict()
        dict5 = dict()

        # Holds minimum FGPA a student must get in a particular sem in order to achieve a specific class.
        self.uncompletedFGPA = {"fclass": dict1, "suclass": dict2,
                                "slclass": dict3, "tclass": dict4, "pclass": dict5}

        # Holds the total value of FGPA a student has lost
        self.lostGPA = 0

        # Holds the total value of FGPA a student has remaining before completion
        self.remainingGPA = 0

        # Dictionary of the sum of credit hour of all courses taken by a student within a particular sem and record it under
        # a sub dictionary with the key of that sems name
        self.creditHours = {}

        # Constant dictionary that contains maximum FGPA a student can attain within a particular sem
        self.maxGPA = {
            'year1': {'sem1': 0.3333333333333333, 'sem2': 0.3333333333333333},
            'year2': {'sem1': 0.3333333333333333, 'sem2': 0.3333333333333333},
            'year3': {'sem1': 0.6666666666666666, 'sem2': 0.6666666666666666},
            'year4': {'sem1': 0.6666666666666666, 'sem2': 0.6666666666666666}
        }
        #self.uncompletedFGPA = {}

        # Dictionary of a user's GPA for their respective individual sems
        self.userGPA = {}
        # Dictionary of a user's GPA for their respective individual sems converted to FGPA
        self.userCGPA = {}
        """
        commented because cant find functionality within code
        """
        # self.userCurrentCGPA = {}

    def getCurrentYear(self):
        """
        Gets current year(level) and sem of user
        But has no functionality within code if its a web app since this wiil be achieved through html and javascript
        Returns a dictionar of user's current year and semester
        """
        # Gets current level from user and also makes sure user is within level 100 to 400
        cYear = ""
        years = [100, 200, 300, 400]
        while not cYear in years:
            print("Type your current level. Eg: 100 for Level 100")
            cYear = input("Please what's your current level: ")
            if type(cYear) != int:
                try:
                    cYear = int(cYear)
                except:
                    pass
                    # print("Type your current level. Eg: 100 for Level 100")
                    # input("Please what's your current level: ")
        # Gets current sem from user and also makes sure user is within in either  1st or 2nd  Sem
        cSem = ""
        while cSem != 1 and cSem != 2:
            print("Please input 1 for first semester or 2 for second semester")
            cSem = input("Please what's your current semester: ")
            if type(cSem) != int:
                try:
                    cSem = int(cSem)
                except:
                    pass
                    # print("Please input 1 for first semester or 2 for second semester")
                    # cSem =input("Please what's your current semester: ")
        # I need to ask if exams have been taking for current semester
        currentYear = {"year": cYear//100, "sem": cSem}
        return currentYear

    def calculateGPA(self, year):
        """
        Calculates GPA and CGPA  of a student then append it to the gpa dictionary for that year
        """
        # year is a string eg. 'year1'
        sem = dict()
        sem2 = dict()
        self.userGPA[year] = sem
        self.userCGPA[year] = sem2
        for val in self.userGrades[year]:
            totalGPT = sum(self.userGrades[year][val])
            totalCH = self.creditHours[year][val]
            self.userGPA[year][val] = float(totalGPT) / totalCH

            self.userCGPA[year][val] = (
                self.userGPA[year][val] / 4) * self.maxGPA[year][val]

    def calculateCGPA(self):
        """
        Calculates FGPA of a student and adds  it to actualCGPA dictionary for that sem
        """
        self.maxCGPA = 0
        self.actualCGPA = 0
        for year in self.userCGPA:
            for val in self.userCGPA[year]:
                self.actualCGPA += self.userCGPA[year][val]
                self.maxCGPA += self.maxGPA[year][val]
        # print('Current CGPA = ', self.actualCGPA, "/", self.maxCGPA)
        self.lostGPA = self.maxCGPA - self.actualCGPA
        self.remainingGPA = 4.0 - self.maxCGPA

    def classCalc(self, fclass):
        """
        Determines grade a student must get in order to complete a specific class
        """

        # Calculates remaining FGPA a user needs to achieve a particular class
        self.toGetXclass = self.allClass[fclass] - self.actualCGPA
        # Checks if user can achieve the remaining required GPA before completion
        # sets toGetXclass to 10 if user can't get that class
        if self.toGetXclass > self.remainingGPA:
            self.toGetClass[fclass] = 10

        # Else adds the remaining GPA for the user to achieve such class to toGetXclass with
        # the name of the class as keyword
        else:
            self.toGetClass[fclass] = self.toGetXclass
        # print(sum(test1.userGrades["year1"][val]))

    def getGrades(self, year, cSem):
        """
        Get grades for all sems a student has completed
        But not important in the web app since it wil be done via javascript
        """
        self.year = year
        self.cSem = cSem
        for i in range(1, self.year+1):
            sem = dict()
            sem2 = dict()

            #self.cgl = []

            for j in range(1, 3):
                if self.cSem == j and self.year == i:
                    break
                self.cgl = []

                self.userGrades["year" + str(i)] = sem
                self.creditHours["year" + str(i)] = sem2

                cct = 0
                print("Level " + str(i) + "00 Sem " + str(j))
                numCourses = input(
                    "How many courses did you offer in this semester: ")
                while type(numCourses) != int:
                    try:
                        numCourses = int(numCourses)
                    except:
                        print("You inputted an invalid value")
                        print("Please enter a number between 1 and 10")
                        numCourses = input(
                            "How many courses did you offer this semester: ")
                print("Number of courses = ", numCourses)
                count = 1
                while count < numCourses+1:
                    a = str(count)

                    grade = input("Enter grade for course" + a + ": ").upper()
                    while grade not in self.gpt1:
                        print("Grade should be between A and F incl.")
                        grade = input(
                            "Enter grade for course" + a + ": ").upper()
                    creditHour = ""
                    while creditHour not in self.gpt.keys():
                        print("Please enter a number between 1 and 3 incl.")
                        creditHour = input(
                            "What's the credit hours for course" + a + " :")
                        try:
                            creditHour = int(creditHour)

                        except:
                            print("You inputted an invalid value")
                            print("Please enter a number between 1 and 3 incl.")

                    self.cgl.append(self.gpt[creditHour][grade])
                    cct += creditHour
                    count += 1
                self.userGrades["year" + str(i)]["sem"+str(j)] = self.cgl
                self.creditHours["year" + str(i)]["sem"+str(j)] = cct

                #self.userGrades["year" + str(i)] = self.cgl

        return self.userGrades

    def calcGradeToGetClass(self, totalfgpa, xclass):
        """
        Calculate gpa/fgpa a student must get in a sem to get a particular class

        Takes 2 parameters totalfgpa (total required FGPA required for a student to get a particular class) and
        xclass(A particular class that you want to predict required grades)
        """

        # Sets grade to all sems None for a particular class if user can't attain the required FGPA
        if totalfgpa == 10:
            self.uncompletedGPA[xclass] = None
            self.uncompletedFGPA[xclass] = None
            return 0

        # fraction or percentage of minimum grade user must get to acchieve targeted class
        minimumsem = totalfgpa / self.remainingGPA

        # totalfgpa  holds total remaining fgpa a student must get in order to complete with a particular class
        totalfgpa = totalfgpa

        # holds total remaining FGPA student can attain
        remainingGPA = self.remainingGPA

        # Calculates required FGP and CGPA for each sem in order to get a targeted class
        for key in self.maxGPA:
            # Checks if student have entered any grades for current year
            # If not, adds current year to uncompletedGPA/FGPA keys
            if not key in self.userGPA:
                sem = dict()
                sem2 = dict()
                self.uncompletedFGPA[xclass][key] = sem
                self.uncompletedGPA[xclass][key] = sem2
                for val in self.maxGPA[key]:
                    # print("x=", x, "y=", y)
                    # try:
                    #   if not val in self.userGPA[key].keys():
                    #       if not key in self.uncompletedGPA.keys():
                    #          sem2 = dict()
                    #         self.uncompletedGPA[key]= sem2
                    # Variable for the minimum percentage or fraction of a grade a  student must get
                    minimumsem = totalfgpa / remainingGPA

                    # mustget holds the FGPA a student must get in a particular semester
                    mustget = minimumsem * self.maxGPA[key][val]

                    # Tries to predict that students should get higher grades in Levele 100 and 200 since its
                    # Relatively less difficult as compared to higher levels
                    if key == ("year1" or key == "year2") and mustget < 0.30833333333333335 and xclass == "fclass":
                        # if key == "year1" or key == "year2" and mustget < 0.30833333333333335:
                        #mustget = 0.30833333333333335
                        mustget = 0.30833333333333335
                    # mustget = random.uniform(mustget, self.maxGPA[key][val])
                    if mustget + 0.0188888888 > self.maxGPA[key][val]:
                        highestgrade = self.maxGPA[key][val]
                    else:
                        highestgrade = mustget + 0.0188888888

                    # Chooses a random grade from a range for level 100 and level 200 only
                    mustget = random.uniform(mustget, highestgrade)

                    # Adds the required FGPA to uncompleted dictionary
                    self.uncompletedFGPA[xclass][key][val] = mustget

                    # Converts  required FGPA to GPA and adds it to that particular sems sub-dictionary in uncompletedGPA dictionary
                    mggpa = (mustget / self.maxGPA[key][val]) * 4.0
                    self.uncompletedGPA[xclass][key][val] = mggpa

                    # Updates total remaining fgpa a student must get in order to complete with a particular class
                    totalfgpa -= mustget
                    # Updates total remaining FGPA student can attain
                    remainingGPA -= self.maxGPA[key][val]
                    # except:
                    #   pass
            # Does same as above function but for years whom students has completed one of the sems already
            else:
                for val in self.maxGPA[key]:
                    # print("x=", x, "y=", y)
                    try:
                        if not val in self.userGPA[key].keys():
                            if not key in self.uncompletedFGPA[xclass].keys():
                                sem3 = dict()
                                sem4 = dict()
                                self.uncompletedFGPA[xclass][key] = sem3
                                self.uncompletedGPA[xclass][key] = sem4

                       # Variable for the minimum percentage or fraction of a grade a  student must get
                        minimumsem = totalfgpa / remainingGPA

                        # mustget holds the FGPA a student must get in a particular semester
                        mustget = minimumsem * self.maxGPA[key][val]
                        # print(mustget)

                        # Tries to predict that students should get higher grades in Levele 100 and 200 since its
                        # Relatively less difficult as compared to higher levels
                        if key == ("year1" or key == "year2") and mustget < 0.30833333333333335 and xclass == "fclass":
                            mustget = 0.30833333333333335
                        if mustget + 0.0188888888 > self.maxGPA[key][val]:
                            highestgrade = self.maxGPA[key][val]
                        else:
                            highestgrade = mustget + 0.0188888888

                        # Chooses a random grade from a range for level 100 and level 200 only
                        mustget = random.uniform(mustget, highestgrade)

                        # Adds the required FGPA to uncompleted dictionary
                        self.uncompletedFGPA[xclass][key][val] = mustget

                        # Converts  required FGPA to GPA and adds it to that particular sems sub-dictionary in uncompletedGPA dictionary
                        mggpa = (mustget / self.maxGPA[key][val]) * 4.0
                        self.uncompletedGPA[xclass][key][val] = mggpa

                        # Updates total remaining fgpa a student must get in order to complete with a particular class
                        totalfgpa -= mustget

                        # Updates total remaining FGPA student can attain
                        remainingGPA -= self.maxGPA[key][val]
                    except:
                        pass

# test1 = Grade()
# getCurrentYear1 = test1.getCurrentYear()
# print(getCurrentYear1)
# year = getCurrentYear1["year"]
# sem = getCurrentYear1["sem"]
# print(year)
# print(sem)
# userGrades1 = test1.getGrades(year, sem)
# print(userGrades1)
# print(test1.creditHours)
# for years in userGrades1:
#     print(years)
#     test1.calculateGPA(years)
# test1.calculateCGPA()
# for c in test1.allClass:
#     test1.classCalc(c)
# print(test1.userGPA)
# print(test1.toGetClass)
# print(test1.remainingGPA)
# print('Current CGPA = ', test1.actualCGPA, "/", test1.maxCGPA)
# print('You have lost ', test1.lostGPA, "out of total", test1.maxCGPA, "taken so far.")
# #2print(yo)
# # for years in userGrades1:


class predictGrade(object):
    """
    Predict grades a student must get to achieve a certain class with the help of functions
    """

    def __init__(self):
        # grade points for 3 credit hour courses
        self.gpt3 = [12.0,  10.5, 9.0, 7.5, 6.0, 4.5, 3.0]
        # grade points for 2 credit hour courses
        self.gpt2 = [8.0, 7.0, 6.0, 5.0, 4.0, 3.0, 2.0]
        # grade points for 1 credit hour courses
        self.gpt1 = [4.0, 3.5, 3.0, 2.5, 2.0, 1.5, 1.0]
        # all the grades a student can achieve with their respective credit hours
        self.gpt = {3: {12.0: "A", 10.5: "B+", 9.0: "B", 7.5: "C+", 6.0: "C", 4.5: "D+", 3.0: "D"}, 2: {8.0: "A", 7.0: "B+", 6.0: "B",
                                                                                                        5.0: "C+", 4.0: "C", 3.0: "D+", 2.0: "D"}, 1: {4.0: "A", 3.5: "B+", 3.0: "B", 2.5: "C+", 2.0: "C", 1.5: "D+", 1.0: "D"}}
        # list of the sum of each individual predicted grade algorithim
        self.gpasum = []
        # self.gpt = {
        #     3: {"A": 12, "B+": 10.5, "B": 9,
        #         "C+": 7.5, "C": 6, "D+": 4.5, "D": 3
        #         }, 2: {
        #         "A": 8.0, "B+": 7.0, "B": 6.0,
        #         "C+": 5.0, "C": 4.0, "D+": 3.0,
        #         "D": 2.0
        #     }, 1: {
        #         "A": 4.0, "B+": 3.5, "B": 3.0,
        #         "C+": 2.5, "C": 2.0, "D+": 1.5,
        #         "D": 1.0
        #     }}
        self.GPA = 0
        self.count = 1

        # self.course = {
        #         "course1" : 0,
        #         "course2" : 0,
        #         "course3" : 0,
        #         "course4" : 0,
        #         "course5" : 0,
        #         "course6" : 0,
        #         "course7" : 0,
        #         "course8" : 0,
        #         "course9" : 0,
        #         "course10" : 0,
        #         "course11" : 0
        #     }

        # Dictionary of credit hours of courses user will be doing for a sem
        self.chcourse = {
            "course1": 0,
            "course2": 0,
            "course3": 0,
            "course4": 0,
            "course5": 0,
            "course6": 0,
            "course7": 0,
            "course8": 0,
            "course9": 0,
            "course10": 0,
            "course11": 0
        }

        # Holds the numerical value grades all algorithms predicts
        self.predictedgrades = {
            1:  {
                "course1": 0,
                "course2": 0,
                "course3": 0,
                "course4": 0,
                "course5": 0,
                "course6": 0,
                "course7": 0,
                "course8": 0,
                "course9": 0,
                "course10": 0,
                "course11": 0
            },
            2: {
                "course1": 0,
                "course2": 0,
                "course3": 0,
                "course4": 0,
                "course5": 0,
                "course6": 0,
                "course7": 0,
                "course8": 0,
                "course9": 0,
                "course10": 0,
                "course11": 0
            },
            3: {
                "course1": 0,
                "course2": 0,
                "course3": 0,
                "course4": 0,
                "course5": 0,
                "course6": 0,
                "course7": 0,
                "course8": 0,
                "course9": 0,
                "course10": 0,
                "course11": 0
            }
        }

        # Holds the grades(letters) all algorithms predicts
        self.predictedgradesletters = {
            1:  {
                "course1": 0,
                "course2": 0,
                "course3": 0,
                "course4": 0,
                "course5": 0,
                "course6": 0,
                "course7": 0,
                "course8": 0,
                "course9": 0,
                "course10": 0,
                "course11": 0
            },
            2: {
                "course1": 0,
                "course2": 0,
                "course3": 0,
                "course4": 0,
                "course5": 0,
                "course6": 0,
                "course7": 0,
                "course8": 0,
                "course9": 0,
                "course10": 0,
                "course11": 0
            },
            3: {
                "course1": 0,
                "course2": 0,
                "course3": 0,
                "course4": 0,
                "course5": 0,
                "course6": 0,
                "course7": 0,
                "course8": 0,
                "course9": 0,
                "course10": 0,
                "course11": 0
            }
        }

        # Total number of courses user will be doing for a sem
        self.numCourse = 0
        # Sum of credit hours for a particular sem
        self.totalch = 0

    def addCredithour(self, thrch=0, twch=0, onech=0):
        """
        Function that takes 3 inputs (number of 3, 2, 1 credit hour courses user selected for a particular sem) and breaks the courses into individual ones and adds them to self.chcourse dictionary
        """
        # Number of 3 credit hour courses
        self.threech = thrch  # 1.5
        # Number of 2 credit hour courses
        self.twoch = twch  # 1
        # Number of 1 credit hour courses
        self.onech = onech  # 0.5
        # Total number of all courses for the sem
        self.totalcourses = self.threech + self.twoch + self.onech
        # Returns error if totalcourses is not equal self.numCourse
        if self.totalcourses != self.numCourse:
            return "error"
        # Sum of total credit hours for a particular sem
        self.totalch = (self.threech * 3) + (self.twoch * 2) + (self.onech * 1)

        # print(self.totalch)
        # maxpoints = (self.threech  * 12) + (self.twoch * 8) + (self.onech * 4)

        # Adds 3 credit hour courses to self.chcourse with their respective credit hours
        for i in range(1, self.threech + 1):
            self.chcourse["course" + str(i)] = 3
        # Keeps track of where 2 credit hour courses should end
        nextran = self.threech + self.twoch + 1
        # Adds 2 credit hour courses to self.chcourse with their respective credit hours
        for i in range(self.threech + 1, nextran):
            self.chcourse["course" + str(i)] = 2

        # Adds 1 credit hour courses to self.chcourse with their respective credit hours
        for i in range(nextran, self.numCourse + 1):
            self.chcourse["course" + str(i)] = 1
        # print("credithours =", self.chcourse)

    """ ranthree = random.choice(self.gpt[3])
    rantwo = random.choice(self.gpt[2])
    ranone = random.choice(self.gpt[1])
    for i in range(1, numCourse + 1):
        course["course" + str(i)] = rantqo
    """

    def convertGradesToLetters(self, predictedgrades, predictedgradesletters):
        """
        Converts numerical value of predicted grades to grade letters in self.predictedgradesletters for the specified predictedletters dictionary; eg 12.0 for a 3 credit hour course will be  converted to "A" and adds its GPA of predicted grades to self.sum
        """
        # Converts numerical value of predicted grades to grade letters in self.predictedgradesletters; eg 12.0 for a 3 credit hour course will be  converted to "A"
        for key in predictedgrades:
            if predictedgrades[key] == 0:
                break
            creditHour = self.chcourse[key]
            predictedgradesletters[key] = self.gpt[creditHour][predictedgrades[key]]
        # Calculates GPA of predicted grades
        gpasum1 = sum(
            predictedgrades.values()) / sum(self.chcourse.values())
        #print("sum1= ", gpasum1)
        # Adds GPA of predicted grades to self.sum
        self.gpasum.append(gpasum1)

    def predictOne(self):
        """
        First predict algorithm, saves all results with key 1 in self.predictedgrades and
        self.predictedgradesletters
        """
        # Runs a loop through all courses user will be doing for the sem and initialise there value in self.predictedgrades[1] to the numerical value for minimum pass grade based on their credit hour
        for i in range(1, self.numCourse + 1):
            if self.chcourse["course" + str(i)] == 3:
                self.predictedgrades[1]["course" + str(i)] = 3.0
            elif self.chcourse["course" + str(i)] == 2:
                self.predictedgrades[1]["course" + str(i)] = 2.0
            elif self.chcourse["course" + str(i)] == 1:
                self.predictedgrades[1]["course" + str(i)] = 1.0

        # Variable to hold the predicted grades GPA; initialise to 0
        check = 0
        # Keep running loop whiles check (pedicted grades GPA) is less than self.GPA (required GPA for the sem)
        while check < self.GPA:
            # Loop through all courses user will be doing for the sem
            for i in range(1, self.numCourse + 1):
                # Increase the numerical value of current course's grade to the numerical value of preceeding grade based on course's credit hours; eg D(3.0 for 3 credit hour) to D+(4.5 for 3 credit hour)
                if self.chcourse["course" + str(i)] == 3:
                    self.predictedgrades[1]["course" + str(i)] += 1.5
                elif self.chcourse["course" + str(i)] == 2:
                    self.predictedgrades[1]["course" + str(i)] += 1.0
                elif self.chcourse["course" + str(i)] == 1:
                    self.predictedgrades[1]["course" + str(i)] += 0.5
                # Sum of numerical value of all predicted grades
                tsum = sum(self.predictedgrades[1].values())
                # Divides tsum by total credit hours to get GPA for predicted grades
                check = tsum/self.totalch
                # Exit loop If predicted grades GPA equals required GPA
                if check == self.GPA or check > self.GPA:
                    break
        # print("predictone =", self.predictedgrades[1])

        """
        Improved code
        """
        # Calls function to covert numerical value of predicted grades to grade letters
        self.convertGradesToLetters(
            self.predictedgrades[1], self.predictedgradesletters[1])

        """
        Old code
        # Converts numerical value of predicted grades to grade letters in self.predictedgradesletters; eg 12.0 for a 3 credit hour course will be  converted to "A"
        for key in self.predictedgrades[1]:
            if self.predictedgrades[1][key] == 0:
                break
            creditHour = self.chcourse[key]
            self.predictedgradesletters[1][key] = self.gpt[creditHour][self.predictedgrades[1][key]]
        # Calculates GPA of predicted grades
        gpasum1 = sum(
            self.predictedgrades[1].values()) / sum(self.chcourse.values())
        #print("sum1= ", gpasum1)
        # Adds GPA of predicted grades to self.sum
        self.gpasum.append(gpasum1)
        """

    def predictTwo(self):
        # Generates random starting numerical value of grades for each credit hour
        ranthree = random.choice(self.gpt3)
        rantwo = random.choice(self.gpt2)
        ranone = random.choice(self.gpt1)
        # Runs a loop through all courses user will be doing for the sem and initialise there value in self.predictedgrades[1] to the randomly generated numerical value of grades based on their credit hour
        for i in range(1, self.numCourse + 1):
            if self.chcourse["course" + str(i)] == 3:
                self.predictedgrades[2]["course" + str(i)] = ranthree
            elif self.chcourse["course" + str(i)] == 2:
                self.predictedgrades[2]["course" + str(i)] = rantwo
            elif self.chcourse["course" + str(i)] == 1:
                self.predictedgrades[2]["course" + str(i)] = ranone
        # Variable to hold the predicted grades GPA; initialise to 0
        check = 0
        # Keep running loop whiles check (pedicted grades GPA) is less than self.GPA (required GPA for the sem)
        while check < self.GPA:
            # Variable used to exit loop when check equals required GPA
            flag = False
            # Loop through all courses user will be doing for the sem
            for i in range(1, self.numCourse + 1):
                # Keeps Increasing the numerical value of current course's grade to the numerical value of preceeding grade based on course's credit hours until maximum is reached(numerical value of 'A' based on credit hour);
                # eg D(3.0 for 3 credit hour) to D+(4.5 for 3 credit hour) till A(12.0 for 3 credit hours)
                if self.chcourse["course" + str(i)] == 3:
                    while self.predictedgrades[2]["course" + str(i)] < 12.0:

                        self.predictedgrades[2]["course" + str(i)] += 1.5
                        tsum = sum(self.predictedgrades[2].values())
                        check = tsum/self.totalch
                        # Set flag to true and exit loop If predicted grades GPA equals required GPA
                        if check == self.GPA or check > self.GPA:
                            flag = True
                            break
                elif self.chcourse["course" + str(i)] == 2:
                    while self.predictedgrades[2]["course" + str(i)] < 8.0:
                        self.predictedgrades[2]["course" + str(i)] += 1.0
                        tsum = sum(self.predictedgrades[2].values())
                        check = tsum/self.totalch
                        # Set flag to true and exit loop If predicted grades GPA equals required GPA
                        if check == self.GPA or check > self.GPA:
                            flag = True
                            break
                elif self.chcourse["course" + str(i)] == 1:
                    while self.predictedgrades[2]["course" + str(i)] < 4.0:
                        self.predictedgrades[2]["course" + str(i)] += 0.5
                        tsum = sum(self.predictedgrades[2].values())
                        check = tsum/self.totalch
                        # Set flag to true and exit loop If predicted grades GPA equals required GPA
                        if check == self.GPA or check > self.GPA:
                            flag = True
                            break
                # Exit for loop if flag is true
                if flag == True:
                    break
        # print("predicttwo", self.predictedgrades[2])

        """
        Improved code
        """
        # Calls function to covert numerical value of predicted grades to grade letters
        self.convertGradesToLetters(
            self.predictedgrades[2], self.predictedgradesletters[2])

        """
        # Old code
        for key in self.predictedgrades[2]:
            if self.predictedgrades[2][key] == 0:
                break
            creditHour = self.chcourse[key]
            self.predictedgradesletters[2][key] = self.gpt[creditHour][self.predictedgrades[2][key]]
        gpasum2 = sum(
            self.predictedgrades[2].values()) / sum(self.chcourse.values())
        # print("sum2= ", gpasum2)
        self.gpasum.append(gpasum2)
        """

    def predictThree(self):
        # Runs a loop through all courses user will be doing for the sem and initialise there value in self.predictedgrades[1] to a randomly generated numerical value of grade based on their credit hour
        for i in range(1, self.numCourse + 1):
            if self.chcourse["course" + str(i)] == 3:
                self.predictedgrades[3]["course" +
                                        str(i)] = random.choice(self.gpt3)
            if self.chcourse["course" + str(i)] == 2:
                self.predictedgrades[3]["course" +
                                        str(i)] = random.choice(self.gpt2)
            if self.chcourse["course" + str(i)] == 1:
                self.predictedgrades[3]["course" +
                                        str(i)] = random.choice(self.gpt1)

        # Variable to hold the predicted grades GPA; initialise to 0
        check = 0
        # Keep running loop whiles check (pedicted grades GPA) is less than self.GPA (required GPA for the sem)
        while check < self.GPA:
            # Variable used to exit loop when check equals required GPA
            flag = False
            # Loop through all courses user will be doing for the sem
            for i in range(1, self.numCourse + 1):
                # Keeps Increasing the numerical value of current course's grade to the numerical value of preceeding grade based on course's credit hours until maximum is reached(numerical value of 'A' based on credit hour);
                # eg D(3.0 for 3 credit hour) to D+(4.5 for 3 credit hour) till A(12.0 for 3 credit hours)

                if self.chcourse["course" + str(i)] == 3:
                    while self.predictedgrades[3]["course" + str(i)] < 12.0:
                        self.predictedgrades[3]["course" + str(i)] += 1.5
                        tsum = sum(self.predictedgrades[3].values())
                        check = tsum/self.totalch
                        # Set flag to true and exit loop If predicted grades GPA equals required GPA
                        if check == self.GPA or check > self.GPA:
                            flag = True
                            break
                elif self.chcourse["course" + str(i)] == 2:
                    while self.predictedgrades[3]["course" + str(i)] < 8.0:

                        self.predictedgrades[3]["course" + str(i)] += 1.0
                        tsum = sum(self.predictedgrades[3].values())
                        check = tsum/self.totalch
                        # Set flag to true and exit loop If predicted grades GPA equals required GPA
                        if check == self.GPA or check > self.GPA:
                            flag = True
                            break
                elif self.chcourse["course" + str(i)] == 1:
                    while self.predictedgrades[3]["course" + str(i)] < 4.0:
                        self.predictedgrades[3]["course" + str(i)] += 0.5
                        tsum = sum(self.predictedgrades[3].values())
                        check = tsum/self.totalch
                        # Set flag to true and exit loop If predicted grades GPA equals required GPA
                        if check == self.GPA or check > self.GPA:
                            flag = True
                            break
                # Exit for loop if flag is true
                if flag == True:
                    break
        # print("predictthree =", self.predictedgrades[3])

        """
        Improved code
        """
        # Calls function to covert numerical value of predicted grades to grade letters
        self.convertGradesToLetters(
            self.predictedgrades[3], self.predictedgradesletters[3])

        """
        #Oldcode

        for key in self.predictedgrades[3]:
            if self.predictedgrades[3][key] == 0:
                break
            creditHour = self.chcourse[key]
            self.predictedgradesletters[3][key] = self.gpt[creditHour][self.predictedgrades[3][key]]
        gpasum3 = sum(
            self.predictedgrades[3].values()) / sum(self.chcourse.values())
        #print("sum3= ", gpasum3)
        self.gpasum.append(gpasum3)
        """

# test2 = predictGrade()
# test2.addCredithour(6)

# print("totalch = ", test2.totalch)
# test2.predictOne()
# test2.predictTwo()
# test2.predictThree()
