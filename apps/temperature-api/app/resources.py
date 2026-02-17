import random
from flask_smorest import Blueprint
from flask.views import MethodView
from marshmallow import Schema, fields
from flask import jsonify, request
from datetime import datetime, UTC


blp = Blueprint(
    "sensors",
    "sensors",
    url_prefix="/",
    description="Temperature API"
)


class QuerySchema(Schema):
    location = fields.String(
        required=False,
    )


@blp.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "ok",
        "message": "Temperature API is running"
    }), 200


class SensorsResource(MethodView):

    @blp.route("/temperature/", defaults={"sensor_id": None})
    @blp.route("/temperature/<int:sensor_id>")
    @blp.arguments(QuerySchema, location="query")
    @blp.response(200)
    def get(self, sensor_id):
        location = request.args.get("location")
        if not location and not sensor_id:
            return jsonify({
                "error": "Params weren't founded",
            }), 400

        rand_temp = round(random.uniform(-50, 50), 2)
        if not location and sensor_id:
            location = "Random"

        if location and not sensor_id:
            match location:
                case "Living Room":
                    sensor_id = 1
                case "Bedroom":
                    sensor_id = 2
                case "Kitchen":
                    sensor_id = 3
                case _:
                    sensor_id = 0

        return {
            "Value": rand_temp,
            "Unit": "°C",
            "Timestamp": datetime.now(UTC).isoformat(),
            "Location": location,
            "SensorId": sensor_id,
            "SensorType": "temperature",
            "Description": f"Temperature sensor in {location}",
        }
