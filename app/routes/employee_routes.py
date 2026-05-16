import requests
from flask import Blueprint, render_template, request, redirect, url_for, current_app
from flask_jwt_extended import jwt_required

from app.repositories.employee_repo import EmployeeRepository
from app.utils.responses import success_response, AppException

employee_bp = Blueprint('employee', __name__, url_prefix='/employees')
# http://localhost:5000/doctos/{....}

@employee_bp.route('/', methods=['GET'])
@jwt_required()
def get_employees():
    employees = EmployeeRepository.get_all_active()
    return success_response(employees, "All employees")

@employee_bp.route('/add', methods=['POST'])
@jwt_required()
def add_employee():
    current_app.logger.info("Adding Employee")
    data = request.get_json()
    EmployeeRepository.add(
        name=data['name'],
        surname=data['surname'],
        salary=data['salary'],
        department=data['department'],
        password=data['password']
    )
    current_app.logger.warning("Adding employee")
    current_app.logger.error("Adding employee")
    current_app.logger.critical("Adding employee")

    return success_response(None, "Employee added")


@employee_bp.route('/<int:id>', methods=['GET'])
def get_doctor(id):
    employee = EmployeeRepository.get_by_id(id)
    data = request.get_json()
    EmployeeRepository.update(
        employee,
        name=data['name'],
        surname=data['surname'],
        salary=data['salary'],
        department=data['department'],
        password=data['password']
    )
    return success_response(employee, "Doctor data")

@employee_bp.route('/<int:id>', methods=['Delete'])
def delete_doctor(id):
    employee = EmployeeRepository.get_by_id(id)
    if employee:
        EmployeeRepository.soft_delete(employee)
    return success_response(None, "Doctor deleted")



# pip install Flask requests
def getting_data_from_outside():
    url = "https://getdata.com"
    try:
        response = requests.get(url)
        response.raise_for_status() # Raises an HTTPError if the HTTP request
        # returned an unsuccessful status code
        return response.json()
    except requests.exceptions.RequestException as e:
        raise AppException(str(e))

def getting_data_from_outside_auth():
    url = "https://getdata.com"
    headers = {
        "Authorization": "Bearer <your_token>",
        "Content-Type": "application/json"
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status() # Raises an HTTPError if the HTTP request
        # returned an unsuccessful status code
        return response.json()
    except requests.exceptions.RequestException as e:
        raise AppException(str(e))




def post_data_to_outside_auth():
    url = "https://data.com/add/user"
    headers = {
        "Authorization": "Bearer <your_token>",
        "Content-Type": "application/json"
    }

    body = {
        "name": "John",
        "surname": "Doe",
        "email": ""
    }
    try:
        response = requests.post(
            url,
            headers=headers,
            json=body,
            timeout=5
        )
        response.raise_for_status() # Raises an HTTPError if the HTTP request
        # returned an unsuccessful status code
        return response.json()
    except requests.exceptions.RequestException as e:
        raise AppException(str(e))

