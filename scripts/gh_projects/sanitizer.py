"""Sanitização global de credenciais em stdout, stderr e tracebacks."""

from __future__ import annotations

import os
import re
import sys
import traceback
from collections.abc import Iterable
from types import TracebackType

_TOKEN_PATTERNS = (
    re.compile(r"(gh[pousr]_[A-Za-z0-9_]{10,})"),
    re.compile(r"(github_pat_[A-Za-z0-9_]{10,})"),
    re.compile(r"(Authorization:\s*(?:Bearer|token)\s+)([^\s\"']+)", re.IGNORECASE),
)

_SENSITIVE_VALUES: set[str] = set()


def register_sensitive_value(value: str | None) -> None:
    """Registra um valor sensível em memória para mascaramento."""
    if value and len(value.strip()) >= 4:
        _SENSITIVE_VALUES.add(value.strip())


def sanitize_text(text: str, extra_secrets: Iterable[str] = ()) -> str:
    """Mascara tokens GitHub, headers Authorization e segredos registrados."""
    if not text:
        return text

    result = text
    for secret in list(_SENSITIVE_VALUES) + list(extra_secrets):
        if secret and secret in result:
            result = result.replace(secret, "***")

    env_token = os.environ.get("GITHUB_TOKEN", "").strip()
    if env_token and env_token in result:
        result = result.replace(env_token, "***")

    result = _TOKEN_PATTERNS[0].sub("***", result)
    result = _TOKEN_PATTERNS[1].sub("***", result)
    result = _TOKEN_PATTERNS[2].sub(r"\1***", result)
    return result


def install_excepthook() -> None:
    """Instala excepthook global para mascarar credenciais em tracebacks."""

    def _hook(
        exc_type: type[BaseException], exc_value: BaseException, exc_tb: TracebackType | None
    ) -> None:
        formatted = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        sys.stderr.write(sanitize_text(formatted))

    sys.excepthook = _hook
