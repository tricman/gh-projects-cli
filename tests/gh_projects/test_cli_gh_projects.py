"""Testes unitários offline para CLI GitHub Projects (EP-06)."""

from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
import urllib.error
import urllib.request
from email.message import Message
from unittest.mock import MagicMock, patch

from scripts.gh_projects.cli import MAX_BODY_BYTES, main
from scripts.gh_projects.http_client import CliError, GitHubHttpClient, SafeRedirectHandler
from scripts.gh_projects.sanitizer import sanitize_text


def _mock_response(payload: dict) -> MagicMock:
    cm = MagicMock()
    cm.read.return_value = json.dumps(payload).encode("utf-8")
    cm.__enter__.return_value = cm
    cm.__exit__.return_value = False
    return cm


def _http_error(
    code: int, body: str = "", headers: dict[str, str] | None = None
) -> urllib.error.HTTPError:
    msg = Message()
    for k, v in (headers or {}).items():
        msg[k] = v
    return urllib.error.HTTPError(
        url="https://api.github.com/graphql",
        code=code,
        msg="Error",
        hdrs=msg,
        fp=io.BytesIO(body.encode("utf-8")),
    )


class TestCliGhProjects(unittest.TestCase):
    def setUp(self) -> None:
        self._env_backup = dict(os.environ)
        os.environ["GITHUB_TOKEN"] = "ghp_secretTokenValue1234567890"
        os.environ.pop("GH_OWNER", None)
        os.environ.pop("GH_REPO", None)
        os.environ.pop("GH_PROJECT", None)

    def tearDown(self) -> None:
        os.environ.clear()
        os.environ.update(self._env_backup)

    def _run_cli(self, argv: list[str]) -> tuple[int, dict]:
        buf = io.StringIO()
        with patch("sys.stdout", buf):
            code = main(argv)
        out = buf.getvalue().strip()
        return code, json.loads(out) if out else {}

    def test_ca001_create_sub_issue_with_parent_prevalidation(self) -> None:
        with patch.object(GitHubHttpClient, "request_json") as mock_req:
            mock_req.side_effect = [
                {"id": 100, "number": 61},
                {"id": 200, "number": 62},
                {"id": 200},
            ]
            code, resp = self._run_cli(
                [
                    "issue",
                    "create",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--title",
                    "Sub",
                    "--parent",
                    "61",
                ]
            )
            self.assertEqual(code, 0)
            self.assertTrue(resp["ok"])
            self.assertEqual(mock_req.call_count, 3)
            self.assertEqual(mock_req.call_args_list[2].args[2], {"sub_issue_id": 200})

    def test_ca002_create_sub_issue_parent_not_found(self) -> None:
        with patch.object(GitHubHttpClient, "request_json") as mock_req:
            mock_req.side_effect = CliError(
                3, "Recurso não encontrado na API do GitHub (HTTP 404)."
            )
            code, resp = self._run_cli(
                [
                    "issue",
                    "create",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--title",
                    "Sub",
                    "--parent",
                    "99999",
                ]
            )
            self.assertEqual(code, 1)
            self.assertFalse(resp["ok"])

    def test_ca003_update_issue_preserves_hierarchy(self) -> None:
        with patch.object(
            GitHubHttpClient, "request_json", return_value={"number": 62, "state": "closed"}
        ) as mock_req:
            code, resp = self._run_cli(
                [
                    "issue",
                    "update",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--issue",
                    "62",
                    "--state",
                    "closed",
                    "--labels",
                    "P1",
                ]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["state"], "closed")
            mock_req.assert_called_once()

    def test_ca004_create_project_draft(self) -> None:
        with patch.object(GitHubHttpClient, "graphql") as mock_gql:
            mock_gql.side_effect = [
                {
                    "repositoryOwner": {
                        "projectV2": {
                            "id": "PVT_1",
                            "fields": {"pageInfo": {"hasNextPage": False}, "nodes": []},
                        }
                    }
                },
                {"addProjectV2DraftIssue": {"projectItem": {"id": "PVTI_1"}}},
            ]
            code, resp = self._run_cli(
                ["project", "draft", "--owner", "tricman", "--project", "5", "--title", "Idea"]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["projectItem"]["id"], "PVTI_1")

    def test_ca005_project_move_resolves_item_id(self) -> None:
        with (
            patch.object(GitHubHttpClient, "graphql") as mock_gql,
            patch.object(GitHubHttpClient, "request_json", return_value={"node_id": "I_kwDO123"}),
        ):
            proj_data = {
                "repositoryOwner": {
                    "projectV2": {
                        "id": "PVT_1",
                        "fields": {
                            "pageInfo": {"hasNextPage": False},
                            "nodes": [
                                {
                                    "id": "PVTSSF_1",
                                    "name": "Status",
                                    "options": [{"id": "OPT_1", "name": "In Progress"}],
                                }
                            ],
                        },
                    }
                }
            }
            mock_gql.side_effect = [
                proj_data,
                proj_data,
                {"addProjectV2ItemById": {"item": {"id": "PVTI_99"}}},
                {"updateProjectV2ItemFieldValue": {"projectV2Item": {"id": "PVTI_99"}}},
            ]
            code, resp = self._run_cli(
                [
                    "project",
                    "move",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--project",
                    "5",
                    "--issue",
                    "62",
                    "--status",
                    "In Progress",
                ]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["projectV2Item"]["id"], "PVTI_99")

    def test_ca006_project_move_invalid_column(self) -> None:
        with patch.object(GitHubHttpClient, "graphql") as mock_gql:
            mock_gql.return_value = {
                "repositoryOwner": {
                    "projectV2": {
                        "id": "PVT_1",
                        "fields": {
                            "pageInfo": {"hasNextPage": False},
                            "nodes": [
                                {
                                    "id": "PVTSSF_1",
                                    "name": "Status",
                                    "options": [{"id": "OPT_1", "name": "Backlog"}],
                                }
                            ],
                        },
                    }
                }
            }
            code, resp = self._run_cli(
                [
                    "project",
                    "move",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--project",
                    "5",
                    "--issue",
                    "62",
                    "--status",
                    "Inexistente",
                ]
            )
            self.assertEqual(code, 1)
            self.assertEqual(resp["error"]["details"]["valid_columns"], ["Backlog"])

    def test_ca007_and_403_disambiguation_and_graphql_errors(self) -> None:
        client_pat = GitHubHttpClient(token="ghp_secretTokenValue1234567890", via_gh_cli=False)
        with patch.object(
            client_pat._opener, "open", side_effect=_http_error(403, "Forbidden", {})
        ):
            with self.assertRaises(CliError) as ctx:
                client_pat.request_json("GET", "https://api.github.com/user")
            self.assertEqual(ctx.exception.code, 2)
            self.assertIn("GITHUB_TOKEN", ctx.exception.message)

        with patch.object(
            client_pat._opener,
            "open",
            side_effect=_http_error(429, "Rate limit", {"Retry-After": "60"}),
        ):
            with self.assertRaises(CliError) as ctx_rl:
                client_pat.request_json("GET", "https://api.github.com/user")
            self.assertEqual(ctx_rl.exception.code, 3)

        with patch.object(
            client_pat,
            "request_json",
            return_value={"errors": [{"type": "INSUFFICIENT_SCOPES", "message": "needs project"}]},
        ):
            with self.assertRaises(CliError) as ctx_gql:
                client_pat.graphql("query{}", {})
            self.assertEqual(ctx_gql.exception.code, 2)

    def test_ca008_ca009_comment_crud_and_confirm_guard(self) -> None:
        with patch.object(GitHubHttpClient, "request_json", return_value={"id": 100}) as mock_req:
            code, _ = self._run_cli(
                [
                    "comment",
                    "create",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--issue",
                    "62",
                    "--body",
                    "Olá",
                ]
            )
            self.assertEqual(code, 0)
            mock_req.assert_called_once()

        # Sem --confirm deve abortar pré-rede (exit code 1)
        with patch.object(GitHubHttpClient, "request_json") as mock_req:
            code, _ = self._run_cli(
                [
                    "comment",
                    "delete",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--issue",
                    "62",
                    "--comment-id",
                    "100",
                ]
            )
            self.assertEqual(code, 1)
            mock_req.assert_not_called()

        # comment_id 404 -> exit code 3
        with patch.object(GitHubHttpClient, "request_json", side_effect=CliError(3, "HTTP 404")):
            code, _ = self._run_cli(
                [
                    "comment",
                    "delete",
                    "--owner",
                    "tricman",
                    "--repo",
                    "megachecker-v3",
                    "--issue",
                    "62",
                    "--comment-id",
                    "999",
                    "--confirm",
                ]
            )
            self.assertEqual(code, 3)

    def test_ca010_sanitizer_and_redirect_handler(self) -> None:
        raw = "Erro com ghp_secretTokenValue1234567890, ghu_abc1234567890, ghr_xyz1234567890 e Authorization: Bearer mytoken"
        cleaned = sanitize_text(raw)
        self.assertNotIn("ghp_secretTokenValue1234567890", cleaned)
        self.assertNotIn("ghu_abc1234567890", cleaned)
        self.assertNotIn("ghr_xyz1234567890", cleaned)
        self.assertNotIn("mytoken", cleaned)

        handler = SafeRedirectHandler()
        req = urllib.request.Request(
            "https://api.github.com/test", headers={"Authorization": "Bearer secret"}
        )
        new_req = handler.redirect_request(
            req, None, 302, "Found", {}, "https://objects.githubusercontent.com/file"
        )
        self.assertIsNotNone(new_req)
        self.assertNotIn("Authorization", new_req.headers)

    def test_rn001_missing_flags_and_bounded_read_and_gh_fallback(self) -> None:
        code, _ = self._run_cli(["issue", "create", "--title", "Sem owner"])
        self.assertEqual(code, 1)

        with tempfile.NamedTemporaryFile(delete=False) as tf:
            tf.write(b"a" * (MAX_BODY_BYTES + 10))
            path = tf.name
        try:
            code, _ = self._run_cli(
                [
                    "issue",
                    "create",
                    "--owner",
                    "tricman",
                    "--repo",
                    "r",
                    "--title",
                    "Big",
                    "--body-file",
                    path,
                ]
            )
            self.assertEqual(code, 1)
        finally:
            os.unlink(path)

        os.environ.pop("GITHUB_TOKEN", None)
        with patch("subprocess.run", side_effect=FileNotFoundError("gh not found")):
            code, resp = self._run_cli(
                ["issue", "create", "--owner", "tricman", "--repo", "r", "--title", "No gh"]
            )
            self.assertEqual(code, 2)
            self.assertFalse(resp["ok"])

    def test_ca011_project_crud_and_confirm_guard(self) -> None:
        with patch.object(GitHubHttpClient, "graphql") as mock_gql:
            code, _ = self._run_cli(["project", "delete", "--owner", "tricman", "--project", "5"])
            self.assertEqual(code, 1)
            mock_gql.assert_not_called()

        with patch.object(
            GitHubHttpClient,
            "graphql",
            side_effect=[
                {"repositoryOwner": {"id": "O_1"}},
                {"createProjectV2": {"projectV2": {"number": 9}}},
            ],
        ):
            code, resp = self._run_cli(
                ["project", "create", "--owner", "tricman", "--title", "Novo Proj"]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["projectV2"]["number"], 9)

    def test_ca012_project_column_crud_and_confirm_guard(self) -> None:
        with patch.object(GitHubHttpClient, "graphql") as mock_gql:
            code, _ = self._run_cli(
                [
                    "project",
                    "column",
                    "delete",
                    "--owner",
                    "tricman",
                    "--project",
                    "5",
                    "--column",
                    "Todo",
                ]
            )
            self.assertEqual(code, 1)
            mock_gql.assert_not_called()

        proj_resp = {
            "repositoryOwner": {
                "projectV2": {
                    "id": "P_1",
                    "fields": {
                        "nodes": [
                            {
                                "id": "F_1",
                                "name": "Status",
                                "options": [{"id": "OPT_1", "name": "Todo"}],
                            }
                        ]
                    },
                }
            }
        }
        with patch.object(
            GitHubHttpClient,
            "graphql",
            side_effect=[proj_resp, {"updateProjectV2Field": {"projectV2Field": {"id": "F_1"}}}],
        ):
            code, resp = self._run_cli(
                [
                    "project",
                    "column",
                    "create",
                    "--owner",
                    "tricman",
                    "--project",
                    "5",
                    "--name",
                    "Review",
                ]
            )
            self.assertEqual(code, 0)
            self.assertTrue(resp["ok"])

    def test_ca013_issue_close(self) -> None:
        with patch.object(
            GitHubHttpClient, "request_json", return_value={"number": 10, "state": "closed"}
        ):
            code, resp = self._run_cli(
                ["issue", "close", "--owner", "tricman", "--repo", "r", "--issue", "10"]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["state"], "closed")

    def test_ca014_pr_create(self) -> None:
        with patch.object(
            GitHubHttpClient, "request_json", return_value={"number": 42, "title": "Feat PR"}
        ):
            code, resp = self._run_cli(
                [
                    "pr",
                    "create",
                    "--owner",
                    "tricman",
                    "--repo",
                    "r",
                    "--title",
                    "Feat PR",
                    "--head",
                    "feat/x",
                ]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["number"], 42)

    def test_ca015_issue_link_unlink(self) -> None:
        with patch.object(
            GitHubHttpClient, "request_json", side_effect=[{"id": 999}, {"linked": True}]
        ):
            code, resp = self._run_cli(
                [
                    "issue",
                    "link",
                    "--owner",
                    "tricman",
                    "--repo",
                    "r",
                    "--parent",
                    "1",
                    "--issue",
                    "2",
                ]
            )
            self.assertEqual(code, 0)
            self.assertTrue(resp["ok"])

        with patch.object(GitHubHttpClient, "request_json", side_effect=[{"id": 999}, {}]):
            code, resp = self._run_cli(
                [
                    "issue",
                    "unlink",
                    "--owner",
                    "tricman",
                    "--repo",
                    "r",
                    "--parent",
                    "1",
                    "--issue",
                    "2",
                ]
            )
            self.assertEqual(code, 0)
            self.assertTrue(resp["data"]["unlinked"])

    def test_ca016_get_and_list_commands(self) -> None:
        with patch.object(GitHubHttpClient, "request_json", return_value=[{"number": 1}]):
            code, resp = self._run_cli(["pr", "list", "--owner", "tricman", "--repo", "r"])
            self.assertEqual(code, 0)
            self.assertEqual(len(resp["data"]), 1)

        with patch.object(
            GitHubHttpClient,
            "graphql",
            return_value={"repositoryOwner": {"projectsV2": {"nodes": [{"number": 5}]}}},
        ):
            code, resp = self._run_cli(["project", "list", "--owner", "tricman"])
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"][0]["number"], 5)

    def _mock_reorder_graphql(self, items: list[dict[str, object]]) -> object:
        def _graphql(query: str, variables: dict[str, object] | None = None) -> dict[str, object]:
            if "projectV2(number:" in query:
                return {"repositoryOwner": {"projectV2": {"id": "PVT_1", "fields": {"nodes": []}}}}
            if "items(first: 100" in query:
                return {
                    "node": {
                        "items": {
                            "pageInfo": {"hasNextPage": False, "endCursor": None},
                            "nodes": items,
                        }
                    }
                }
            if "updateProjectV2ItemPosition" in query:
                self.assertNotIn("addProjectV2ItemById", query)
                return {
                    "updateProjectV2ItemPosition": {
                        "items": {"nodes": [{"id": (variables or {}).get("itemId")}]}
                    }
                }
            raise AssertionError(f"Unexpected query: {query}")

        return _graphql

    def test_ca017_project_reorder_top(self) -> None:
        items = [
            {
                "id": "PVTI_1",
                "content": {"number": 10, "repository": {"name": "r"}},
                "fieldValueByName": {"name": "Todo"},
            },
        ]
        with patch.object(
            GitHubHttpClient, "graphql", side_effect=self._mock_reorder_graphql(items)
        ):
            code, resp = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--project",
                    "6",
                    "--item-id",
                    "PVTI_1",
                ]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["item_id"], "PVTI_1")
            self.assertIsNone(resp["data"]["after_id"])
            self.assertEqual(resp["data"]["status"], "Todo")

    def test_ca018_project_reorder_after_item(self) -> None:
        items = [
            {
                "id": "PVTI_1",
                "content": {"number": 10, "repository": {"name": "r"}},
                "fieldValueByName": {"name": "In Progress"},
            },
            {
                "id": "PVTI_2",
                "content": {"number": 11, "repository": {"name": "r"}},
                "fieldValueByName": {"name": "In Progress"},
            },
        ]
        with patch.object(
            GitHubHttpClient, "graphql", side_effect=self._mock_reorder_graphql(items)
        ):
            code, resp = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--project",
                    "6",
                    "--item-id",
                    "PVTI_1",
                    "--after-id",
                    "PVTI_2",
                ]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["after_id"], "PVTI_2")

    def test_ca019_project_reorder_via_issue_no_add(self) -> None:
        items = [
            {
                "id": "PVTI_10",
                "content": {"number": 42, "repository": {"name": "r"}},
                "fieldValueByName": {"name": "Todo"},
            },
        ]
        with patch.object(
            GitHubHttpClient, "graphql", side_effect=self._mock_reorder_graphql(items)
        ):
            code, resp = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--repo",
                    "r",
                    "--project",
                    "6",
                    "--issue",
                    "42",
                ]
            )
            self.assertEqual(code, 0)
            self.assertEqual(resp["data"]["item_id"], "PVTI_10")

    def test_ca020_project_reorder_column_mismatch_and_self(self) -> None:
        items = [
            {
                "id": "PVTI_1",
                "content": {"number": 10, "repository": {"name": "r"}},
                "fieldValueByName": {"name": "Todo"},
            },
            {
                "id": "PVTI_2",
                "content": {"number": 11, "repository": {"name": "r"}},
                "fieldValueByName": {"name": "Done"},
            },
        ]
        with patch.object(
            GitHubHttpClient, "graphql", side_effect=self._mock_reorder_graphql(items)
        ):
            code, _ = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--project",
                    "6",
                    "--item-id",
                    "PVTI_1",
                    "--after-id",
                    "PVTI_2",
                ]
            )
            self.assertEqual(code, 1)

            code_self, _ = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--project",
                    "6",
                    "--item-id",
                    "PVTI_1",
                    "--after-id",
                    "PVTI_1",
                ]
            )
            self.assertEqual(code_self, 1)

            code_unlinked, _ = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--repo",
                    "r",
                    "--project",
                    "6",
                    "--issue",
                    "999",
                ]
            )
            self.assertEqual(code_unlinked, 1)

        with patch.dict("os.environ", {"GH_REPO": ""}, clear=False):
            code_no_repo, _ = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--project",
                    "6",
                    "--issue",
                    "10",
                ]
            )
            self.assertEqual(code_no_repo, 1)

    def test_ca021_project_reorder_xor_validation(self) -> None:
        code_both, _ = self._run_cli(
            [
                "project",
                "reorder",
                "--owner",
                "tricman",
                "--repo",
                "r",
                "--project",
                "6",
                "--issue",
                "10",
                "--item-id",
                "PVTI_1",
            ]
        )
        self.assertEqual(code_both, 1)

        code_none, _ = self._run_cli(
            [
                "project",
                "reorder",
                "--owner",
                "tricman",
                "--project",
                "6",
            ]
        )
        self.assertEqual(code_none, 1)

        items = [
            {
                "id": "PVTI_1",
                "content": {"number": 10, "repository": {"name": "r"}},
                "fieldValueByName": {"name": "Todo"},
            },
        ]
        with patch.object(
            GitHubHttpClient, "graphql", side_effect=self._mock_reorder_graphql(items)
        ):
            code_missing_after, _ = self._run_cli(
                [
                    "project",
                    "reorder",
                    "--owner",
                    "tricman",
                    "--project",
                    "6",
                    "--item-id",
                    "PVTI_1",
                    "--after-id",
                    "PVTI_999",
                ]
            )
            self.assertEqual(code_missing_after, 1)


if __name__ == "__main__":
    unittest.main()
