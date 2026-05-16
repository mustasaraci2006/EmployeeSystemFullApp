from app.extensions import db

class Department(db.Model):
    __tablename__ = 'departments'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(100), nullable=False)
    isactive = db.Column(db.Boolean, nullable=False, default=True)

def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'isactive': self.isactive
        }