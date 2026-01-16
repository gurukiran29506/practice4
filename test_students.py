from student import student_deatils

def test_student_deatils():
    name = "guru"
    age = 24
    marks = 85
    expected_result = {
        " name=guru age=24",
        " marks=85"
    }
    assert student_deatils(name, age, marks) == expected_result