from datetime import datetime, timedelta, timezone

from flask import Blueprint, render_template
from sqlalchemy import func, select

from app.extensions import db
from app.models import Node, Reading


public_bp = Blueprint("public", __name__)


@public_bp.get("/")
def home():
    nodes = db.session.scalars(select(Node).where(Node.active.is_(True))).all()
    total_readings = db.session.scalar(select(func.count(Reading.id))) or 0
    latest_reading = db.session.scalars(
        select(Reading).order_by(Reading.received_at.desc()).limit(1)
    ).first()

    online_cutoff = datetime.now(timezone.utc) - timedelta(minutes=15)
    online_nodes = 0
    for node in nodes:
        last_seen = node.last_seen_at
        if last_seen and last_seen.tzinfo is None:
            last_seen = last_seen.replace(tzinfo=timezone.utc)
        if last_seen and last_seen >= online_cutoff:
            online_nodes += 1

    if latest_reading:
        network_status = "online" if online_nodes else "standby"
    else:
        network_status = "experimental"

    return render_template(
        "home.html",
        active_nodes=len(nodes),
        online_nodes=online_nodes,
        total_readings=total_readings,
        latest_reading=latest_reading,
        network_status=network_status,
    )
