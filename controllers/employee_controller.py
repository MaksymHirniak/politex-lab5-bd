from flask import Blueprint, request, jsonify
from services.employee_service import EmployeeService

employee_bp = Blueprint('employee_bp', __name__)
service = EmployeeService()

# --- ЛАБА 4: CRUD та ЗВ'ЯЗКИ (НЕ ЗМІНЮВАЛОСЯ) ---

@employee_bp.route('/employee', methods=['GET'])
def get_all():
    return jsonify(service.get_all_employees())

@employee_bp.route('/employee/<int:id>', methods=['GET'])
def get_one(id):
    employee = service.get_employee_by_id(id)
    if employee:
        return jsonify(employee)
    return jsonify({'message': 'Not found'}), 404

@employee_bp.route('/employee', methods=['POST'])
def create():
    data = request.json
    new_id = service.create_employee(data)
    return jsonify({'id': new_id, 'message': 'Created'}), 201

@employee_bp.route('/employee/<int:id>', methods=['PUT'])
def update(id):
    data = request.json
    service.update_employee(id, data)
    return jsonify({'message': 'Updated'})

@employee_bp.route('/employee/<int:id>', methods=['DELETE'])
def delete(id):
    service.delete_employee(id)
    return jsonify({'message': 'Deleted'})

@employee_bp.route('/employee/department/<int:dept_id>', methods=['GET'])
def get_by_dept(dept_id):
    return jsonify(service.get_employees_by_department(dept_id))

@employee_bp.route('/employee/projects', methods=['GET'])
def get_with_projects():
    return jsonify(service.get_employees_with_projects())


# --- ЛАБА 5: ВИКЛИК ЗБЕРЕЖЕНИХ ПРОГРАМ (ОНОВЛЕНО/ДОДАНО) ---

# POST-запит для вставки бонусу через SP (2.1)
@employee_bp.route('/sp/add_bonus', methods=['POST'])
def add_bonus_via_sp():
    data = request.json
    try:
        service.insert_new_bonus(data)
        return jsonify({'message': 'Bonus added via Stored Procedure'}), 201
    except Exception as e:
        error_msg = str(e).split(': ')[-1].strip().split(')')[0]
        return jsonify({'error': error_msg}), 400

# POST-запит для M:M зв'язку через SP (2.2)
@employee_bp.route('/sp/link_m2m', methods=['POST'])
def link_m2m_via_sp():
    data = request.json
    try:
        service.link_employee_to_project(data)
        return jsonify({'message': 'Employee linked to project via Stored Procedure'}), 201
    except Exception as e:
        error_msg = str(e).split(': ')[-1].strip().split(')')[0]
        return jsonify({'error': error_msg}), 400

# POST-запит для виклику пакетної вставки (2c) (НОВЕ)
@employee_bp.route('/sp/batch_insert', methods=['POST'])
def batch_insert_sp():
    try:
        service.batch_insert_data()
        return jsonify({'message': '10 rows inserted via Stored Procedure'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# POST-запит для виклику процедури з курсором (2e) (НОВЕ)
@employee_bp.route('/sp/cursor_distribute', methods=['POST'])
def cursor_distribute_sp():
    try:
        service.distribute_data_with_cursor()
        return jsonify({'message': 'Data distributed, 2 new tables created via Cursor SP'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500