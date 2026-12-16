from .base import ModuleTestBase
from iukbot.test.worker import HTTPSERVER_HOSTPORT, HTTPSERVER_URL


class TestGitlab_OnPrem(ModuleTestBase):
    targets = [HTTPSERVER_URL]
    modules_overrides = ["gitlab_onprem", "http"]
    config_overrides = {"modules": {"gitlab_onprem": {"api_key": "asdf"}}}

    async def setup_before_prep(self, module_test):
        module_test.httpserver.expect_request("/").respond_with_data(headers={"X-Gitlab-Meta": "asdf"})
        module_test.httpserver.expect_request(
            "/api/v4/projects", query_string="simple=true", headers={"Authorization": "Bearer asdf"}
        ).respond_with_json(
            [
                {
                    "id": 33,
                    "description": None,
                    "name": "iukbot",
                    "name_with_namespace": "iukbot / IUKBOT",
                    "path": "iukbot",
                    "path_with_namespace": "iukbotgroup/iukbot",
                    "created_at": "2023-09-07T15:14:05.540Z",
                    "default_branch": "master",
                    "tag_list": [],
                    "topics": [],
                    "ssh_url_to_repo": f"git@{HTTPSERVER_HOSTPORT}:iukbot/iukbot.git",
                    "http_url_to_repo": f"{HTTPSERVER_URL}/iukbotgroup/iukbot.git",
                    "web_url": f"{HTTPSERVER_URL}/iukbotgroup/iukbot",
                    "readme_url": f"{HTTPSERVER_URL}/iukbotgroup/iukbot/-/blob/master/README.md",
                    "forks_count": 0,
                    "avatar_url": None,
                    "star_count": 1,
                    "last_activity_at": "2024-03-11T19:13:20.691Z",
                    "namespace": {
                        "id": 9,
                        "name": "iukbotgroup",
                        "path": "iukbotgroup",
                        "kind": "group",
                        "full_path": "iukbotgroup",
                        "parent_id": None,
                        "avatar_url": "/uploads/-/system/group/avatar/9/index.png",
                        "web_url": f"{HTTPSERVER_URL}/groups/iukbotgroup",
                    },
                },
            ],
        )
        module_test.httpserver.expect_request(
            "/api/v4/groups", query_string="simple=true", headers={"Authorization": "Bearer asdf"}
        ).respond_with_json(
            [
                {
                    "id": 9,
                    "web_url": f"{HTTPSERVER_URL}/groups/iukbotgroup",
                    "name": "iukbotgroup",
                    "path": "iukbotgroup",
                    "description": "OSINT automation for hackers.",
                    "visibility": "public",
                    "share_with_group_lock": False,
                    "require_two_factor_authentication": False,
                    "two_factor_grace_period": 48,
                    "project_creation_level": "developer",
                    "auto_devops_enabled": None,
                    "subgroup_creation_level": "owner",
                    "emails_disabled": False,
                    "emails_enabled": True,
                    "mentions_disabled": None,
                    "lfs_enabled": True,
                    "math_rendering_limits_enabled": True,
                    "lock_math_rendering_limits_enabled": False,
                    "default_branch_protection": 2,
                    "default_branch_protection_defaults": {
                        "allowed_to_push": [{"access_level": 30}],
                        "allow_force_push": True,
                        "allowed_to_merge": [{"access_level": 30}],
                    },
                    "avatar_url": f"{HTTPSERVER_URL}/uploads/-/system/group/avatar/9/index.png",
                    "request_access_enabled": False,
                    "full_name": "iukbotgroup",
                    "full_path": "iukbotgroup",
                    "created_at": "2018-05-15T14:31:12.027Z",
                    "parent_id": None,
                    "organization_id": 1,
                    "shared_runners_setting": "enabled",
                    "ldap_cn": None,
                    "ldap_access": None,
                    "marked_for_deletion_on": None,
                    "wiki_access_level": "enabled",
                }
            ]
        )
        module_test.httpserver.expect_request(
            "/api/v4/groups/iukbotgroup/projects", query_string="simple=true", headers={"Authorization": "Bearer asdf"}
        ).respond_with_json(
            [
                {
                    "id": 33,
                    "description": None,
                    "name": "iukbot2",
                    "name_with_namespace": "iukbotgroup / iukbot2",
                    "path": "iukbot2",
                    "path_with_namespace": "iukbotgroup/iukbot2",
                    "created_at": "2023-09-07T15:14:05.540Z",
                    "default_branch": "master",
                    "tag_list": [],
                    "topics": [],
                    "ssh_url_to_repo": "git@blacklanternsecurity.com:bbotgroup/bbot2.git",
                    "http_url_to_repo": f"{HTTPSERVER_URL}/iukbotgroup/iukbot2.git",
                    "web_url": f"{HTTPSERVER_URL}/iukbotgroup/iukbot2",
                    "readme_url": f"{HTTPSERVER_URL}/iukbotgroup/iukbot2/-/blob/master/README.md",
                    "forks_count": 0,
                    "avatar_url": None,
                    "star_count": 1,
                    "last_activity_at": "2024-03-11T19:13:20.691Z",
                    "namespace": {
                        "id": 9,
                        "name": "iukbotgroup",
                        "path": "iukbotgroup",
                        "kind": "group",
                        "full_path": "iukbotgroup",
                        "parent_id": None,
                        "avatar_url": "/uploads/-/system/group/avatar/9/index.png",
                        "web_url": f"{HTTPSERVER_URL}/groups/iukbotgroup",
                    },
                },
            ]
        )
        module_test.httpserver.expect_request(
            "/api/v4/users/iukbotgroup/projects", query_string="simple=true", headers={"Authorization": "Bearer asdf"}
        ).respond_with_json(
            [
                {
                    "id": 33,
                    "description": None,
                    "name": "iukbot3",
                    "name_with_namespace": "iukbotgroup / iukbot3",
                    "path": "iukbot3",
                    "path_with_namespace": "iukbotgroup/iukbot3",
                    "created_at": "2023-09-07T15:14:05.540Z",
                    "default_branch": "master",
                    "tag_list": [],
                    "topics": [],
                    "ssh_url_to_repo": "git@blacklanternsecurity.com:bbotgroup/bbot3.git",
                    "http_url_to_repo": f"{HTTPSERVER_URL}/iukbotgroup/iukbot3.git",
                    "web_url": f"{HTTPSERVER_URL}/iukbotgroup/iukbot3",
                    "readme_url": f"{HTTPSERVER_URL}/iukbotgroup/iukbot3/-/blob/master/README.md",
                    "forks_count": 0,
                    "avatar_url": None,
                    "star_count": 1,
                    "last_activity_at": "2024-03-11T19:13:20.691Z",
                    "namespace": {
                        "id": 9,
                        "name": "iukbotgroup",
                        "path": "iukbotgroup",
                        "kind": "group",
                        "full_path": "iukbotgroup",
                        "parent_id": None,
                        "avatar_url": "/uploads/-/system/group/avatar/9/index.png",
                        "web_url": f"{HTTPSERVER_URL}/groups/iukbotgroup",
                    },
                },
            ]
        )

    def check(self, module_test, events):
        assert 1 == len(
            [
                e
                for e in events
                if e.type == "TECHNOLOGY"
                and e.data["technology"] == "gitlab"
                and e.data["url"] == f"{HTTPSERVER_URL}/"
            ]
        )
        assert 1 == len(
            [
                e
                for e in events
                if e.type == "SOCIAL"
                and e.data["platform"] == "gitlab"
                and e.data["profile_name"] == "iukbotgroup"
                and e.data["url"] == f"{HTTPSERVER_URL}/iukbotgroup"
                and str(e.module) == "gitlab_onprem"
            ]
        )
        assert 1 == len(
            [
                e
                for e in events
                if e.type == "CODE_REPOSITORY"
                and "git" in e.tags
                and e.data["url"] == f"{HTTPSERVER_URL}/iukbotgroup/iukbot"
            ]
        )
        assert 1 == len(
            [
                e
                for e in events
                if e.type == "CODE_REPOSITORY"
                and "git" in e.tags
                and e.data["url"] == f"{HTTPSERVER_URL}/iukbotgroup/iukbot2"
            ]
        )
        assert 1 == len(
            [
                e
                for e in events
                if e.type == "CODE_REPOSITORY"
                and "git" in e.tags
                and e.data["url"] == f"{HTTPSERVER_URL}/iukbotgroup/iukbot3"
            ]
        )
