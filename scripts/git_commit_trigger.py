#!/usr/bin/env python3
import os
import re
import subprocess
import sys

import requests


def get_repo_root():
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError("Could not determine git repo root")
    return result.stdout.strip()


def get_remote_owner_repo():
    owner = os.getenv("GIT_OWNER")
    repo = os.getenv("GIT_REPO")
    url = os.getenv("GIT_REMOTE_URL")

    if owner and repo:
        return owner, repo

    if url:
        match = re.search(r"[:/](?P<owner>[^/]+)/(?P<repo>[^/]+?)(?:\.git)?$", url)
        if not match:
            raise RuntimeError(f"Could not parse remote URL: {url}")
        return match.group("owner"), match.group("repo")

    result = subprocess.run(
        ["git", "remote", "get-url", "origin"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            "Could not read git remote origin URL and GIT_OWNER/GIT_REPO are not set"
        )

    url = result.stdout.strip()
    match = re.search(r"[:/](?P<owner>[^/]+)/(?P<repo>[^/]+?)(?:\.git)?$", url)
    if not match:
        raise RuntimeError(f"Could not parse remote URL: {url}")
    return match.group("owner"), match.group("repo")


def get_head_sha():
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError("Could not determine HEAD SHA")
    return result.stdout.strip()


def main():
    try:
        owner, repo = get_remote_owner_repo()
        sha = get_head_sha()
        url = "http://127.0.0.1:8000/generate-docs"
        payload = {"owner": owner, "repo": repo, "commit_sha": sha}
        headers = {"Content-Type": "application/json"}

        response = requests.post(url, json=payload, headers=headers, timeout=30)
        print(f"Commit doc trigger status: {response.status_code}")
        print(response.text)
    except Exception as exc:
        print(f"Commit trigger failed: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
