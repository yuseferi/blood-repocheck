"""Checks a built blood-repocheck on a small repository."""
import json, os, pathlib, subprocess, sys, tempfile

tool = os.path.abspath(sys.argv[1])
tmp = tempfile.TemporaryDirectory()
top = pathlib.Path(tmp.name) / "repo"
def run(*args, cwd=top):
    p = subprocess.run([tool, *args], cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr
def put(name, text):
    f = top / name
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)

put(".github/workflows/a.yml", "on: push\njobs:\n  a:\n    runs-on: big\n    steps:\n      - uses: ./act\n        with: {x: 1}\n")
put("act/action.yml", "name: act\ndescription: d\nruns:\n  using: composite\n  steps: []\n")
put("web/Dockerfile", "FROM debian\n")
put("README.md", "[a](nope.md)\n")
code, out, err = run("--format", "json")
want = {("actions", ".github/workflows/a.yml", 4, "runner-label"), ("actions", ".github/workflows/a.yml", 7, "action"), ("dockerfiles", "web/Dockerfile", 1, "DL3006"), ("markdown", "README.md", 1, "broken-link")}
get = lambda text: {(p["check"], p["file"], p["line"], p["rule"]) for p in json.loads(text)["problems"]}
assert code == 1 and get(out) == want, (code, out, err)
assert get(run("--format", "json", "repo", cwd=top.parent)[1]) == want
assert get(run("--format", "json", "repo/", cwd=top.parent)[1]) == want
assert "::warning file=repo/web/Dockerfile,line=1,title=dockerfiles DL3006::" in run("--format", "github", "repo", cwd=top.parent)[1]
assert run()[1].endswith("4 problems in 1 workflows, 1 Dockerfiles and 1 Markdown files\n")
put(".repocheck.yml", "exclude: [web/**]\nactions:\n  runner-labels: [big]\n  ignore: ['input \"x\"']\nmarkdown:\n  ignore: [nope.md]\n")
assert run()[0] == 0, run()
put(".repocheck.yml", "fail-on: error\nactions: {enabled: false}\nmarkdown: {enabled: false}\n")
code, out, _ = run("--format", "json")
assert code == 0 and len(get(out)) == 1
put(".repocheck.yml", "nope: 1\n")
assert run()[0] == 2
assert run("missing")[0] == 2 and run("--format", "x")[0] == 2
print("e2e ok")
