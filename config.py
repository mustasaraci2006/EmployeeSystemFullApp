
class Config:
    SQLALCHEMY_DATABASE_URI='mysql+pymysql://root:root@localhost:3306/emplsystem'
    SQLALCHEMY_TRACK_MODIFICATIONS=True

    # Origins for CORS
    ALLOWED_ORIGINS = [
        'http://localhost:3000',
        'http://localhost:5000',
        'http://localhost:5500',
        'https://tiranaict.github.io'
    ]

    RATELIMIT_DEFAULT = '200 per day;50 per hour'

    JWT_SECRET_KEY = 'cd54af8282a023205d52293dbbc8a61c613224846a8a7fae33077e724147f89c'


