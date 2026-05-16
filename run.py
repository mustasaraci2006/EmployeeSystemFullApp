# from app import app
# create
# run
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)


"""
    Employee Man
    - Entity Employee => id, name, surname, password,
     salary, department, isactive
     
    - AUTH => login => name, password
    - CRUD => Create, Read, Update, Delete
    - CORS, Rate Limiting, Logger

    
    - New entity
    - Department => id, name, description
    - Repositories, routes 
    - Use auth and logger on routes and responses
    - 
"""