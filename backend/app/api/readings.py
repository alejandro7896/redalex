import math
from datetime import datetime, timezone

from flask import Blueprint, jsonify, request
from sqlalchemy import select
from werkzeug.security import check_password_hash

from app.extensions import db
from app.models import Node, Reading, utcnow


readings_bp = Blueprint("readings", __name__)


def _api_key_from_request():
    authorization = request.headers.get("Authorization", "")
    if authorization.lower().startswith("bearer "):
        return authorization[7:].strip()
    return request.headers.get("X-API-Key", "").strip()


def _authenticated_node():
    api_key = _api_key_from_request()
    if not api_key:
        return None
    prefix = api_key[:12]
    candidates = db.session.scalars(
        select(Node).where(Node.active.is_(True), Node.api_key_prefix == prefix)
    )
    for node in candidates:
        if check_password_hash(node.api_key_hash, api_key):
            return node
    return None


def _parse_measured_at(value):
    if value is None:
        return utcnow()
    if not isinstance(value, str):
        raise ValueError("measured_at must be an ISO-8601 string")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _number(payload, key):
    value = payload.get(key)
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{key} must be a finite number")
    return float(value)


@readings_bp.route("/readings", methods=["POST"])
def create_reading():
    node = _authenticated_node()
    if node is None:
        return jsonify({"error": "invalid or missing API key"}), 401

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "request body must be a JSON object"}), 400

    try:
        values = {
            "temperature": _number(payload, "temperature"),
            "humidity": _number(payload, "humidity"),
            "pressure": _number(payload, "pressure"),
            "battery_voltage": _number(payload, "battery_voltage"),
            "measured_at": _parse_measured_at(payload.get("measured_at")),
        }
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    if all(values[key] is None for key in ("temperature", "humidity", "pressure", "battery_voltage")):
        return jsonify({"error": "at least one measurement is required"}), 400

    firmware_version = payload.get("firmware_version")
    if firmware_version is not None and not isinstance(firmware_version, str):
        return jsonify({"error": "firmware_version must be a string"}), 400

    reading = Reading(
        node=node,
        measured_at=values["measured_at"],
        received_at=utcnow(),
        temperature=values["temperature"],
        humidity=values["humidity"],
        pressure=values["pressure"],
        battery_voltage=values["battery_voltage"],
        firmware_version=firmware_version,
    )
    node.last_seen_at = reading.received_at
    db.session.add(reading)
    db.session.commit()

    return jsonify({
        "id": reading.id,
        "node_id": node.node_id,
        "received_at": reading.received_at.isoformat(),
    }), 201
