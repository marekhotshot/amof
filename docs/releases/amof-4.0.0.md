# AMOF 4.0.0

The installed AMOF CLI can now read its bundled public proofs without a source
checkout. This covers both a normal Python package install and the standalone
build. The standalone smoke test checks the identity and statuses of a pinned
proof rather than treating command exit alone as success.

```bash
amof --version
amof proof list
amof proof show AMOF-15MIN-RUNTIME-AUTHORITY-DEMO-001
amof demo migration --non-interactive
```

The migration demo is a local reference system: its receipt describes that
example. Bundled proofs retain their original promotion identity. They do not
claim that a new deployment was verified or that a public CLI install includes
the Apex web console.

Install the CLI from the [v4.0.0 tag](https://github.com/marekhotshot/amof/releases/tag/v4.0.0).

```bash
pipx install "git+https://github.com/marekhotshot/amof.git@v4.0.0"
```
