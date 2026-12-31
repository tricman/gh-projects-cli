"""Operações GraphQL v2 para GitHub Projects (UC-002, UC-003)."""

from __future__ import annotations

from typing import Any, cast

from .http_client import REST_BASE, CliError, GitHubHttpClient

_PROJECT_QUERY = """
query($owner: String!, $number: Int!, $cursor: String) {
  repositoryOwner(login: $owner) {
    ... on User {
      projectV2(number: $number) {
        id
        fields(first: 20, after: $cursor) {
          pageInfo { hasNextPage endCursor }
          nodes {
            ... on ProjectV2SingleSelectField {
              id
              name
              options { id name }
            }
          }
        }
      }
    }
    ... on Organization {
      projectV2(number: $number) {
        id
        fields(first: 20, after: $cursor) {
          pageInfo { hasNextPage endCursor }
          nodes {
            ... on ProjectV2SingleSelectField {
              id
              name
              options { id name }
            }
          }
        }
      }
    }
  }
}
"""

_DRAFT_MUTATION = """
mutation($projectId: ID!, $title: String!, $body: String) {
  addProjectV2DraftIssue(input: { projectId: $projectId, title: $title, body: $body }) {
    projectItem { id }
  }
}
"""

_LINK_MUTATION = """
mutation($projectId: ID!, $contentId: ID!) {
  addProjectV2ItemById(input: { projectId: $projectId, contentId: $contentId }) {
    item { id }
  }
}
"""

_MOVE_MUTATION = """
mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $optionId: String!) {
  updateProjectV2ItemFieldValue(
    input: {
      projectId: $projectId
      itemId: $itemId
      fieldId: $fieldId
      value: { singleSelectOptionId: $optionId }
    }
  ) {
    projectV2Item { id }
  }
}
"""


def _resolve_project(
    client: GitHubHttpClient, owner: str, project_number: int
) -> tuple[str, list[dict[str, Any]]]:
    """Resolve projectId e todos os campos SingleSelect via paginação por cursor."""
    cursor: str | None = None
    project_id: str | None = None
    all_fields: list[dict[str, Any]] = []

    while True:
        data = client.graphql(
            _PROJECT_QUERY, {"owner": owner, "number": project_number, "cursor": cursor}
        )
        owner_node = data.get("repositoryOwner")
        if not owner_node or not owner_node.get("projectV2"):
            raise CliError(3, f"Projeto #{project_number} não encontrado para '{owner}'.")
        proj = owner_node["projectV2"]
        project_id = proj["id"]
        fields_conn = proj.get("fields", {})
        all_fields.extend(fields_conn.get("nodes", []))
        page_info = fields_conn.get("pageInfo", {})
        if not page_info.get("hasNextPage"):
            break
        cursor = page_info.get("endCursor")

    assert project_id is not None
    return project_id, all_fields


def create_draft(
    client: GitHubHttpClient,
    owner: str,
    project_number: int,
    title: str,
    body: str | None = None,
) -> dict[str, Any]:
    """Cria Draft diretamente no GitHub Projects v2."""
    project_id, _ = _resolve_project(client, owner, project_number)
    data = client.graphql(_DRAFT_MUTATION, {"projectId": project_id, "title": title, "body": body})
    return cast(dict[str, Any], data.get("addProjectV2DraftIssue", {}))


def link_issue(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    project_number: int,
    issue_number: int,
) -> dict[str, Any]:
    """Resolve node_id da issue e vincula ao Project v2."""
    issue_data = client.request_json(
        "GET", f"{REST_BASE}/repos/{owner}/{repo}/issues/{issue_number}"
    )
    content_id = issue_data.get("node_id")
    if not content_id:
        raise CliError(3, f"Não foi possível obter node_id da issue #{issue_number}.")
    project_id, _ = _resolve_project(client, owner, project_number)
    data = client.graphql(_LINK_MUTATION, {"projectId": project_id, "contentId": content_id})
    return cast(dict[str, Any], data.get("addProjectV2ItemById", {}))


def move_item(
    client: GitHubHttpClient,
    owner: str,
    repo: str,
    project_number: int,
    issue_number: int,
    status_name: str,
) -> dict[str, Any]:
    """Pré-valida coluna Status, resolve itemId (PVTI_...) e move no Kanban."""
    project_id, fields = _resolve_project(client, owner, project_number)
    status_field = next((f for f in fields if f and f.get("name") == "Status"), None)
    if not status_field:
        raise CliError(3, f"Campo 'Status' não encontrado no Projeto #{project_number}.")

    options = status_field.get("options", [])
    valid_columns = [opt["name"] for opt in options if "name" in opt]
    target_opt = next((opt for opt in options if opt.get("name") == status_name), None)
    if not target_opt:
        raise CliError(
            1,
            f"Coluna '{status_name}' inexistente no Projeto #{project_number}.",
            details={"valid_columns": valid_columns},
        )

    linked = link_issue(client, owner, repo, project_number, issue_number)
    item_id = (linked.get("item") or {}).get("id")
    if not item_id:
        raise CliError(
            3,
            f"Não foi possível resolver itemId da issue #{issue_number} no Projeto #{project_number}.",
        )

    data = client.graphql(
        _MOVE_MUTATION,
        {
            "projectId": project_id,
            "itemId": item_id,
            "fieldId": status_field["id"],
            "optionId": target_opt["id"],
        },
    )
    return cast(dict[str, Any], data.get("updateProjectV2ItemFieldValue", {}))


