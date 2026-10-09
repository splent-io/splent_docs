"""The e2e runner never removes a volume that an e2e run did not create.

The tutorials use fixed names (my_first_app_*), and so does the workspace's
own my_first_app. --clean-conflicts used to remove every matching volume,
which could delete that product's database.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "e2e"))

import docker  # noqa: E402

C = ["my_first_app_web", "splent_cli_container"]
V = ["my_first_app_dev_my_first_app_db_data"]


def test_a_kept_e2e_runs_resources_are_removed():
    assert docker.plan_cleanup(C, V, Path("/runs/e2e_1"), False) == (C, V, [])


def test_foreign_resources_block_the_run_without_the_flag():
    assert docker.plan_cleanup(C, V, None, False) == ([], [], C + V)


def test_the_flag_never_removes_a_foreign_volume():
    containers, volumes, refused = docker.plan_cleanup(C, V, None, True)
    assert volumes == []
    assert refused == V


def test_the_flag_removes_foreign_containers_when_no_volume_is_in_the_way():
    assert docker.plan_cleanup(C, [], None, True) == (C, [], [])
