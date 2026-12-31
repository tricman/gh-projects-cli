"""Operações REST para Pull Requests do GitHub."""

from __future__ import annotations

from typing import Any, cast

from .http_client import REST_BASE, GitHubHttpClient


def create_pr(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    title: str,
    head: str,
    base: str = "main",
    body: str | None = None,
) -> dict[str, Any]:
    """Cria um Pull Request no repositório."""
    payload: dict[str, Any] = {"title": title, "head": head, "base": base}
    if body is not None:
        payload["body"] = body
    return cast(
        dict[str, Any],
        client.request_json("POST", f"{REST_BASE}/repos/{owner}/{repo}/pulls", payload),
    )


def get_pr(client: GitHubHttpClient, owner: str, repo: str, pr_number: int) -> dict[str, Any]:
    """Consulta um Pull Request específico."""
    return cast(
        dict[str, Any],
        client.request_json("GET", f"{REST_BASE}/repos/{owner}/{repo}/pulls/{pr_number}"),
    )


def list_prs(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    state: str = "open",
) -> list[dict[str, Any]]:
    """Lista Pull Requests do repositório."""
    result = client.request_json(
        "GET", f"{REST_BASE}/repos/{owner}/{repo}/pulls?state={state}&per_page=30"
    )
    return result if isinstance(result, list) else []
