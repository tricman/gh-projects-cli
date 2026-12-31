"""Operações REST para Issues, Sub-issues e Comentários (UC-001, UC-004)."""

from __future__ import annotations

from typing import Any, cast

from .http_client import REST_BASE, CliError, GitHubHttpClient


def create_issue(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    title: str,
    body: str | None = None,
    parent: int | None = None,
    labels: list[str] | None = None,
) -> dict[str, Any]:
    """Cria issue e, se --parent informado, pré-valida pai e vincula via sub_issues."""
    if parent is not None:
        try:
            client.request_json("GET", f"{REST_BASE}/repos/{owner}/{repo}/issues/{parent}")
        except CliError as exc:
            if exc.code == 3 and "404" in exc.message:
                raise CliError(1, f"Issue pai #{parent} não encontrada em {owner}/{repo}.") from exc
            raise

    payload: dict[str, Any] = {"title": title}
    if body is not None:
        payload["body"] = body
    if labels:
        payload["labels"] = labels

    created = client.request_json("POST", f"{REST_BASE}/repos/{owner}/{repo}/issues", payload)

    if parent is not None:
        sub_issue_id = created.get("id")
        issue_num = created.get("number")
        try:
            client.request_json(
                "POST",
                f"{REST_BASE}/repos/{owner}/{repo}/issues/{parent}/sub_issues",
                {"sub_issue_id": sub_issue_id},
            )
        except CliError as exc:
            raise CliError(
                3,
                f"Issue #{issue_num} criada, mas falhou ao vincular como sub-issue de #{parent}: {exc.message}",
                details={"created_issue_number": issue_num},
            ) from exc

    return cast(dict[str, Any], created)


def update_issue(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    issue_number: int,
    title: str | None = None,
    body: str | None = None,
    state: str | None = None,
    labels: list[str] | None = None,
) -> dict[str, Any]:
    """Atualiza issue ou sub-issue preservando vínculos hierárquicos."""
    payload: dict[str, Any] = {}
    if title is not None:
        payload["title"] = title
    if body is not None:
        payload["body"] = body
    if state is not None:
        payload["state"] = state
    if labels is not None:
        payload["labels"] = labels
    return cast(
        dict[str, Any],
        client.request_json(
            "PATCH", f"{REST_BASE}/repos/{owner}/{repo}/issues/{issue_number}", payload
        ),
    )


def create_comment(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    issue_number: int,
    body: str,
) -> dict[str, Any]:
    """Cria comentário em issue ou sub-issue."""
    return cast(
        dict[str, Any],
        client.request_json(
            "POST",
            f"{REST_BASE}/repos/{owner}/{repo}/issues/{issue_number}/comments",
            {"body": body},
        ),
    )


def update_comment(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    issue_number: int,
    comment_id: int,
    body: str,
) -> dict[str, Any]:
    """Atualiza comentário existente (--issue mantido por conformidade RN-008)."""
    _ = issue_number
    return cast(
        dict[str, Any],
        client.request_json(
            "PATCH",
            f"{REST_BASE}/repos/{owner}/{repo}/issues/comments/{comment_id}",
            {"body": body},
        ),
    )


def delete_comment(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    issue_number: int,
    comment_id: int,
    confirm: bool,
) -> dict[str, Any]:
    """Exclui comentário após exigir --confirm pré-rede."""
    _ = issue_number
    if not confirm:
        raise CliError(1, "Exclusão de comentário abortada: informe --confirm para prosseguir.")
    client.request_json("DELETE", f"{REST_BASE}/repos/{owner}/{repo}/issues/comments/{comment_id}")
    return {"deleted": True, "comment_id": comment_id}


def close_issue(
    client: GitHubHttpClient, owner: str, repo: str, issue_number: int
) -> dict[str, Any]:
    """Fecha uma issue existente."""
    return cast(
        dict[str, Any],
        client.request_json(
            "PATCH",
            f"{REST_BASE}/repos/{owner}/{repo}/issues/{issue_number}",
            {"state": "closed"},
        ),
    )


def get_issue(client: GitHubHttpClient, owner: str, repo: str, issue_number: int) -> dict[str, Any]:
    """Consulta uma issue específica."""
    return cast(
        dict[str, Any],
        client.request_json("GET", f"{REST_BASE}/repos/{owner}/{repo}/issues/{issue_number}"),
    )


def list_issues(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    state: str = "open",
) -> list[dict[str, Any]]:
    """Lista issues do repositório."""
    result = client.request_json(
        "GET", f"{REST_BASE}/repos/{owner}/{repo}/issues?state={state}&per_page=30"
    )
    return result if isinstance(result, list) else []


def link_sub_issue(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    parent_number: int,
    issue_number: int,
) -> dict[str, Any]:
    """Vincula uma issue existente como sub-issue de uma issue pai."""
    child = get_issue(client, owner, repo, issue_number)
    child_id = child.get("id")
    if not child_id:
        raise CliError(3, f"Issue #{issue_number} sem id numérico para vínculo.")
    return cast(
        dict[str, Any],
        client.request_json(
            "POST",
            f"{REST_BASE}/repos/{owner}/{repo}/issues/{parent_number}/sub_issues",
            {"sub_issue_id": child_id},
        ),
    )


def unlink_sub_issue(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    parent_number: int,
    issue_number: int,
) -> dict[str, Any]:
    """Remove vínculo de sub-issue de uma issue pai."""
    child = get_issue(client, owner, repo, issue_number)
    child_id = child.get("id")
    if not child_id:
        raise CliError(3, f"Issue #{issue_number} sem id numérico para desvínculo.")
    client.request_json(
        "DELETE",
        f"{REST_BASE}/repos/{owner}/{repo}/issues/{parent_number}/sub_issue",
        {"sub_issue_id": child_id},
    )
    return {"unlinked": True, "parent": parent_number, "issue": issue_number}
