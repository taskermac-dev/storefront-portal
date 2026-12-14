# demo-react-python

A full-stack repo with two toolchains and **no root project file**:

- `client/` — React (Node toolchain, Jest)
- `server/` — Python (pytest)

There is no root `package.json` or `pyproject.toml`, and neither sub-project writes its
coverage file to the repo root, so a single-project onboarding finds no coverage and the
dashboard shows 0.0%.
