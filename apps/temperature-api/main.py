from flask import Flask
from app.settings import PORT, HOST
from flask_smorest import Api
from app.resources import blp as SensorsBlueprint


class Config:
    PORT = PORT
    DEBUG = True

    API_TITLE = "My API"
    API_VERSION = "v1"
    OPENAPI_VERSION = "3.0.3"
    OPENAPI_URL_PREFIX = "/"
    OPENAPI_SWAGGER_UI_PATH = "/swagger"
    OPENAPI_SWAGGER_UI_URL = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"


app = Flask(__name__)
app.config.from_object(Config)

api = Api(app)
api.register_blueprint(SensorsBlueprint)


if __name__ == "__main__":
    app.run(
        debug=True,
        port=PORT,
        host=HOST,
    )
