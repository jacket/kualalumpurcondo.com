#!/usr/bin/env python3
"""Publish this website to a folder in a Sirv account via the Sirv REST API.

Push runs upload files added or changed since SIRV_BASE_SHA and delete files
removed from the repo. Manual runs (or no usable base SHA) upload everything.

Env:
  SIRV_TARGET_DIR     Folder on Sirv, e.g. /kualalumpurcondo (required)
  SIRV_BASE_SHA       Commit before the push (github.event.before), optional
  SIRV_CLIENT_ID      Sirv REST API client ID (not needed for --dry-run)
  SIRV_CLIENT_SECRET  Sirv REST API client secret (not needed for --dry-run)

Usage: deploy_sirv.py [--dry-run]
"""
import json
import mimetypes
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.sirv.com/v2"
EXCLUDE_PREFIXES = (".github/", ".git/")
EXCLUDE_FILES = {"README.md", ".gitignore", ".gitattributes", ".editorconfig"}
mimetypes.add_type("text/css", ".css")
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("application/xml", ".xml")


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def publishable(path):
    if path in EXCLUDE_FILES or path.startswith(EXCLUDE_PREFIXES):
        return False
    return not os.path.basename(path).startswith(".")


def changes():
    """Return (upload, delete) lists of repo-relative paths."""
    base = os.environ.get("SIRV_BASE_SHA", "").strip()
    manual = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
    usable = base and set(base) != {"0"} and not manual
    if usable:
        try:
            git("cat-file", "-e", base + "^{commit}")
        except subprocess.CalledProcessError:
            usable = False
    if not usable:
        files = git("ls-files", "-z").split("\0")
        return sorted(f for f in files if f and publishable(f)), []
    upload, delete = set(), set()
    out = git("diff", "--name-status", "--no-renames", "-z", base, "HEAD").split("\0")
    for status, path in zip(out[0::2], out[1::2]):
        if not path or not publishable(path):
            continue
        (delete if status.startswith("D") else upload).add(path)
    return sorted(upload), sorted(delete)


def request(method, url, token=None, data=None, ctype=None, attempts=4):
    headers = {}
    if token:
        headers["Authorization"] = "Bearer " + token
    if ctype:
        headers["Content-Type"] = ctype
    for i in range(attempts):
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read()
                return json.loads(body) if body.strip().startswith(b"{") else None
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and i < attempts - 1:
                time.sleep(2 ** i * 2)
                continue
            raise SystemExit(f"{method} {url} -> HTTP {e.code}: {e.read()[:300]!r}")
        except urllib.error.URLError as e:
            if i < attempts - 1:
                time.sleep(2 ** i * 2)
                continue
            raise SystemExit(f"{method} {url} -> {e.reason}")


def main():
    dry = "--dry-run" in sys.argv
    target = os.environ.get("SIRV_TARGET_DIR", "").strip().rstrip("/")
    if not target.startswith("/") or target == "":
        raise SystemExit("SIRV_TARGET_DIR must be set to a folder such as /kualalumpurcondo")
    if not os.path.isfile("index.html"):
        raise SystemExit("index.html not found: run from the repository root")

    upload, delete = changes()
    print(f"Target: {target}  |  upload {len(upload)}  |  delete {len(delete)}")
    for f in upload:
        print("  + " + f)
    for f in delete:
        print("  - " + f)
    if dry:
        return

    cid, secret = os.environ.get("SIRV_CLIENT_ID"), os.environ.get("SIRV_CLIENT_SECRET")
    if not cid or not secret:
        raise SystemExit("SIRV_CLIENT_ID and SIRV_CLIENT_SECRET are required")
    auth = request("POST", API + "/token",
                   data=json.dumps({"clientId": cid, "clientSecret": secret}).encode(),
                   ctype="application/json")
    token = auth["token"]

    for f in upload:
        remote = f"{target}/{f}"
        ctype = mimetypes.guess_type(f)[0] or "application/octet-stream"
        with open(f, "rb") as fh:
            request("POST", API + "/files/upload?filename=" + urllib.parse.quote(remote),
                    token=token, data=fh.read(), ctype=ctype)
        print("uploaded " + remote)
    for f in delete:
        remote = f"{target}/{f}"
        request("POST", API + "/files/delete?filename=" + urllib.parse.quote(remote), token=token)
        print("deleted  " + remote)
    print("Done.")


if __name__ == "__main__":
    main()
