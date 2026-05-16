from app.models.employee import Employee
from app.extensions import db
# Employee = > id, name, surname, password,
# salary, department, isactive
class EmployeeRepository:
    @staticmethod
    def get_all_active():
        try:
            employees =  Employee.query.filter_by(isactive=True).all()
            return [employees.to_dict() for employees in employees]
        except Exception as e:
            db.session.rollback()
            raise e

    @staticmethod
    def get_by_id(store_id):
        return Employee.query.filter_by(id=store_id, isactive=True).first()

    @staticmethod
    def add(name, surname, salary, department, password):
        try:
            employee = Employee(
                name=name,
                surname=surname,
                salary= salary,
                department=department,
                isactive=True
            )
            employee.set_password(password)

            db.session.add(employee)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            raise e
        return employee

    @staticmethod
    def update(employee, name, surname, salary, department, password):
        employee.name=name
        employee.surname=surname
        employee.salary=salary
        employee.department=department
        employee.set_password(password)

        db.session.commit()
        return employee

    @staticmethod
    def soft_delete(store):
        store.isactive = False
        db.session.commit()

