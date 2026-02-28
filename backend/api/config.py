class Config(object):
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'postgresql+psycopg2://myuser:mypassword@db:5432/sport_stats'
    SQLALCHEMY_TRACK_MODIFICATIONS = False