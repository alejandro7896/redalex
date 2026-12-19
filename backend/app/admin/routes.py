import secrets
from functools import wraps

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from sqlalchemy import func, select
from werkzeug.security import check_password_hash, generate_password_hash

from app.extensions import db
from app.models import Node, Reading


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def _csrf_token():
    token = session.get("csrf_token")
    if not token:
        token = secrets.token_urlsafe(32)
        session["csrf_token"] = token
    return token


@admin_bp.context_processor
def inject_csrf_token():
    return {"csrf_token": _csrf_token()}


@admin_bp.before_request
def protect_admin_forms():
    if request.method == "POST":
        expected = session.get("csrf_token")
        received = request.form.get("csrf_token", "")
        if not expected or not secrets.compare_digest(expected, received):
            return "Solicitud inválida (CSRF).", 400


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin_authenticated"):
            return redirect(url_for("admin.login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def _admin_password_matches(password):
    configured_hash = current_app.config.get("ADMIN_PASSWORD_HASH")
    if configured_hash:
        return check_password_hash(configured_hash, password)
    configured_password = current_app.config.get("ADMIN_PASSWORD")
    return bool(configured_password) and secrets.compare_digest(configured_password, password)


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if secrets.compare_digest(username, current_app.config["ADMIN_USERNAME"]) and _admin_password_matches(password):
            session.clear()
            session["admin_authenticated"] = True
            return redirect(request.args.get("next") or url_for("admin.dashboard"))
        flash("Credenciales inválidas.", "error")
    return render_template("admin/login.html")


@admin_bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))


@admin_bp.get("")
@admin_required
def dashboard():
    nodes = db.session.scalars(select(Node).order_by(Node.created_at.desc())).all()
    total_readings = db.session.scalar(select(func.count(Reading.id))) or 0
    recent_readings = db.session.scalars(
        select(Reading).order_by(Reading.received_at.desc()).limit(20)
    ).all()
    return render_template(
        "admin/dashboard.html",
        nodes=nodes,
        total_readings=total_readings,
        recent_readings=recent_readings,
    )


@admin_bp.route("/nodes/new", methods=["GET", "POST"])
@admin_required
def create_node():
    if request.method == "POST":
        node_id = request.form.get("node_id", "").strip()
        name = request.form.get("name", "").strip()
        if not node_id or not name or len(node_id) > 64 or len(name) > 120:
            flash("Node ID y nombre son obligatorios y tienen un tamaño máximo válido.", "error")
            return render_template("admin/new_node.html")
        if db.session.scalar(select(Node).where(Node.node_id == node_id)):
            flash("Ese Node ID ya existe.", "error")
            return render_template("admin/new_node.html")

        raw_key = "rax_" + secrets.token_urlsafe(32)
        node = Node(
            node_id=node_id,
            name=name,
            api_key_hash=generate_password_hash(raw_key),
            api_key_prefix=raw_key[:12],
        )
        db.session.add(node)
        db.session.commit()
        return render_template("admin/node_created.html", node=node, raw_key=raw_key)

    return render_template("admin/new_node.html")


@admin_bp.post("/nodes/<int:node_pk>/revoke")
@admin_required
def revoke_node(node_pk):
    node = db.get_or_404(Node, node_pk)
    node.active = False
    db.session.commit()
    flash(f"Nodo {node.node_id} revocado.", "success")
    return redirect(url_for("admin.dashboard"))
