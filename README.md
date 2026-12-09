# CPE

This repository is used to build the container to generate/publish CPE entries for Garden Linux.

The release argument must match a GitHub release tag. Published releases can be
accessed anonymously. For draft releases, set `GH_TOKEN` (or `GITHUB_TOKEN`) to a
token with access to drafts in the target repository. `GH_TOKEN` takes precedence.

Pass the token into the container through the environment, not a command-line value:

```sh
GH_TOKEN="$(gh auth token)" podman run --rm -i --env GH_TOKEN \
  ghcr.io/gardenlinux/cpe:latest \
  -p 2150.17.2 --repo=gardenlinux/gardenlinux-sci --cpe-edition=sci
```

Run regression tests with the dependencies from the Dockerfile installed:

```sh
python3 -m unittest discover -v
```
