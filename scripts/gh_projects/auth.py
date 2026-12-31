"""Resolução segura de token GitHub (GITHUB_TOKEN ou fallback gh auth token)."""

from __future__ import annotations

import os
import subprocess

from .sanitizer import register_sensitive_value, sanitize_text


class AuthError(Exception):
    """Erro de autenticação ou ausência de escopo."""

    def __init__(self, message: str, via_gh_cli: bool = False) -> None:
        super().__init__(message)
        self.via_gh_cli = via_gh_cli


def resolve_token() -> tuple[str, bool]:
    """Retorna (token, via_gh_cli). Prioriza GITHUB_TOKEN; fallback gh auth token."""
    env_token = os.environ.get("GITHUB_TOKEN", "").strip()
    if env_token:
        register_sensitive_value(env_token)
        return env_token, False

    try:
        proc = subprocess.run(
            ["gh", "auth", "token"],
            shell=False,
            timeout=5,
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError as exc:
        raise AuthError(
            "GITHUB_TOKEN não definido e binário 'gh' não encontrado no PATH.",
            via_gh_cli=False,
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise AuthError(
            "Timeout ao obter token via 'gh auth token'.",
            via_gh_cli=True,
        ) from exc

    if proc.returncode != 0 or not proc.stdout.strip():
        err_detail = sanitize_text(proc.stderr.strip())
        raise AuthError(
            f"Falha ao obter token via 'gh auth token'. {err_detail}".strip(),
            via_gh_cli=True,
        )

    token = proc.stdout.strip()
    register_sensitive_value(token)
    return token, True
