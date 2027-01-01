"""Pure HTML byte transformation. Unknown legacy references stop publication."""
import re

REPO = b"https://github.com/hashburst/node-installer"
SOURCE = b"6a53ee0cfe6a5b24ed26312739bc936d6463b6b4"
TARGET = b"0a5587346ea01c4a636a6d48a0e72d5735ac4de2"
GUIDE = REPO+b"/blob/"+TARGET+b"/docs/operations/INSTALLER-v2.2.3-PRODUCTIVE.md"
OLD = b"v2.2.0"
NEW = b"v2.2.3"
OLD_RELEASE = REPO+b"/releases/tag/"+OLD
NEW_RELEASE = REPO+b"/releases/tag/"+NEW
NAV = b'<a class="navlink" href="/hashburst/mining.php">Mining Operations</a>'
LINK = b'<a class="navlink" href="/hashburst/node-guide/">Node guide</a>'
ASSETS = {
    b"RELEASE-ASSETS-SHA256-v2.2.0.txt": b"SHA256SUMS",
    b"RELEASE-MANIFEST-v2.2.0.txt": b"manifest.json",
    b"RELEASE-PROVENANCE-v2.2.0.txt": b"provenance.json",
    b"SHA256SUMS-v2.2.0.txt": b"SHA256SUMS",
}


def update_release(raw, portal=False):
    """Update a single, identified v2.2.0 release surface, preserving the rest."""
    if OLD not in raw and SOURCE not in raw:
        return raw
    if OLD_RELEASE not in raw or b"Node Installer" not in raw or b"\0" in raw:
        raise ValueError("unrecognized release section")
    if re.search(rb"(?<![a-fA-F0-9])[a-fA-F0-9]{64}(?![a-fA-F0-9])", raw):
        raise ValueError("review embedded digests")
    for filename, replacement in ASSETS.items():
        raw = raw.replace(REPO+b"/releases/download/"+OLD+b"/"+filename,
                          REPO+b"/releases/download/"+NEW+b"/"+replacement)
    raw = raw.replace(OLD_RELEASE, NEW_RELEASE).replace(SOURCE, TARGET)
    for branch in [OLD, b"main", TARGET]:
        raw = raw.replace(REPO+b"/blob/"+branch+b"/docs/INSTALL-v2.2.0.md",
                          b"/hashburst/node-guide/" if portal else b"/node-guide/")
    raw = raw.replace(b"sha256sum -c SHA256SUMS-v2.2.0.txt", b"sha256sum -c SHA256SUMS")
    raw = re.sub(rb"(?<![A-Za-z0-9_./-])v2\.2\.0(?![A-Za-z0-9_/-]|\.\w)", NEW, raw)
    if OLD in raw or b"2.2.0" in raw or b"install.sh" in raw:
        raise ValueError("review unrecognized legacy instructions")
    return raw


def portal_navigation(raw):
    if LINK in raw:
        return raw
    if raw.count(NAV) != 1 or raw.count(b'id="nav-tep"') != 1:
        raise ValueError("unexpected portal navigation")
    return raw.replace(NAV, NAV+b"\n    "+LINK)
