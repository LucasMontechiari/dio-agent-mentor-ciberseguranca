import os
import secrets
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import app


class LoginSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.password = secrets.token_urlsafe(32)
        app.cadastrar_usuario("admin", cls.password)

    def test_accepts_correct_password(self):
        self.assertTrue(app.login("admin", self.password))

    def test_rejects_incorrect_password(self):
        self.assertFalse(app.login("admin", self.password + "-incorreta"))

    def test_rejects_unknown_user(self):
        self.assertFalse(app.login("nao-existe", secrets.token_urlsafe(32)))

    def test_rejects_sql_injection_attempt(self):
        self.assertFalse(app.login("' OR '1'='1' -- ", secrets.token_urlsafe(32)))

    def test_database_stores_salt_and_hash_not_plaintext_password(self):
        columns = {
            row[1] for row in app.cursor.execute("PRAGMA table_info(usuarios)")
        }
        self.assertTrue({"senha_salt", "senha_hash"}.issubset(columns))
        self.assertNotIn("senha", columns)

        salt, password_hash = app.cursor.execute(
            "SELECT senha_salt, senha_hash FROM usuarios WHERE usuario = ?",
            ("admin",),
        ).fetchone()
        self.assertEqual(len(salt), 16)
        self.assertEqual(len(password_hash), 32)
        self.assertNotEqual(password_hash, self.password.encode("utf-8"))

    def test_same_password_gets_a_different_random_salt(self):
        password = secrets.token_urlsafe(32)
        salt1, hash1 = app.criar_hash_senha(password)
        salt2, hash2 = app.criar_hash_senha(password)
        self.assertNotEqual(salt1, salt2)
        self.assertNotEqual(hash1, hash2)

    def test_no_user_is_seeded_on_import(self):
        code = (
            "import app; "
            "assert app.cursor.execute('SELECT COUNT(*) FROM usuarios')"
            ".fetchone()[0] == 0"
        )
        result = subprocess.run(
            [sys.executable, "-c", code],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_importing_module_does_not_run_demo(self):
        result = subprocess.run(
            [sys.executable, "-c", "import app"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")

    def test_demo_requires_password_from_environment(self):
        env = os.environ.copy()
        env.pop("DIO_ADMIN_PASSWORD", None)
        result = subprocess.run(
            [sys.executable, str(ROOT / "app.py")],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("Defina DIO_ADMIN_PASSWORD", result.stdout)
        self.assertNotIn("Login correto: True", result.stdout)

    def test_demo_uses_environment_password_without_printing_it(self):
        password = secrets.token_urlsafe(32)
        env = os.environ.copy()
        env["DIO_ADMIN_PASSWORD"] = password
        result = subprocess.run(
            [sys.executable, str(ROOT / "app.py")],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("Login correto: True", result.stdout)
        self.assertIn("Login errado: False", result.stdout)
        self.assertIn("Tentativa de injeção bloqueada: False", result.stdout)
        self.assertNotIn(password, result.stdout)
        self.assertNotIn(password, result.stderr)


if __name__ == "__main__":
    unittest.main()
