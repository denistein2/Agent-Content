"""Testes descartáveis das migrations SQL em PostgreSQL local (sem Supabase real).

Sobe uma instância temporária via initdb/pg_ctl/psql em diretório descartável,
cria um schema `auth` mínimo com auth.uid() e auth.role(), aplica as migrations
em ordem (001 -> 002 -> 003 [-> 004]) e valida RED antes / GREEN depois.
"""
from __future__ import annotations

import os
import shutil
import socket
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MIGRATIONS = ROOT / "supabase" / "migrations"


def find_pg_bin() -> Path | None:
    pg_ctl = shutil.which("pg_ctl")
    if pg_ctl:
        return Path(pg_ctl).parent
    if os.name == "nt":
        base = Path(r"C:\Program Files\PostgreSQL")
        if base.is_dir():
            versions = sorted(base.iterdir(), key=lambda p: p.name, reverse=True)
            for v in versions:
                candidate = v / "bin"
                if (candidate / "pg_ctl.exe").is_file():
                    return candidate
    return None


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class PgSandbox:
    """Instância descartável de PostgreSQL local para testes de schema e RLS."""

    def __init__(self, pg_bin: Path):
        self.pg_bin = pg_bin
        self.tmpdir = tempfile.TemporaryDirectory(prefix="ac_pgtest_")
        self.data_dir = Path(self.tmpdir.name) / "data"
        self.log_file = Path(self.tmpdir.name) / "pg.log"
        self.port = free_port()
        self.started = False

    def _exe(self, name: str) -> str:
        suffix = ".exe" if os.name == "nt" else ""
        return str(self.pg_bin / f"{name}{suffix}")

    def start(self) -> None:
        subprocess.run(
            [self._exe("initdb"), "-D", str(self.data_dir), "-U", "postgres", "-A", "trust", "-E", "UTF8", "--no-locale"],
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        )
        subprocess.run(
            [
                self._exe("pg_ctl"),
                "-D", str(self.data_dir),
                "-l", str(self.log_file),
                "-w",
                "-t", "15",
                "-o", f"-h 127.0.0.1 -p {self.port} -k {self.tmpdir.name}",
                "start",
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.started = True

    def stop(self) -> None:
        if self.started:
            subprocess.run(
                [self._exe("pg_ctl"), "-D", str(self.data_dir), "-m", "immediate", "stop"],
                check=False,
                capture_output=True,
                text=True,
                timeout=60,
            )
            self.started = False
        self.tmpdir.cleanup()

    def psql(self, sql: str, expect_error: bool = False) -> subprocess.CompletedProcess[str]:
        proc = subprocess.run(
            [
                self._exe("psql"),
                "-h", "127.0.0.1",
                "-p", str(self.port),
                "-U", "postgres",
                "-d", "postgres",
                "-v", "ON_ERROR_STOP=1",
                "-q", "-t", "-A",
            ],
            input=sql,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        if not expect_error and proc.returncode != 0:
            raise AssertionError(f"psql falhou (exit {proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
        if expect_error and proc.returncode == 0:
            raise AssertionError(f"Esperava erro no psql, mas passou.\nSTDOUT:\n{proc.stdout}")
        return proc

    def psql_file(self, path: Path) -> None:
        self.psql(path.read_text(encoding="utf-8"))


AUTH_STUB_SQL = """
CREATE ROLE anon NOLOGIN;
CREATE ROLE authenticated NOLOGIN;
CREATE ROLE service_role NOLOGIN BYPASSRLS;

CREATE SCHEMA auth;
CREATE TABLE auth.users (id uuid PRIMARY KEY);

CREATE FUNCTION auth.uid() RETURNS uuid LANGUAGE sql STABLE AS $$
  SELECT nullif(current_setting('request.jwt.claim.sub', true), '')::uuid;
$$;

CREATE FUNCTION auth.role() RETURNS text LANGUAGE sql STABLE AS $$
  SELECT nullif(current_setting('request.jwt.claim.role', true), '');
$$;

GRANT USAGE ON SCHEMA auth TO anon, authenticated, service_role;
GRANT ALL ON TABLE auth.users TO anon, authenticated, service_role;
GRANT EXECUTE ON FUNCTION auth.uid(), auth.role() TO anon, authenticated, service_role;
"""

OWNER_ID = "00000000-0000-0000-0000-000000000001"
PILOT_ID = "00000000-0000-0000-0000-000000000002"
WAIT_ID = "00000000-0000-0000-0000-000000000003"


def as_service_role(sql: str) -> str:
    return (
        "SET ROLE service_role;\n"
        "SELECT set_config('request.jwt.claim.role', 'service_role', false);\n"
        "SELECT set_config('request.jwt.claim.sub', '', false);\n"
        + sql
        + "\nRESET ROLE;\n"
    )


def as_user(uid: str, sql: str) -> str:
    return (
        "SET ROLE authenticated;\n"
        "SELECT set_config('request.jwt.claim.role', 'authenticated', false);\n"
        f"SELECT set_config('request.jwt.claim.sub', '{uid}', false);\n"
        + sql
        + "\nRESET ROLE;\n"
    )


class MigrationTests(unittest.TestCase):
    pg: PgSandbox | None = None

    @classmethod
    def setUpClass(cls) -> None:
        if os.environ.get("AC_SKIP_DB_TESTS") == "1":
            raise unittest.SkipTest("Pulado intencionalmente via AC_SKIP_DB_TESTS=1")
        pg_bin = find_pg_bin()
        if pg_bin is None:
            raise unittest.SkipTest("PostgreSQL local não encontrado no PATH nem em Program Files")
        cls.pg = PgSandbox(pg_bin)
        try:
            cls.pg.start()
            cls.pg.psql("SELECT 1;")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError, AssertionError) as exc:
            log_text = ""
            if cls.pg.log_file.is_file():
                log_text = cls.pg.log_file.read_text(encoding="utf-8", errors="replace").strip()
            cls.pg.stop()
            cls.pg = None
            detail = getattr(exc, "stderr", None) or str(exc)
            raise AssertionError(
                f"PostgreSQL encontrado em {pg_bin}, mas falhou ao iniciar/conectar: {detail}"
                + (f"\nLog do Postgres:\n{log_text}" if log_text else "")
            ) from exc

        cls.pg.psql(AUTH_STUB_SQL)
        cls.pg.psql_file(MIGRATIONS / "001_initial_schema.sql")
        cls.pg.psql_file(MIGRATIONS / "002_spec_gaps.sql")

        # Cria dono e usuário piloto sintéticos para os testes
        cls.pg.psql(as_service_role(f"""
            INSERT INTO auth.users (id) VALUES ('{OWNER_ID}'), ('{PILOT_ID}'), ('{WAIT_ID}');
            INSERT INTO agent_content.users (id, name, email, role, plan)
            VALUES
              ('{OWNER_ID}', 'Dono Teste', 'dono@example.com', 'dono', 'pago'),
              ('{PILOT_ID}', 'Doceria Exemplo', 'piloto1@example.com', 'cliente', 'piloto');
            INSERT INTO agent_content.posts (id, user_id, channel, title, hook, pillar)
            VALUES ('10000000-0000-0000-0000-000000000001', '{PILOT_ID}', 'threads', 'Post Exemplo', 'Gancho', 'Pilar');
        """))

    @classmethod
    def tearDownClass(cls) -> None:
        if cls.pg is not None:
            cls.pg.stop()

    def test_003_red_then_green_metricas_sem_zero(self) -> None:
        assert self.pg is not None
        # RED antes da 003: insert sem views/likes/replies grava 0,0,0 por causa de NOT NULL DEFAULT 0
        res_red = self.pg.psql(as_user(PILOT_ID, """
            INSERT INTO agent_content.insight_days (user_id, day, channel)
            VALUES ('00000000-0000-0000-0000-000000000002', '2026-12-10', 'threads')
            RETURNING coalesce(views::text, 'NULL'), coalesce(likes::text, 'NULL'), coalesce(replies::text, 'NULL');
        """))
        self.assertEqual(res_red.stdout.strip().splitlines()[-1], "0|0|0")

        # Aplica 003
        self.pg.psql_file(MIGRATIONS / "003_metricas_sem_zero.sql")

        # GREEN depois da 003: campo vazio grava NULL; 0 explícito grava 0
        res_null = self.pg.psql(as_user(PILOT_ID, """
            INSERT INTO agent_content.insight_days (user_id, day, channel)
            VALUES ('00000000-0000-0000-0000-000000000002', '2026-12-11', 'threads')
            RETURNING coalesce(views::text, 'NULL'), coalesce(likes::text, 'NULL'), coalesce(replies::text, 'NULL');
        """))
        self.assertEqual(res_null.stdout.strip().splitlines()[-1], "NULL|NULL|NULL")

        res_zero = self.pg.psql(as_user(PILOT_ID, """
            INSERT INTO agent_content.insight_days (user_id, day, channel, views, likes, replies)
            VALUES ('00000000-0000-0000-0000-000000000002', '2026-12-12', 'threads', 0, 0, 0)
            RETURNING coalesce(views::text, 'NULL'), coalesce(likes::text, 'NULL'), coalesce(replies::text, 'NULL');
        """))
        self.assertEqual(res_zero.stdout.strip().splitlines()[-1], "0|0|0")

        res_post_null = self.pg.psql(as_user(PILOT_ID, """
            INSERT INTO agent_content.insight_posts (user_id, post_id)
            VALUES ('00000000-0000-0000-0000-000000000002', '10000000-0000-0000-0000-000000000001')
            RETURNING coalesce(views::text, 'NULL'), coalesce(likes::text, 'NULL'), coalesce(comments::text, 'NULL'), coalesce(reposts::text, 'NULL');
        """))
        self.assertEqual(res_post_null.stdout.strip().splitlines()[-1], "NULL|NULL|NULL|NULL")

        res_post_zero = self.pg.psql(as_user(PILOT_ID, """
            INSERT INTO agent_content.insight_posts (user_id, post_id, views, likes, comments, reposts)
            VALUES ('00000000-0000-0000-0000-000000000002', '10000000-0000-0000-0000-000000000001', 0, 0, 0, 0)
            RETURNING coalesce(views::text, 'NULL'), coalesce(likes::text, 'NULL'), coalesce(comments::text, 'NULL'), coalesce(reposts::text, 'NULL');
        """))
        self.assertEqual(res_post_zero.stdout.strip().splitlines()[-1], "0|0|0|0")

    def test_regression_guard_role_plan_and_pilot_limit(self) -> None:
        assert self.pg is not None
        # Usuário comum não pode alterar o próprio role
        err_role = self.pg.psql(
            as_user(PILOT_ID, f"UPDATE agent_content.users SET role = 'dono' WHERE id = '{PILOT_ID}';"),
            expect_error=True,
        )
        self.assertIn("só o dono troca o papel", err_role.stderr)

        # Usuário comum não pode alterar o próprio plan
        err_plan = self.pg.psql(
            as_user(PILOT_ID, f"UPDATE agent_content.users SET plan = 'pago' WHERE id = '{PILOT_ID}';"),
            expect_error=True,
        )
        self.assertIn("só o dono libera plano", err_plan.stderr)

        # Primeiro acesso de aguardando não pode inserir já como dono
        err_insert_owner = self.pg.psql(
            as_user(WAIT_ID, f"INSERT INTO agent_content.users (id, name, email, role) VALUES ('{WAIT_ID}', 'Aguardando', 'aguardando@example.com', 'dono');"),
            expect_error=True,
        )
        self.assertIn("cadastro só pode criar papel cliente", err_insert_owner.stderr)

        # A 11ª vaga de piloto é recusada (já existe 1 piloto; insere mais 9 para completar 10)
        extra_auth = ", ".join(f"('00000000-0000-0000-0000-00000000001{i}')" for i in range(2, 10))
        extra_users = ", ".join(
            f"('00000000-0000-0000-0000-00000000001{i}', 'Piloto {i}', 'p{i}@example.com', 'cliente', 'piloto')"
            for i in range(2, 10)
        )
        # 1 (PILOT_ID) + 8 (12..19) = 9; adiciona o 10º (00..20)
        self.pg.psql(as_service_role(f"""
            INSERT INTO auth.users (id) VALUES {extra_auth}, ('00000000-0000-0000-0000-000000000020'), ('00000000-0000-0000-0000-000000000021');
            INSERT INTO agent_content.users (id, name, email, role, plan)
            VALUES {extra_users}, ('00000000-0000-0000-0000-000000000020', 'Piloto 10', 'p10@example.com', 'cliente', 'piloto');
        """))

        # 11º piloto precisa ser barrado
        err_11th = self.pg.psql(
            as_service_role("INSERT INTO agent_content.users (id, name, email, role, plan) VALUES ('00000000-0000-0000-0000-000000000021', 'Piloto 11', 'p11@example.com', 'cliente', 'piloto');"),
            expect_error=True,
        )
        self.assertIn("as 10 vagas de piloto já estão ocupadas", err_11th.stderr)


if __name__ == "__main__":
    unittest.main()
