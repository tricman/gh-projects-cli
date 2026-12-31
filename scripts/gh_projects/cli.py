"""Interface CLI (argparse) com bounded read UTF-8 e saída JSON."""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

from .auth import AuthError, resolve_token
from .http_client import CliError, GitHubHttpClient
from .issues import (
    close_issue,
    create_comment,
    create_issue,
    delete_comment,
    get_issue,
    link_sub_issue,
    list_issues,
    unlink_sub_issue,
    update_comment,
    update_issue,
)
from .projects import (
    create_column,
    create_draft,
    create_project,
    delete_column,
    delete_project,
    get_project,
    link_issue,
    list_projects,
    move_item,
    reorder_item,
    update_column,
    update_project,
)
from .prs import create_pr, get_pr, list_prs
from .sanitizer import install_excepthook, sanitize_text

MAX_BODY_BYTES = 61440  # 60 KB UTF-8


def _read_body(body: str | None, body_file: str | None, required: bool = False) -> str | None:
    if body is not None:
        encoded = body.encode("utf-8")
        if len(encoded) > MAX_BODY_BYTES:
            raise CliError(1, f"Payload excede o limite máximo de {MAX_BODY_BYTES} bytes.")
        return body

    if body_file is not None:
        if body_file == "-":
            raw = sys.stdin.buffer.read(MAX_BODY_BYTES + 1)
        else:
            try:
                with open(body_file, "rb") as fh:
                    raw = fh.read(MAX_BODY_BYTES + 1)
            except OSError as exc:
                raise CliError(1, f"Erro ao ler arquivo '{body_file}': {exc}") from exc

        if len(raw) > MAX_BODY_BYTES:
            raise CliError(1, f"Payload excede o limite máximo de {MAX_BODY_BYTES} bytes.")
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise CliError(1, "Payload inválido: conteúdo não é UTF-8 válido.") from exc

    if required:
        raise CliError(1, "Informe --body ou --body-file.")
    return None


