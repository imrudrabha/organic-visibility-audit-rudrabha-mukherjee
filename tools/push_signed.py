#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Rudrabha Mukherjee
"""Put a local commit on GitHub as a commit that GitHub itself signs.

  python -I tools/push_signed.py --repo OWNER/NAME --branch update/1.2.3 [--base main] [--commit HEAD]

Instead of "git push", this sends the changes between the remote base branch and the local
commit through GitHub's createCommitOnBranch API. GitHub creates the commit on a new branch
and signs it with its own key, so it shows "Verified" and passes a "require signed commits"
rule, with no signing key on this or any other computer. The author is the signed-in GitHub
account (its no-reply address when the e-mail is kept private).

It uses the GitHub CLI ("gh") for every call, so it never reads or prints a token.
Afterwards it checks that the remote commit has exactly the same file tree as the local
commit (same tree hash) and that every new commit is verified; otherwise it fails.

Limits: only normal files (mode 100644) can be sent; executable files, links and submodules
make it stop. The new branch must not exist yet. The local commit message is reused: its
first line is the headline, the rest (for example the Signed-off-by line) is the body.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import tempfile

CHUNK_BYTES = 2 * 1024 * 1024  # base64 bytes per commit; larger changes are split (8 MB timed out with HTTP 499 on 6 Dec 2026)
MUTATION = ("mutation($i:CreateCommitOnBranchInput!){createCommitOnBranch(input:$i)"
            "{commit{oid}}}")


def run(args, data=None):
    p = subprocess.run(args, input=data, capture_output=True)
    if p.returncode:
        sys.exit(f"failed: {' '.join(args[:3])} ...\n{p.stderr.decode(errors='replace')}")
    return p.stdout


def git(*a):
    return run(["git", *a])


def gh_json(*a, payload=None):
    if payload is None:
        return json.loads(run(["gh", "api", *a]) or b"null")
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(payload, f)
        name = f.name
    try:
        return json.loads(run(["gh", "api", *a, "--input", name]) or b"null")
    finally:
        os.remove(name)


def changes(base, commit):
    out = git("diff", "--raw", "--no-renames", "--no-abbrev", "-z", base, commit).split(b"\0")
    adds, dels = [], []
    i = 0
    while i < len(out) - 1:
        meta, path = out[i].decode(), out[i + 1].decode("utf-8")
        i += 2
        _, new_mode, _, new_sha, status = meta[1:].split(" ")
        if status == "D":
            dels.append(path)
            continue
        if new_mode != "100644":
            sys.exit(f"stop: {path} has mode {new_mode}; only normal files can be sent")
        adds.append((path, new_sha))
    return adds, dels


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--branch", required=True)
    ap.add_argument("--base", default="main")
    ap.add_argument("--commit", default="HEAD")
    a = ap.parse_args()

    base_sha = gh_json(f"repos/{a.repo}/git/ref/heads/{a.base}")["object"]["sha"]
    commit = git("rev-parse", a.commit + "^{commit}").decode().strip()
    if subprocess.run(["git", "cat-file", "-e", base_sha + "^{commit}"]).returncode:
        sys.exit(f"stop: remote {a.base} ({base_sha[:7]}) is not in the local repository; fetch first")
    want_tree = git("rev-parse", commit + "^{tree}").decode().strip()
    msg = git("log", "-1", "--format=%B", commit).decode("utf-8").strip("\n")
    headline, _, body = msg.partition("\n")
    adds, dels = changes(base_sha, commit)
    if not adds and not dels:
        sys.exit("stop: no changes between the remote base and the local commit")

    # Split into commits of at most CHUNK_BYTES of file content.
    chunks, cur, size = [], [], 0
    for path, sha in adds:
        content = base64.b64encode(git("cat-file", "blob", sha)).decode()
        if cur and size + len(content) > CHUNK_BYTES:
            chunks.append(cur)
            cur, size = [], 0
        cur.append({"path": path, "contents": content})
        size += len(content)
    chunks.append(cur)

    gh_json(f"repos/{a.repo}/git/refs", "-f", f"ref=refs/heads/{a.branch}", "-f", f"sha={base_sha}")
    head = base_sha
    made = []
    for n, part in enumerate(chunks, 1):
        fc = {"additions": part}
        if n == len(chunks) and dels:
            fc["deletions"] = [{"path": p} for p in dels]
        title = headline if len(chunks) == 1 else f"{headline} (part {n} of {len(chunks)})"
        payload = {"query": MUTATION, "variables": {"i": {
            "branch": {"repositoryNameWithOwner": a.repo, "branchName": a.branch},
            "expectedHeadOid": head,
            "message": {"headline": title, "body": body.strip("\n")},
            "fileChanges": fc}}}
        res = gh_json("graphql", payload=payload)
        if res.get("errors"):
            sys.exit(f"failed: {res['errors']}")
        head = res["data"]["createCommitOnBranch"]["commit"]["oid"]
        made.append(head)

    got_tree = gh_json(f"repos/{a.repo}/git/commits/{head}")["tree"]["sha"]
    ok = got_tree == want_tree
    for oid in made:
        v = gh_json(f"repos/{a.repo}/commits/{oid}")["commit"]["verification"]
        print(f"{oid[:7]} verified={v['verified']} reason={v['reason']}")
        ok = ok and v["verified"]
    print(f"branch {a.branch}: {len(adds)} files sent, {len(dels)} deleted; "
          f"tree {'MATCHES' if got_tree == want_tree else 'DIFFERS'} ({got_tree[:12]} vs {want_tree[:12]})")
    if not ok:
        sys.exit("FAILED: the remote branch is not an exact, verified copy")
    print("OK")


if __name__ == "__main__":
    main()
