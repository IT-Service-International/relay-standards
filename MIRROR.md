# Public source mirror

Primary repository: https://github.com/IT-Service-International/relay-standards

Codeberg mirror: https://codeberg.org/n0hup/relay-standards

The mirror contains the approved public source branch and reachable release tags. The website is a separate project (n0hup/pages).

After pushing an approved update to GitHub, run:

`./tools/sync-codeberg.sh`

The script uses configured Git credentials, fetches the public source, performs normal non-force pushes, and verifies the destination commit. It does not create credentials, delete refs or publish local uncommitted changes. If the mirror diverges, investigate rather than force-pushing. Git hosting release attachments and issue trackers are separate from Git history.

Never mirror the internal templates or full local archive.
