def student_deatils(name,age,marks):
    result={
       f" name={name}"
       f" age={age}",
       f" marks={marks}"
    }
    return result

if __name__ == "__main__":
    name="guru"
    age=24
    marks=85
    print(student_deatils(name,age,marks))