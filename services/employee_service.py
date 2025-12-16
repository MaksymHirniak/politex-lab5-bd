from dao.employee_dao import EmployeeDAO
from db_config import get_db_connection
from domain.employee_dto import EmployeeDTO

class EmployeeService:
    def __init__(self):
        self.dao = EmployeeDAO(get_db_connection())

    # --- ЛАБА 4: CRUD та ЗВ'ЯЗКИ (НЕ ЗМІНЮВАЛОСЯ) ---
    
    def get_all_employees(self):
        employees = self.dao.get_all()
        return [emp.to_dict() for emp in employees]

    def get_employee_by_id(self, emp_id):
        employee = self.dao.get_by_id(emp_id)
        if employee:
            return employee.to_dict()
        return None

    def create_employee(self, data):
        new_emp = EmployeeDTO(
            id=None,
            name=data.get('name'),
            salary=data.get('salary'),
            department_id=data.get('department_id')
        )
        return self.dao.create(new_emp)

    def update_employee(self, emp_id, data):
        updated_emp = EmployeeDTO(
            id=emp_id,
            name=data.get('name'),
            salary=data.get('salary'),
            department_id=data.get('department_id')
        )
        self.dao.update(updated_emp)

    def delete_employee(self, emp_id):
        self.dao.delete(emp_id)

    def get_employees_by_department(self, dept_id):
        employees = self.dao.get_by_department(dept_id)
        return [emp.to_dict() for emp in employees]

    def get_employees_with_projects(self):
        return self.dao.get_employees_with_projects()
    
    # --- ЛАБА 5: ВИКЛИК ПРОЦЕДУР (ДОДАНО/ОНОВЛЕНО) ---

    def insert_new_bonus(self, data):
        return self.dao.call_insert_bonus(
            data.get('employee_id'),
            data.get('bonus_amount'),
            data.get('payment_date')
        )

    def link_employee_to_project(self, data):
        return self.dao.call_link_employee_project(
            data.get('employee_name'),
            data.get('project_name')
        )

    # Виклик процедури пакетної вставки (2c) (НОВЕ)
    def batch_insert_data(self):
        return self.dao.call_batch_insert_bonuses()

    # Виклик процедури з курсором (2e) (НОВЕ)
    def distribute_data_with_cursor(self):
        return self.dao.call_distribute_employees_cursor()