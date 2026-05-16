from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import create_access_token
from app.models.employee import Employee
from app.extensions import limiter
from app.repositories.employee_repo import EmployeeRepository

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['POST'])
@limiter.limit("5 per minute")  # Limit login attempts to 5 per minute
def login():
    data = request.get_json()
    name = data.get('name')
    password = data.get('password')

    employee = Employee.query.filter_by(name=name, isactive=True).first()
    additional_claims = {
        "role": "employee",
        "employee_id": employee.id
    }
    if employee and employee.check_password(password):
        access_token = create_access_token(identity=str(employee.id),
                                           additional_claims=additional_claims)
        current_app.logger.info(f"Successful login for {name} {employee.surname}")
        return jsonify(access_token=access_token), 200
    else:
        current_app.logger.warning(f"Failed login attempt for {name}")
        return jsonify({"message": "Invalid credentials"}), 401


@auth_bp.route('/seed', methods=['GET'])
def seed():
    EmployeeRepository.add("demo", "demo", 1000, "IT", "demo")

    return jsonify({"message": "Seed data added successfully"}), 200