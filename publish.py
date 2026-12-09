"""Publish this folder to GitHub without git, using the gh CLI and the GitHub API.
Usage: python3 publish.py "commit message"
Only needed while git itself is unavailable on this machine."""
import base64, json, os, subprocess, sys

REPO = "alc2113/cassa-site"
ROOT = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {".git", "__pycache__", ".claude"}
SKIP_FILES = {".DS_Store"}


def gh(method, path, body=None):
    cmd = ["gh", "api", "-X", method, path]
    if body is not None:
        cmd += ["--input", "-"]
    r = subprocess.run(cmd, input=json.dumps(body) if body is not None else None, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"{method} {path} failed: {r.stderr.strip() or r.stdout.strip()}")
    return json.loads(r.stdout) if r.stdout.strip() else {}


def main():
    msg = sys.argv[1] if len(sys.argv) > 1 else "Update site"
    head = gh("GET", f"/repos/{REPO}/git/ref/heads/main")["object"]["sha"]
    tree = []
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in sorted(files):
            if f in SKIP_FILES:
                continue
            full = os.path.join(d, f)
            rel = os.path.relpath(full, ROOT)
            blob = gh("POST", f"/repos/{REPO}/git/blobs", {"content": base64.b64encode(open(full, "rb").read()).decode(), "encoding": "base64"})
            tree.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    t = gh("POST", f"/repos/{REPO}/git/trees", {"tree": tree})  # no base_tree: repo mirrors this folder
    c = gh("POST", f"/repos/{REPO}/git/commits", {"message": msg, "tree": t["sha"], "parents": [head]})
    gh("PATCH", f"/repos/{REPO}/git/refs/heads/main", {"sha": c["sha"]})
    print(f"published {len(tree)} files as {c['sha'][:7]}")


if __name__ == "__main__":
    main()
