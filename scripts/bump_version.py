#!/usr/bin/env python3
"""
Version bumping script for codibox package.

Usage:
    python scripts/bump_version.py patch   # 1.1.0 -> 1.1.1
    python scripts/bump_version.py minor   # 1.1.0 -> 1.2.0
    python scripts/bump_version.py major   # 1.1.0 -> 2.0.0
    python scripts/bump_version.py 1.2.3  # Set to specific version
"""

import re
import sys
from pathlib import Path

def get_current_version():
    """Extract current version from setup.py"""
    setup_py = Path(__file__).parent.parent / "setup.py"
    content = setup_py.read_text()
    match = re.search(r'version=["\']([^"\']+)["\']', content)
    if match:
        return match.group(1)
    raise ValueError("Could not find version in setup.py")

def update_version(new_version):
    """Update version in setup.py"""
    setup_py = Path(__file__).parent.parent / "setup.py"
    content = setup_py.read_text()
    content = re.sub(
        r'version=["\']([^"\']+)["\']',
        f'version="{new_version}"',
        content
    )
    setup_py.write_text(content)
    print(f"✅ Updated setup.py to version {new_version}")

def bump_version(current_version, bump_type):
    """Calculate new version based on bump type"""
    parts = [int(x) for x in current_version.split('.')]
    
    if bump_type == 'major':
        return f"{parts[0] + 1}.0.0"
    elif bump_type == 'minor':
        return f"{parts[0]}.{parts[1] + 1}.0"
    elif bump_type == 'patch':
        return f"{parts[0]}.{parts[1]}.{parts[2] + 1}"
    else:
        # Assume it's a specific version
        if re.match(r'^\d+\.\d+\.\d+$', bump_type):
            return bump_type
        else:
            raise ValueError(f"Invalid version or bump type: {bump_type}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/bump_version.py [patch|minor|major|X.Y.Z]")
        sys.exit(1)
    
    bump_type = sys.argv[1]
    current_version = get_current_version()
    print(f"Current version: {current_version}")
    
    new_version = bump_version(current_version, bump_type)
    print(f"New version: {new_version}")
    
    update_version(new_version)
    
    print(f"\n📝 Next steps:")
    print(f"1. Review changes: git diff setup.py")
    print(f"2. Commit: git commit -am 'Bump version to {new_version}'")
    print(f"3. Tag: git tag -a v{new_version} -m 'Release v{new_version}'")
    print(f"4. Push: git push && git push --tags")

if __name__ == "__main__":
    main()
