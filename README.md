# blood-repocheck

[![BloodPkg](https://bloodpkg.org/badge/yuseferi/blood-repocheck.svg)](https://bloodpkg.org/pkg/yuseferi/blood-repocheck/)

Checks the GitHub Actions workflows, Dockerfiles and Markdown links of a repository in one run, without using the network. Written in [Blood](https://github.com/anomalyco/blood).

```console
$ blood-repocheck
.github/workflows/ci.yml:6:15: error: specifying action "actions/checkout" in invalid format because ref is missing. [...] [actions action]
web/Dockerfile:1: warning: give the base image a tag [dockerfiles DL3006]
README.md:3: error: docs/setup.md: no such file [markdown broken-link]
3 problems in 1 workflows, 1 Dockerfiles and 4 Markdown files
```

It puts three of my ports together, with one configuration file and one report. Each has its own page on how it compares with the original:

| Check | From | Port of |
|---|---|---|
| `actions` | [blood-actionlint](https://github.com/yuseferi/blood-actionlint) | [actionlint](https://github.com/rhysd/actionlint) |
| `dockerfiles` | [blood-hadolint](https://github.com/yuseferi/blood-hadolint) | [hadolint](https://github.com/hadolint/hadolint) |
| `markdown` | [blood-lychee](https://github.com/yuseferi/blood-lychee) | the offline part of [lychee](https://github.com/lycheeverse/lychee) |

**Shell scripts are not checked**, neither in `run:` nor in `RUN`: the originals use ShellCheck for that, and this does not. Links to websites are not checked either.

## In GitHub Actions

```yaml
on: [push, pull_request]
permissions:
  contents: read
jobs:
  repocheck:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: yuseferi/blood-repocheck@v0.1.1
```

Problems show up on the lines of the pull request. It downloads a built program from this repository's releases and checks it against the checksums there. It runs on Linux x64 and macOS ARM64 runners, the two systems that Blood has builds for. The inputs are `path` and `config`.

## On your machine

Download a build from the [releases](https://github.com/yuseferi/blood-repocheck/releases), or build it with Blood 0.0.22:

```sh
git clone https://github.com/yuseferi/blood-repocheck && cd blood-repocheck
blood pkg fetch
blood build -o blood-repocheck
```

`blood-repocheck [DIR]` checks the repository in `DIR` (default: here). `--format` is `text`, `json` or `github`, and `--config` names another configuration file. It exits 1 when there are problems and 2 when it could not run.

## Configuration

`.repocheck.yml` at the top of the repository. All of it is optional:

```yaml
exclude: ["vendor/**"]      # files that no check reads
fail-on: warning            # error, warning or info (the default)
actions:
  runner-labels: [my-runner-*]
  ignore: ["is too old to run"]   # regular expressions for messages
dockerfiles:
  ignore: [DL3008]
markdown:
  ignore: ["generated/**"]        # links, not files
  headings: false                 # do not check #headings
```

`enabled: false` turns a check off. An existing `.github/actionlint.yaml` and `# hadolint ignore=` comments keep working. A name it does not know is an error, so typing mistakes do not go unnoticed.

Dockerfiles are files named `Dockerfile`, `Containerfile`, `Dockerfile.*` or `*.Dockerfile`. Hidden folders and files in `.gitignore` are left out, except for `.github/workflows`.

## Tests

```sh
blood test
python3 e2e.py ./blood-repocheck
```

Written with AI assistance. MIT licensed. The workflow checks come from actionlint, Copyright (c) 2021 rhysd, also MIT. This is an independent project, not made or endorsed by the authors of the originals.
