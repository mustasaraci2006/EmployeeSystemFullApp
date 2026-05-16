from app.extensions import db
from werkzeug.security import generate_password_hash, check_password_hash
#
# - Entity
# Employee = > id, name, surname, password,
# salary, department, isactive
#

class Employee(db.Model):
    __tablename__ = 'employees'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    password_hash = db.Column(db.String(500), nullable=False)
    # Udhetim 1 rruge => vtm vajtje  ===> 1234@2026md => fbehr254325j325j2nfdjvb
    surname = db.Column(db.String(100), nullable=False)
    salary = db.Column(db.Float, nullable=False)
    department = db.Column(db.String(100), nullable=False)
    isactive = db.Column(db.Boolean, nullable=False, default=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'surname': self.surname,
            'salary': self.salary,
            'department': self.department,
            'isactive': self.isactive
        }