_REORDER_MUTATION = """
mutation($projectId: ID!, $itemId: ID!, $afterId: ID) {
  updateProjectV2ItemPosition(input: {projectId: $projectId, itemId: $itemId, afterId: $afterId}) {
    items(first: 1) {
      nodes { id }
    }
  }
}
"""

_PROJECT_ITEMS_STATUS_QUERY = """
query($projectId: ID!, $after: String) {
  node(id: $projectId) {
    ... on ProjectV2 {
      items(first: 100, after: $after) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          content {
            ... on Issue {
              number
              repository { name }
            }
          }
          fieldValueByName(name: "Status") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
        }
      }
    }
  }
}
"""


def reorder_item(
    client: GitHubHttpClient,
    owner: str,
    project_number: int,
    issue_number: int | None = None,
    item_id: str | None = None,
    after_id: str | None = None,
    repo: str | None = None,
) -> dict[str, Any]:
    """Reordena um card dentro da mesma coluna Status no GitHub Projects v2."""
    project_id, _ = _resolve_project(client, owner, project_number)

    items: list[dict[str, Any]] = []
    cursor: str | None = None
    while True:
        page = client.graphql(
            _PROJECT_ITEMS_STATUS_QUERY, {"projectId": project_id, "after": cursor}
        )
        conn = (page.get("node") or {}).get("items") or {}
        items.extend(conn.get("nodes") or [])
        page_info = conn.get("pageInfo") or {}
        if not page_info.get("hasNextPage"):
            break
        cursor = page_info.get("endCursor")

    def _item_status(node: dict[str, Any]) -> str | None:
        return (node.get("fieldValueByName") or {}).get("name")

    target_node: dict[str, Any] | None = None
    if issue_number is not None:
        for node in items:
            content = node.get("content") or {}
            if content.get("number") == issue_number and (
                not repo or (content.get("repository") or {}).get("name") == repo
            ):
                target_node = node
                break
        if not target_node:
            raise CliError(
                1,
                f"Issue #{issue_number} não encontrada no Projeto #{project_number}.",
            )
        resolved_item_id = str(target_node["id"])
    else:
        for node in items:
            if node.get("id") == item_id:
                target_node = node
                break
        if not target_node:
            raise CliError(
                1,
                f"Item '{item_id}' não encontrado no Projeto #{project_number}.",
            )
        resolved_item_id = str(item_id)

    item_status = _item_status(target_node)

    if after_id is not None:
        if resolved_item_id == after_id:
            raise CliError(1, "itemId e afterId não podem ser iguais na reordenação.")
        after_node = next((node for node in items if node.get("id") == after_id), None)
        if not after_node:
            raise CliError(
                1,
                f"Item de referência '{after_id}' não encontrado no Projeto #{project_number}.",
            )
        after_status = _item_status(after_node)
        if item_status != after_status:
            raise CliError(
                1,
                f"Reordenação permitida apenas na mesma coluna Status ('{item_status}' != '{after_status}').",
            )

    client.graphql(
        _REORDER_MUTATION,
        {
            "projectId": project_id,
            "itemId": resolved_item_id,
            "afterId": after_id,
        },
    )
    return {
        "project_number": project_number,
        "item_id": resolved_item_id,
        "after_id": after_id,
        "status": item_status,
    }


def create_project(client: GitHubHttpClient, owner: str, title: str) -> dict[str, Any]:
    """Cria um novo GitHub Project v2."""
    owner_q = """
    query($login: String!) {
      repositoryOwner(login: $login) { id }
    }
    """
    owner_data = client.graphql(owner_q, {"login": owner})
    owner_id = (owner_data.get("repositoryOwner") or {}).get("id")
    if not owner_id:
        raise CliError(3, f"Owner '{owner}' não encontrado.")
    mutation = """
    mutation($ownerId: ID!, $title: String!) {
      createProjectV2(input: {ownerId: $ownerId, title: $title}) {
        projectV2 { id number title url }
      }
    }
    """
    return cast(
        dict[str, Any],
        client.graphql(mutation, {"ownerId": owner_id, "title": title}).get("createProjectV2", {}),
    )


def update_project(
    client: GitHubHttpClient, owner: str, project_number: int, title: str
) -> dict[str, Any]:
    """Atualiza o título de um GitHub Project v2."""
    project_id, _ = _resolve_project(client, owner, project_number)
    mutation = """
    mutation($projectId: ID!, $title: String!) {
      updateProjectV2(input: {projectId: $projectId, title: $title}) {
        projectV2 { id number title url }
      }
    }
    """
    return cast(
        dict[str, Any],
        client.graphql(mutation, {"projectId": project_id, "title": title}).get(
            "updateProjectV2", {}
        ),
    )


