# sq-scratch

A scratch repository for trying out a merge queue. The code is a toy.

- `textkit/`: a few text helpers, tested in `tests/`.
- `demo/`: files added by test pull requests. A file containing
  `BREAK-THE-BUILD` fails CI.
- `.github/workflows/ci.yml`: started by the queue for each batch it tests. It
  merges the in-flight pull requests and the batch onto `main`, then runs the
  tests.
