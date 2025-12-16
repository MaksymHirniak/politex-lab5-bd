class EmployeeDTO:
    def __init__(self, id, name, salary, department_id):
        self.id = id
        self.name = name
        self.salary = salary
        self.department_id = department_id

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "salary": self.salary,
            "department_id": self.department_id
        }