def _require_param(val: Any, flag: str, env_var: str) -> Any:
    if val is not None and str(val).strip() != "":
        return val
    env_val = os.environ.get(env_var, "").strip()
    if env_val:
        return env_val
    raise CliError(1, f"Parâmetro obrigatório ausente: informe {flag} ou defina {env_var}.")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gh-projects", description="CLI agnóstica para GitHub Projects v2 e Issues"
    )
    sub = parser.add_subparsers(dest="resource", required=True)

    # issue
    p_issue = sub.add_parser("issue")
    sub_issue = p_issue.add_subparsers(dest="action", required=True)

    ic = sub_issue.add_parser("create")
    ic.add_argument("--owner")
    ic.add_argument("--repo")
    ic.add_argument("--title", required=True)
    ic.add_argument("--body")
    ic.add_argument("--body-file")
    ic.add_argument("--parent", type=int)
    ic.add_argument("--labels", nargs="*")

    iu = sub_issue.add_parser("update")
    iu.add_argument("--owner")
    iu.add_argument("--repo")
    iu.add_argument("--issue", type=int, required=True)
    iu.add_argument("--title")
    iu.add_argument("--body")
    iu.add_argument("--body-file")
    iu.add_argument("--state", choices=["open", "closed"])
    iu.add_argument("--labels", nargs="*")

    # comment
    p_comment = sub.add_parser("comment")
    sub_comment = p_comment.add_subparsers(dest="action", required=True)

    cc = sub_comment.add_parser("create")
    cc.add_argument("--owner")
    cc.add_argument("--repo")
    cc.add_argument("--issue", type=int, required=True)
    cc.add_argument("--body")
    cc.add_argument("--body-file")

    cu = sub_comment.add_parser("update")
    cu.add_argument("--owner")
    cu.add_argument("--repo")
    cu.add_argument("--issue", type=int, required=True)
    cu.add_argument("--comment-id", type=int, required=True)
    cu.add_argument("--body")
    cu.add_argument("--body-file")

    cd = sub_comment.add_parser("delete")
    cd.add_argument("--owner")
    cd.add_argument("--repo")
    cd.add_argument("--issue", type=int, required=True)
    cd.add_argument("--comment-id", type=int, required=True)
    cd.add_argument("--confirm", action="store_true")

    # project
    p_proj = sub.add_parser("project")
    sub_proj = p_proj.add_subparsers(dest="action", required=True)

    pd = sub_proj.add_parser("draft")
    pd.add_argument("--owner")
    pd.add_argument("--project", type=int)
    pd.add_argument("--title", required=True)
    pd.add_argument("--body")
    pd.add_argument("--body-file")

    pl = sub_proj.add_parser("link")
    pl.add_argument("--owner")
    pl.add_argument("--repo")
    pl.add_argument("--project", type=int)
    pl.add_argument("--issue", type=int, required=True)

    pm = sub_proj.add_parser("move")
    pm.add_argument("--owner")
    pm.add_argument("--repo")
    pm.add_argument("--project", type=int)
    pm.add_argument("--issue", type=int, required=True)
    pm.add_argument("--status", required=True)

    pr_reorder = sub_proj.add_parser("reorder")
    pr_reorder.add_argument("--owner")
    pr_reorder.add_argument("--repo")
    pr_reorder.add_argument("--project", type=int)
    pr_reorder.add_argument("--issue", type=int)
    pr_reorder.add_argument("--item-id")
    pr_reorder.add_argument("--after-id")

    # issue close / link / unlink / get / list
    icl = sub_issue.add_parser("close")
    icl.add_argument("--owner")
    icl.add_argument("--repo")
    icl.add_argument("--issue", type=int, required=True)

    ilk = sub_issue.add_parser("link")
    ilk.add_argument("--owner")
    ilk.add_argument("--repo")
    ilk.add_argument("--parent", type=int, required=True)
    ilk.add_argument("--issue", type=int, required=True)

    iulk = sub_issue.add_parser("unlink")
    iulk.add_argument("--owner")
    iulk.add_argument("--repo")
    iulk.add_argument("--parent", type=int, required=True)
    iulk.add_argument("--issue", type=int, required=True)

    ig = sub_issue.add_parser("get")
    ig.add_argument("--owner")
    ig.add_argument("--repo")
    ig.add_argument("--issue", type=int, required=True)

    il = sub_issue.add_parser("list")
    il.add_argument("--owner")
    il.add_argument("--repo")
    il.add_argument("--state", choices=["open", "closed", "all"], default="open")

    # project create / update / delete / get / list / column
    pc = sub_proj.add_parser("create")
    pc.add_argument("--owner")
    pc.add_argument("--title", required=True)

    pu = sub_proj.add_parser("update")
    pu.add_argument("--owner")
    pu.add_argument("--project", type=int)
    pu.add_argument("--title", required=True)

    pdel = sub_proj.add_parser("delete")
    pdel.add_argument("--owner")
    pdel.add_argument("--project", type=int)
    pdel.add_argument("--confirm", action="store_true")

    pg = sub_proj.add_parser("get")
    pg.add_argument("--owner")
    pg.add_argument("--project", type=int)

    plist = sub_proj.add_parser("list")
    plist.add_argument("--owner")

    pcol = sub_proj.add_parser("column")
    sub_col = pcol.add_subparsers(dest="col_action", required=True)

    pcc = sub_col.add_parser("create")
    pcc.add_argument("--owner")
    pcc.add_argument("--project", type=int)
    pcc.add_argument("--name", required=True)

    pcu = sub_col.add_parser("update")
    pcu.add_argument("--owner")
    pcu.add_argument("--project", type=int)
    pcu.add_argument("--column", required=True)
    pcu.add_argument("--name", required=True)

    pcd = sub_col.add_parser("delete")
    pcd.add_argument("--owner")
    pcd.add_argument("--project", type=int)
    pcd.add_argument("--column", required=True)
    pcd.add_argument("--confirm", action="store_true")

    # pr
    p_pr = sub.add_parser("pr")
    sub_pr = p_pr.add_subparsers(dest="action", required=True)

    prc = sub_pr.add_parser("create")
    prc.add_argument("--owner")
    prc.add_argument("--repo")
    prc.add_argument("--title", required=True)
    prc.add_argument("--head", required=True)
    prc.add_argument("--base", default="main")
    prc.add_argument("--body")
    prc.add_argument("--body-file")

    prg = sub_pr.add_parser("get")
    prg.add_argument("--owner")
    prg.add_argument("--repo")
    prg.add_argument("--pr", type=int, required=True)

    prl = sub_pr.add_parser("list")
    prl.add_argument("--owner")
    prl.add_argument("--repo")
    prl.add_argument("--state", choices=["open", "closed", "all"], default="open")

    return parser


def _emit(payload: dict[str, Any]) -> None:
    sys.stdout.write(sanitize_text(json.dumps(payload, ensure_ascii=False)) + "\n")


