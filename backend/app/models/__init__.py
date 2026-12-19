from datetime import datetime, timezone

from app.extensions import db


def utcnow():
    return datetime.now(timezone.utc)


class Node(db.Model):
    __tablename__ = "nodes"

    id = db.Column(db.Integer, primary_key=True)
    node_id = db.Column(db.String(64), unique=True, nullable=False, index=True)
    name = db.Column(db.String(120), nullable=False)
    api_key_hash = db.Column(db.String(255), nullable=False)
    api_key_prefix = db.Column(db.String(16), nullable=False)
    active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utcnow)
    last_seen_at = db.Column(db.DateTime(timezone=True))

    readings = db.relationship(
        "Reading",
        back_populates="node",
        cascade="all, delete-orphan",
    )


class Reading(db.Model):
    __tablename__ = "readings"

    id = db.Column(db.Integer, primary_key=True)
    node_id = db.Column(db.Integer, db.ForeignKey("nodes.id"), nullable=False, index=True)
    measured_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utcnow, index=True)
    received_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utcnow)
    temperature = db.Column(db.Float)
    humidity = db.Column(db.Float)
    pressure = db.Column(db.Float)
    battery_voltage = db.Column(db.Float)
    firmware_version = db.Column(db.String(64))

    node = db.relationship("Node", back_populates="readings")
