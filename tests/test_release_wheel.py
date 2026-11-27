from zipfile import ZipFile

import pytest

from scripts.check_release_wheel import check_release_wheel


@pytest.fixture
def wheel(tmp_path):
    path = tmp_path / "openquantum-0.0.5-py3-none-any.whl"
    with ZipFile(path, "w") as archive:
        archive.writestr(
            "openquantum-0.0.5.dist-info/METADATA",
            "Name: openquantum\nVersion: 0.0.5\n",
        )
    return path


def test_metadata_only_wheel_is_rejected(wheel):
    with pytest.raises(ValueError, match="no Python modules"):
        check_release_wheel(wheel, "v0.0.5")


def test_release_tag_must_match_wheel_version(wheel):
    with ZipFile(wheel, "a") as archive:
        archive.writestr("openquantum/__init__.py", "")

    with pytest.raises(ValueError, match="Expected release tag v0.0.5"):
        check_release_wheel(wheel, "v0.0.6")
    check_release_wheel(wheel, "v0.0.5")
