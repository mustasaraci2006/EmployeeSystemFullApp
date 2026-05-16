from app.models.department import Department
from app.extensions import db

class DepartmentRepository:
    @staticmethod
    def get_all():
        departments = Department.query.filter_by(isActive=True).all()
        return [departments.to_dict() for departments in departments]

    @staticmethod
    def get_by_id(department_id):
       department= Department.query.filter_by(id=department_id, isactive=True).first()
       return department.to_dict()

    @staticmethod
    def add(name, description):
        department = Department(
            name=name,
            description=description
        )
        db.session.add(department)
        db.session.commit()

    @staticmethod
    def update(department, name, description):
        department.name=name
        department.description=description
        db.session.commit()

    @staticmethod
    def soft_delete(department_id):
        department=Department.query.filter_by(id=department_id).first()
        department.isactive = False
        db.session.commit()

