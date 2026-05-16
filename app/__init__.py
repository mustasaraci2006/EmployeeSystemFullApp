from http.client import HTTPException

from flask import Flask, jsonify
from flask_cors import CORS

from app.utils.responses import AppException
from config import Config
from app.extensions import db, migrate, limiter, jwt
from app.utils.logger import setup_logger

def create_app():
    # app = Flask(__name__)
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(Config)

    CORS(app, origins=app.config['ALLOWED_ORIGINS'])

    setup_logger(app)

    db.init_app(app)
    migrate.init_app(app, db)

    limiter.init_app(app) # Limiter row init

    jwt.init_app(app) # JWT row init

    from app.models import employee
    from app.models import department


    from app.routes.employee_routes import employee_bp
    from app.routes.department_routes import department_bp
    from app.routes.auh_routes import auth_bp

    app.register_blueprint(employee_bp)
    app.register_blueprint(department_bp)
    app.register_blueprint(auth_bp)

    # Registering global exception handlers

    @app.errorhandler(AppException)
    def handle_app_exception(error):
        #Runtime excp
        response = jsonify(error.to_dict())
        response.status_code = error.status_code
        return response

    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        # 404, 405
        response = jsonify({
            'error': {
                'message': error.description,
                'status_code': error.code
            }
        })
        response.status_code = error.code
        return response

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        app.logger.error(error)
        response = jsonify({
            'error': {
                'message': error.description,
                'status_code': error.code
            }
        })
        response.status_code = error.code
        return response

    #=======================

    return app