def main(argv: list[str] | None = None) -> int:
    install_excepthook()
    parser = _build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 1

    cmd_name = f"{args.resource} {args.action}"
    try:
        owner = _require_param(getattr(args, "owner", None), "--owner", "GH_OWNER")

        if args.resource == "comment" and args.action == "delete" and not args.confirm:
            raise CliError(1, "Exclusão de comentário abortada: informe --confirm para prosseguir.")
        if args.resource == "project" and args.action == "delete" and not args.confirm:
            raise CliError(1, "Exclusão de projeto abortada: informe --confirm para prosseguir.")
        if (
            args.resource == "project"
            and args.action == "column"
            and args.col_action == "delete"
            and not args.confirm
        ):
            raise CliError(1, "Exclusão de coluna abortada: informe --confirm para prosseguir.")

        token, via_gh = resolve_token()
        client = GitHubHttpClient(token=token, via_gh_cli=via_gh)

        if args.resource == "issue" and args.action == "create":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            body = _read_body(args.body, args.body_file)
            data: Any = create_issue(
                client, owner, repo, args.title, body, args.parent, args.labels
            )
        elif args.resource == "issue" and args.action == "update":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            body = _read_body(args.body, args.body_file)
            data = update_issue(
                client, owner, repo, args.issue, args.title, body, args.state, args.labels
            )
        elif args.resource == "comment" and args.action == "create":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            body = _read_body(args.body, args.body_file, required=True)
            data = create_comment(client, owner, repo, args.issue, body or "")
        elif args.resource == "comment" and args.action == "update":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            body = _read_body(args.body, args.body_file, required=True)
            data = update_comment(client, owner, repo, args.issue, args.comment_id, body or "")
        elif args.resource == "comment" and args.action == "delete":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = delete_comment(client, owner, repo, args.issue, args.comment_id, args.confirm)
        elif args.resource == "project" and args.action == "draft":
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            body = _read_body(args.body, args.body_file)
            data = create_draft(client, owner, proj_num, args.title, body)
        elif args.resource == "project" and args.action == "link":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            data = link_issue(client, owner, repo, proj_num, args.issue)
        elif args.resource == "project" and args.action == "move":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            data = move_item(client, owner, repo, proj_num, args.issue, args.status)
        elif args.resource == "project" and args.action == "reorder":
            if (args.issue is None) == (args.item_id is None):
                raise CliError(1, "Informe exatamente um entre --issue ou --item-id.")
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            repo = (
                _require_param(args.repo, "--repo", "GH_REPO")
                if args.issue is not None
                else args.repo
            )
            data = reorder_item(
                client,
                owner,
                proj_num,
                issue_number=args.issue,
                item_id=args.item_id,
                after_id=args.after_id,
                repo=repo,
            )
        elif args.resource == "issue" and args.action == "close":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = close_issue(client, owner, repo, args.issue)
        elif args.resource == "issue" and args.action == "link":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = link_sub_issue(client, owner, repo, args.parent, args.issue)
        elif args.resource == "issue" and args.action == "unlink":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = unlink_sub_issue(client, owner, repo, args.parent, args.issue)
        elif args.resource == "issue" and args.action == "get":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = get_issue(client, owner, repo, args.issue)
        elif args.resource == "issue" and args.action == "list":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = list_issues(client, owner, repo, args.state)
        elif args.resource == "project" and args.action == "create":
            data = create_project(client, owner, args.title)
        elif args.resource == "project" and args.action == "update":
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            data = update_project(client, owner, proj_num, args.title)
        elif args.resource == "project" and args.action == "delete":
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            data = delete_project(client, owner, proj_num, args.confirm)
        elif args.resource == "project" and args.action == "get":
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            data = get_project(client, owner, proj_num)
        elif args.resource == "project" and args.action == "list":
            data = list_projects(client, owner)
        elif args.resource == "project" and args.action == "column":
            proj_num = int(_require_param(args.project, "--project", "GH_PROJECT"))
            if args.col_action == "create":
                data = create_column(client, owner, proj_num, args.name)
            elif args.col_action == "update":
                data = update_column(client, owner, proj_num, args.column, args.name)
            elif args.col_action == "delete":
                data = delete_column(client, owner, proj_num, args.column, args.confirm)
            else:
                raise CliError(1, f"Subcomando de coluna não suportado: {args.col_action}")
        elif args.resource == "pr" and args.action == "create":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            body = _read_body(args.body, args.body_file)
            data = create_pr(client, owner, repo, args.title, args.head, args.base, body)
        elif args.resource == "pr" and args.action == "get":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = get_pr(client, owner, repo, args.pr)
        elif args.resource == "pr" and args.action == "list":
            repo = _require_param(args.repo, "--repo", "GH_REPO")
            data = list_prs(client, owner, repo, args.state)
        else:
            raise CliError(1, f"Comando não suportado: {cmd_name}")

        _emit({"ok": True, "command": cmd_name, "data": data})
        return 0
    except AuthError as exc:
        _emit(
            {
                "ok": False,
                "command": cmd_name,
                "error": {"code": 2, "message": sanitize_text(str(exc)), "details": {}},
            }
        )
        return 2
    except CliError as exc:
        _emit(
            {
                "ok": False,
                "command": cmd_name,
                "error": {"code": exc.code, "message": exc.message, "details": exc.details},
            }
        )
        return exc.code