def delete_project(
    client: GitHubHttpClient, owner: str, project_number: int, confirm: bool
) -> dict[str, Any]:
    """Exclui um GitHub Project v2 mediante --confirm."""
    if not confirm:
        raise CliError(1, "Exclusão de projeto abortada: informe --confirm para prosseguir.")
    project_id, _ = _resolve_project(client, owner, project_number)
    mutation = """
    mutation($projectId: ID!) {
      deleteProjectV2(input: {projectId: $projectId}) {
        projectV2 { id }
      }
    }
    """
    client.graphql(mutation, {"projectId": project_id})
    return {"deleted": True, "project": project_number}


def get_project(client: GitHubHttpClient, owner: str, project_number: int) -> dict[str, Any]:
    """Consulta detalhes e colunas de um GitHub Project v2."""
    project_id, fields = _resolve_project(client, owner, project_number)
    return {"id": project_id, "number": project_number, "fields": fields}


def list_projects(client: GitHubHttpClient, owner: str) -> list[dict[str, Any]]:
    """Lista projetos v2 do owner."""
    query = """
    query($login: String!) {
      repositoryOwner(login: $login) {
        ... on ProjectV2Owner {
          projectsV2(first: 20) {
            nodes { id number title url }
          }
        }
      }
    }
    """
    data = client.graphql(query, {"login": owner})
    nodes = ((data.get("repositoryOwner") or {}).get("projectsV2") or {}).get("nodes") or []
    return list(nodes)


def _find_status_field(fields: list[dict[str, Any]], project_number: int) -> dict[str, Any]:
    """Localiza o campo Status na lista de campos do Project v2."""
    for f in fields:
        if f.get("name") == "Status":
            return f
    raise CliError(1, f"Campo 'Status' não encontrado no Projeto #{project_number}.")


def create_column(
    client: GitHubHttpClient, owner: str, project_number: int, name: str
) -> dict[str, Any]:
    """Adiciona uma nova coluna (opção de Status) no Project v2."""
    _, fields = _resolve_project(client, owner, project_number)
    status_field = _find_status_field(fields, project_number)
    options = [
        {"name": opt["name"], "color": "GRAY", "description": ""}
        for opt in status_field.get("options", [])
    ]
    options.append({"name": name, "color": "GRAY", "description": ""})
    mutation = """
    mutation($fieldId: ID!, $options: [ProjectV2SingleSelectFieldOptionInput!]!) {
      updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options}) {
        projectV2Field { ... on ProjectV2SingleSelectField { id options { id name } } }
      }
    }
    """
    return cast(
        dict[str, Any],
        client.graphql(mutation, {"fieldId": status_field["id"], "options": options}).get(
            "updateProjectV2Field", {}
        ),
    )


def update_column(
    client: GitHubHttpClient,
    owner: str,
    project_number: int,
    column_name: str,
    new_name: str,
) -> dict[str, Any]:
    """Renomeia uma coluna (opção de Status) no Project v2."""
    _, fields = _resolve_project(client, owner, project_number)
    status_field = _find_status_field(fields, project_number)
    options = []
    found = False
    for opt in status_field.get("options", []):
        if opt["name"].lower() == column_name.lower():
            options.append({"name": new_name, "color": "GRAY", "description": ""})
            found = True
        else:
            options.append({"name": opt["name"], "color": "GRAY", "description": ""})
    if not found:
        raise CliError(1, f"Coluna '{column_name}' não encontrada no Projeto #{project_number}.")
    mutation = """
    mutation($fieldId: ID!, $options: [ProjectV2SingleSelectFieldOptionInput!]!) {
      updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options}) {
        projectV2Field { ... on ProjectV2SingleSelectField { id options { id name } } }
      }
    }
    """
    return cast(
        dict[str, Any],
        client.graphql(mutation, {"fieldId": status_field["id"], "options": options}).get(
            "updateProjectV2Field", {}
        ),
    )


def delete_column(
    client: GitHubHttpClient,
    owner: str,
    project_number: int,
    column_name: str,
    confirm: bool,
) -> dict[str, Any]:
    """Remove uma coluna (opção de Status) do Project v2 mediante --confirm."""
    if not confirm:
        raise CliError(1, "Exclusão de coluna abortada: informe --confirm para prosseguir.")
    _, fields = _resolve_project(client, owner, project_number)
    status_field = _find_status_field(fields, project_number)
    options = [
        {"name": opt["name"], "color": "GRAY", "description": ""}
        for opt in status_field.get("options", [])
        if opt["name"].lower() != column_name.lower()
    ]
    if len(options) == len(status_field.get("options", [])):
        raise CliError(1, f"Coluna '{column_name}' não encontrada no Projeto #{project_number}.")
    mutation = """
    mutation($fieldId: ID!, $options: [ProjectV2SingleSelectFieldOptionInput!]!) {
      updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options}) {
        projectV2Field { ... on ProjectV2SingleSelectField { id options { id name } } }
      }
    }
    """
    client.graphql(mutation, {"fieldId": status_field["id"], "options": options})
    return {"deleted": True, "column": column_name, "project": project_number}
