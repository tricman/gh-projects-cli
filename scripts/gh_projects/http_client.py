"""Cliente HTTP/HTTPS direto para APIs REST e GraphQL do GitHub."""

from __future__ import annotations

import json
import ssl
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from .sanitizer import sanitize_text

REST_BASE = "https://api.github.com"
GRAPHQL_URL = "https://api.github.com/graphql"
ALLOWED_REDIRECT_HOSTS = {"api.github.com"}


class CliError(Exception):
    """Erro estruturado da CLI mapeado para exit codes 1, 2 ou 3."""

    def __init__(self, code: int, message: str, details: dict[str, Any] | None = None) -> None:
        super().__init__(sanitize_text(message))
        self.code = code
        self.message = sanitize_text(message)
        self.details = details or {}


class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Remove header Authorization ao redirecionar para hosts externos."""

    def redirect_request(
        self,
        req: urllib.request.Request,
        fp: Any,
        code: int,
        msg: str,
        headers: Any,
        newurl: str,
    ) -> urllib.request.Request | None:
        parsed = urllib.parse.urlparse(newurl)
        if parsed.scheme.lower() != "https":
            raise CliError(
                3, f"Redirect inseguro bloqueado: esquema '{parsed.scheme}' não permitido."
            )
        new_req = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new_req is not None and (parsed.hostname or "").lower() not in ALLOWED_REDIRECT_HOSTS:
            new_req.remove_header("Authorization")
        return new_req


class GitHubHttpClient:
    """Cliente HTTPS stateless para REST e GraphQL v2."""

    def __init__(self, token: str, via_gh_cli: bool = False, timeout: int = 20) -> None:
        self._token = token
        self._via_gh_cli = via_gh_cli
        self._timeout = timeout
        self._ssl_ctx = ssl.create_default_context()
        self._ssl_ctx.check_hostname = True
        self._ssl_ctx.verify_mode = ssl.CERT_REQUIRED
        self._opener = urllib.request.build_opener(
            SafeRedirectHandler(),
            urllib.request.HTTPSHandler(context=self._ssl_ctx),
        )

    def _scope_hint(self) -> str:
        if self._via_gh_cli:
            return "Execute 'gh auth refresh -s project' para conceder os escopos necessários."
        return "Revise as permissões/escopos do GITHUB_TOKEN (repo/project ou Fine-grained PAT)."

    def request_json(
        self,
        method: str,
        url: str,
        payload: dict[str, Any] | None = None,
    ) -> Any:
        """Executa requisição HTTPS JSON-first com validação de esquema e rate limit."""
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme.lower() != "https":
            raise CliError(1, f"Esquema inválido '{parsed.scheme}'. Apenas 'https://' é permitido.")

        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "antigravity-gh-projects-cli/1.2",
            "Authorization": f"Bearer {self._token}",
        }
        data: bytes | None = None
        if payload is not None:
            headers["Content-Type"] = "application/json; charset=utf-8"
            data = json.dumps(payload, ensure_ascii=False).encode("utf-8")

        req = urllib.request.Request(url=url, data=data, headers=headers, method=method.upper())
        try:
            with self._opener.open(req, timeout=self._timeout) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw.strip() else {}
        except urllib.error.HTTPError as exc:
            body_text = ""
            try:
                body_text = sanitize_text(exc.read().decode("utf-8", errors="replace"))
            except (OSError, ValueError):
                body_text = ""
            self._handle_http_error(exc.code, exc.headers, body_text)
        except urllib.error.URLError as exc:
            raise CliError(
                3, f"Erro de rede ao acessar GitHub API: {sanitize_text(str(exc.reason))}"
            ) from exc

    def _handle_http_error(self, status: int, headers: Any, body_text: str) -> None:
        hdrs = {k.lower(): v for k, v in (headers.items() if headers else [])}
        if status == 401:
            raise CliError(2, f"Autenticação inválida ou expirada (HTTP 401). {self._scope_hint()}")
        if status == 429 or (
            status == 403 and (hdrs.get("x-ratelimit-remaining") == "0" or "retry-after" in hdrs)
        ):
            retry_after = hdrs.get("retry-after") or hdrs.get("x-ratelimit-reset") or ""
            raise CliError(
                3, f"Rate limit atingido (HTTP {status}). Retry-After/Reset: {retry_after}"
            )
        if status == 403:
            raise CliError(2, f"Permissão ou escopo insuficiente (HTTP 403). {self._scope_hint()}")
        if status == 404:
            raise CliError(
                3, f"Recurso não encontrado na API do GitHub (HTTP 404). {body_text}".strip()
            )
        raise CliError(3, f"Erro na API do GitHub (HTTP {status}): {body_text}".strip())

    def graphql(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        """Executa query/mutation GraphQL tratando errors[] em HTTP 200."""
        resp = self.request_json("POST", GRAPHQL_URL, {"query": query, "variables": variables})
        errors = resp.get("errors") if isinstance(resp, dict) else None
        if errors:
            err_types = {str(e.get("type", "")).upper() for e in errors if isinstance(e, dict)}
            msg = sanitize_text(
                "; ".join(str(e.get("message", e)) for e in errors if isinstance(e, dict))
            )
            if err_types & {"FORBIDDEN", "INSUFFICIENT_SCOPES", "UNAUTHORIZED"}:
                raise CliError(
                    2, f"Permissão/escopo insuficiente no GraphQL: {msg}. {self._scope_hint()}"
                )
            raise CliError(3, f"Erro GraphQL: {msg}")
        return resp.get("data", {}) if isinstance(resp, dict) else {}
