from xml.dom import ValidationErr

from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from flask_jwt_extended import jwt_required
from app.models.department import Department
from app.repositories.department_repo import DepartmentRepository
from app.utils.responses import success_response, AppException
from app.dtos.department_dto import DepartmentCreateRequest

department_bp = Blueprint('department', __name__, url_prefix='/departments')


@department_bp.route("/", methods=["GET"])
@jwt_required()
def get_departments():
    departments = DepartmentRepository.get_all()
    return success_response(departments, "All departments")

@department_bp.route("/<int:department_id>", methods=["GET"])
@jwt_required()
def get_department(department_id):
    department = DepartmentRepository.get_by_id(department_id)
    return success_response(department, "Department details")

@department_bp.route("/add", methods=["POST"])
@jwt_required()
def add_department():
    try:
        dto = DepartmentCreateRequest.model_validate(request.get_json())
        DepartmentRepository.add(dto['name'], dto['description'])
        return success_response(None, "Department added", 201)
    except ValidationError as e:
        raise AppException(messages="Validation Error",payload=e.errors(),
            status_code=422)


@department_bp.route("/<int:department_id>", methods=["DELETE"])
@jwt_required()
def delete_department(department_id):
    DepartmentRepository.soft_delete(department_id)
    return success_response(None, "Department deleted")