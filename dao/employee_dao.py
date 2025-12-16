from domain.employee_dto import EmployeeDTO

class EmployeeDAO:
    def __init__(self, connection):
        self.connection = connection

    # --- ЛАБА 4: CRUD та ЗВ'ЯЗКИ (НЕ ЗМІНЮВАЛОСЯ) ---
    
    def get_all(self):
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, salary, department_id FROM employee")
        rows = cursor.fetchall()
        cursor.close()
        return [EmployeeDTO(row[0], row[1], row[2], row[3]) for row in rows]

    def get_by_id(self, emp_id):
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, salary, department_id FROM employee WHERE id = %s", (emp_id,))
        row = cursor.fetchone()
        cursor.close()
        if row:
            return EmployeeDTO(row[0], row[1], row[2], row[3])
        return None

    def create(self, dto):
        cursor = self.connection.cursor()
        sql = "INSERT INTO employee (name, salary, department_id) VALUES (%s, %s, %s)"
        cursor.execute(sql, (dto.name, dto.salary, dto.department_id))
        self.connection.commit()
        last_id = cursor.lastrowid
        cursor.close()
        return last_id

    def update(self, dto):
        cursor = self.connection.cursor()
        sql = "UPDATE employee SET name=%s, salary=%s, department_id=%s WHERE id=%s"
        cursor.execute(sql, (dto.name, dto.salary, dto.department_id, dto.id))
        self.connection.commit()
        cursor.close()

    def delete(self, emp_id):
        cursor = self.connection.cursor()
        sql = "DELETE FROM employee WHERE id = %s"
        cursor.execute(sql, (emp_id,))
        self.connection.commit()
        cursor.close()

    def get_by_department(self, dept_id):
        cursor = self.connection.cursor()
        sql = "SELECT id, name, salary, department_id FROM employee WHERE department_id = %s"
        cursor.execute(sql, (dept_id,))
        rows = cursor.fetchall()
        cursor.close()
        return [EmployeeDTO(row[0], row[1], row[2], row[3]) for row in rows]

    def get_employees_with_projects(self):
        cursor = self.connection.cursor()
        sql = """
        SELECT e.name, p.name 
        FROM employee e
        JOIN employee_project ep ON e.id = ep.employee_id
        JOIN project p ON ep.project_id = p.id
        """
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        return [{"employee": row[0], "project": row[1]} for row in rows]
    
    # --- ЛАБА 5: ВИКЛИК ЗБЕРЕЖЕНИХ ПРОГРАМ (ДОДАНО/ОНОВЛЕНО) ---

    # 8. Виклик SP 2a: Вставка бонусу (з перевіркою тригера 1)
    def call_insert_bonus(self, emp_id, amount, date_str):
        cursor = self.connection.cursor()
        try:
            cursor.callproc('insert_bonus', (emp_id, amount, date_str))
            self.connection.commit()
            cursor.close()
            return True
        except Exception as e:
            self.connection.rollback()
            cursor.close()
            raise Exception(str(e))

    # 9. Виклик SP 2b: Зв'язок M:M за іменем
    def call_link_employee_project(self, employee_name, project_name):
        cursor = self.connection.cursor()
        try:
            cursor.callproc('link_employee_project', (employee_name, project_name))
            self.connection.commit()
            cursor.close()
            return True
        except Exception as e:
            self.connection.rollback()
            cursor.close()
            raise Exception(str(e))

    # 10. Виклик SP 2c: Пакетна вставка 10 стрічок (НОВЕ)
    def call_batch_insert_bonuses(self):
        cursor = self.connection.cursor()
        try:
            cursor.callproc('batch_insert_bonuses')
            self.connection.commit()
            cursor.close()
            return True
        except Exception as e:
            self.connection.rollback()
            cursor.close()
            raise Exception(str(e))

    # 11. Виклик SP 2e: Курсор: Динамічний розподіл (НОВЕ)
    def call_distribute_employees_cursor(self):
        cursor = self.connection.cursor()
        try:
            cursor.callproc('distribute_employees_cursor')
            self.connection.commit()
            cursor.close()
            return True
        except Exception as e:
            self.connection.rollback()
            cursor.close()
            raise Exception(str(e))