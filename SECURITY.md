# Security

Please report security problems privately, through [GitHub's private reporting form](https://github.com/yuseferi/blood-repocheck/security/advisories/new), not in a public issue. Only the latest version gets fixes.

## Known limits

- `blood-repocheck` only reads files. It never runs what is in them and does not use the network. The GitHub Action downloads the program itself.
- The checksums the Action uses come from the same release as the program. They catch a damaged download, not a replaced release. To be safe from that, pin the Action to a commit and build the program yourself.
- The limits of [blood-actionlint](https://github.com/yuseferi/blood-actionlint/blob/main/SECURITY.md) hold here too: set a time limit when you check repositories from strangers.
- No problems found does not mean that a repository is safe.
