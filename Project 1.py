name = "Qureshi Mohammed Owais"
dob = "32-jul-2003"
qualification = "BCA (Computer Science)"   #string

age = 22                                
                                            #int

height = 5.5
weight = 60.30                              # float


is_student = True
is_working = False                      #boolean

skills = ["Excel","Python","Power Bi","HTML"]
hobbie = ["Learning"]       

skills.append("Tablue")
skills.insert(3,"SQL")
skills.remove("HTML")
print(skills)
print (hobbie)

print ("Lenght of skills:", len(skills))
print ("count of power bi:", skills.count("Power Bi"))
print ("Index of python:", skills.index("Python"))          #list       


                                                             
education = ("Bca","Data Analytics")                  # tupple

language = {"Hindi","Marathi","Urdu"}  

language.add("English")
language.update(["Punjabi","Arbic"])
print("Number of language:", len(language))                  # set



profile = {
    "Name":name,
    "Date of birth":dob,
    "Age": age,
    "Qualification": qualification,
    "Height": height,
    "Weight":  weight,
    "Student": is_student,
    "working" : is_working,
    "Skills": skills,
    "Hobbies": hobbie,
    "Education": education,
    "Language": language

}                                                        # dictionary

print ("Profile key:",profile.keys())
print ("Profile value:",profile.values())
print ("Profile items:",profile.items())                 # dictionary method

print ("Name in uppercase:",name.upper())
print ("Name in lowercase:",name.lower())    # string method

# diplay all profile details
print("\n======MY PROFILE DETAILS=======")

print ("Name:",name)
print ("Date of Birth:",dob)
print ("Age:",age)
print ("Qualification:",qualification)
print ("Height:",height,"Feet")
print ("Weight:",weight,"Kg")
print ("Student:",is_student)
print ("Working:",is_working)
print ("Skills:",skills)
print ("Hobbies:",hobbie)
print ("Education:",education)
print ("Language:",language)
# print ("Personal information:",profile)


# print data type

print ("\n====DATA TYPES=======")

print ("Type of Name:",type(name))
print("Type of Date of birth:",type(dob))
print("Type of Age ",type(age))
print("Type of Qualification:",type(qualification))
print("Type of Height",type(height))
print("Type of weight",type(weight))
print("Type of Skill",type(skills))
print("Type of Student",type(is_student))
print("Type of working",type(is_working))
print("Type of Hobbi:", type (hobbie))
print("Type of Education:",type(education))
print ("Type of Language:",type(language))
print ("Type of profile:", type(profile))