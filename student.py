class Student:
    def __init__(self, id_student, full_name, score_gpa):
        self.id_student = id_student
        self.full_name = full_name
        self.score_gpa = score_gpa
    

    def __str__(self) -> str:
        return f"Mã SV: {self.id_student} | Họ tên: {self.full_name} | GPA: {self.score_gpa}"