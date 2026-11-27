"""Check that a release wheel contains Python code and matches its tag."""

from argparse import ArgumentParser
from email.parser import BytesParser
from pathlib import Path
from zipfile import BadZipFile, ZipFile


def check_release_wheel(wheel: Path, tag: str) -> None:
    with ZipFile(wheel) as archive:
        files = archive.namelist()
        if not any(
            name.endswith((".py", ".so", ".pyd"))
            and not name.split("/", 1)[0].endswith(".dist-info")
            for name in files
        ):
            raise ValueError("The release wheel has no Python modules or extensions.")

        metadata_files = [
            name for name in files if name.endswith(".dist-info/METADATA")
        ]
        if len(metadata_files) != 1:
            raise ValueError("The release wheel must contain one METADATA file.")
        metadata = BytesParser().parsebytes(archive.read(metadata_files[0]))

    if metadata["Name"] != "openquantum" or not metadata["Version"]:
        raise ValueError("The release wheel must declare openquantum and its version.")

    expected_tag = f"v{metadata['Version']}"
    if tag != expected_tag:
        raise ValueError(f"Expected release tag {expected_tag}, got {tag}.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("wheel", type=Path)
    parser.add_argument("tag")
    args = parser.parse_args()
    try:
        check_release_wheel(args.wheel, args.tag)
    except (ValueError, BadZipFile) as exc:
        parser.error(str(exc))
