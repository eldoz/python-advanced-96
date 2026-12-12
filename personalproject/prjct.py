class DigitalSchool:
    def __init__(self, name, city, state, courses):
        self.__name = name
        self.__city = city
        self.__state = state
        self.__courses = courses

 

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def city(self):
        return self.__city

    @city.setter
    def city(self, city):
        self.__city = city

    @property
    def state(self):
        return self.__state

    @state.setter
    def state(self, state):
        self.__state = state

    @property
    def courses(self):
        return self.__courses

    @courses.setter
    def courses(self, courses):
        self.__courses = courses

    

    def show_school_info(self):
        return {
            "Name": self.__name,
            "City": self.__city,
            "State": self.__state,
            "Courses": self.__courses
        }

    def organize_hackathon(self):
        print("The school is organizing a hackathon.")



class DS_Prishtina(DigitalSchool):

    def __init__(self, name, city, state, courses, student_number):
        super().__init__(name, city, state, courses)
        self.__student_number = student_number

   

    @property
    def student_number(self):
        return self.__student_number

    @student_number.setter
    def student_number(self, student_number):
        self.__student_number = student_number



    def SCF(self):
        print("DS_Prishtina is organizing Spring Code Fest (SCF)!")



    def organize_hackathon(self):
        print("DS_Prishtina is organizing an exciting hackathon for its students!")




ds_prishtina = DS_Prishtina(
    "Shkolla Digjitale",
    "Prishtine",
    "Kosove",
    ["Python", "Web Development", "Graphic Design"],
    500
)


print(ds_prishtina.show_school_info())


ds_prishtina.SCF()


ds_prishtina.organize_hackathon()


print(f"The number of students in DS_Prishtina is {ds_prishtina.student_number}")