
from flask import jsonify

class AppException(Exception):
    def __init__(self, message, status_code=500, details=None):
        super().__init__()
        self.message = message
        self.status_code = status_code
        self.details = details or {}

    def to_dict(self):
        return {
            'error': {
                'message': self.message,
                'status_code': self.status_code,
                'details': self.details
            }
        }


def success_response(data, message, status_code=200):
    return {
        'data': data,
        'message': message,
        'statusCode': status_code
    }

def error_response(message, exception, status_code):
    return {
        'message': message,
        'exception': exception,
        'statusCode': status_code

    }
