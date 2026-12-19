#!/usr/bin/env python3
import os
import re
import subprocess
import sys


def get_latest_tag():
    try:
        # Get the latest tag
        result = subprocess.run(
            ["git", "describe", "--tags", "--abbrev=0"],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError:
        print("Error: No git tags found", file=sys.stderr)
        sys.exit(1)


def update_setup_py(version):
    setup_py_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "setup.py")
    with open(setup_py_path, "r") as f:
        content = f.read()

    # Replace version string
    new_content = re.sub(r'version="[^"]*"', f'version="{version}"', content)

    with open(setup_py_path, "w") as f:
        f.write(new_content)


def main():
    # Accept an explicit tag so callers that already resolved one don't depend
    # on the checkout having tags available.
    tag = sys.argv[1] if len(sys.argv) > 1 else get_latest_tag()

    # Extract version number from tag (remove 'v' prefix)
    version = tag.lstrip("v")
    update_setup_py(version)
    print(f"Updated setup.py with version {version}")


if __name__ == "__main__":
    main()
