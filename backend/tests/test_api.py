import os
import re
import unittest


os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["SECRET_KEY"] = "test-secret"
os.environ["ENVIRONMENT"] = "development"
os.environ["SESSION_COOKIE_SECURE"] = "false"
os.environ["ADMIN_USERNAME"] = "admin"
os.environ["ADMIN_PASSWORD"] = "test-password"
os.environ["ADMIN_PASSWORD_HASH"] = ""

from app import create_app  # noqa: E402
from app.extensions import db  # noqa: E402


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
            db.engine.dispose()
        self.app = None

    def test_health(self):
        response = self.client.get("/api/v1/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "ok")

    def test_home_renders_public_landing(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("El mundo físico, conectado nodo por nodo.", response.get_data(as_text=True))

    def test_admin_can_create_node_and_node_can_send_reading(self):
        login_page = self.client.get("/admin/login").get_data(as_text=True)
        csrf_token = re.search(r'name="csrf_token" value="([^"]+)"', login_page).group(1)
        response = self.client.post(
            "/admin/login",
            data={"username": "admin", "password": "test-password", "csrf_token": csrf_token},
        )
        self.assertEqual(response.status_code, 302)
        response = self.client.get(response.location)
        self.assertEqual(response.status_code, 200)
        dashboard_csrf = re.search(r'name="csrf_token" value="([^"]+)"', response.get_data(as_text=True)).group(1)

        response = self.client.post(
            "/admin/nodes/new",
            data={"node_id": "RA-TEST-001", "name": "Test node", "csrf_token": dashboard_csrf},
        )
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        marker = "rax_"
        start = body.index(marker)
        api_key = body[start:body.index("</code>", start)]

        response = self.client.post(
            "/api/v1/readings",
            headers={"Authorization": f"Bearer {api_key}"},
            json={"temperature": 23.5, "humidity": 55.0, "firmware_version": "0.1.0"},
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json["node_id"], "RA-TEST-001")

        response = self.client.post(
            "/api/v1/readings",
            headers={"Authorization": "Bearer invalid"},
            json={"temperature": 23.5},
        )
        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()
