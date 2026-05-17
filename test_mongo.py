from pymongo import MongoClient

# "mongodb://localhost:27017/" is a connection string. It specifies which database server we are connecting to
# In this case, we connect to the MongoDB server on our own computer (localhost) on port 27017 (the default port for MongoDB)
client = MongoClient("mongodb://localhost:27017/")
# Change "library" to match the name of your database
db = client["grades_db"]


from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
# Change "library" to match the name of your database
db = client["grades_db"]

courses = db.courses.find()
for course in courses:
    print(course["name"])

gradings = db.gradings.find()
for grading in gradings:
    print(grading["student_name"], grading["grade"])

from pymongo import MongoClient
from bson.objectid import ObjectId

client = MongoClient("mongodb://localhost:27017/")

db = client["grades_db"]

course = db["course"]
gradings = db["grading"]

print("Connected successfully!")


def add_course():
    name = input("Course name: ")
    teacher_name = input("Teacher name:")
    credits = int(input("Credits: "))
    year = int(input("Year: "))
    semester = input("Semester: ")

    topics = input("Topics seperated by commas: ").split(",")

    course = {
        "name": name,
        "teacher_name" : teacher_name,
        "credits": credits,
        "year": year,
        "semester": semester,
        "topics": topics,

    }

    courses.insert_one(course)
    
    print("Course added!")

def show_courses():
    for course in courses.find():
        print(course)
print("Course updated!")


def updates_courses():
    course_name = input("Course name to update: ")

    new_teacher = input("New teacher name: ")

    courses.update_one(
        {"name": course_name},
        {"$set": {"teacher_name": new_teacher}}
    )

print("Course updated!")

def delete_course():
    course_name = input("Course name to delete: ")

    courses.delete_one({"name": course_name})

    print("Course deleted!")

print("Course deleted!")

def add_grading():
    student_name = input("Student name: ")
    student_number = input("Student number")
    grade = int(input("Grade: "))
    comment = input("Comment: ")
    
    course_id = input("Course ID: ")

    grading = {
        "student_name": student_name,
        "student_number": student_number,
        "grade": grade,
        "comment": comment,
        "course_id": ObjectId(course_id)

    }

    grading.insert_one(grading)

    print("Grading added!")
print("Grading added!")

def main():
    while True:
        print("\n1 Add Course")
        print("2 Show Courses")
        print("3 Update Course")
        print("4 Delete Course")
        print("5 Add Grading")
        print("6 Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_course()

        elif choice == "2":
            show_courses()

        elif choice == "3":
            updates_courses()

        elif choice == "4":
            delete_course()

        elif choice == "5":
            add_grading()

        elif choice == "6":
            break
main()



