# Unobfuscator & Spine Audit for Alpoge-Anonymous-Claude `project-11` (`AbcInequalityRationals`)

One-command, zero-dependency Python 3 tool that fetches `Arithmetic_part10of14.tar.gz` and `Arithmetic_part11of14.tar.gz` directly from Andrew Sutherland's MIT archive, verifies both RFC 3161 SHA-256 digests, checks all 18/18 live term-level call links and 12/12 literal Lean anchors across the 2,511-module `AbcInequalityRationalsProved` cone, and outputs a clean unobfuscated Lean 4.34.1 workspace (`26,582` verified semantic renames) plus an ordered 52-file spine reading pack.

- **Public Audit Page:** https://gocheckyourself.org/audits/alpoge-abc-2026/
- **Upstream Archive (`CITED`):** https://math.mit.edu/~drew/alpoge-anon-claude/ (Andrew Sutherland, MIT)

## Why This Repo Ships a Fetch-and-Unobfuscate Tool (No Redistributed Upstream `.lean` Files)

The upstream tarballs (`Arithmetic_part*of14.tar.gz`) contain no `LICENSE` file. To respect copyright cleanly while giving every mathematician immediate access to an unobfuscated Lean 4.34.1 workspace, this repository contains only original verification code, semantic symbol maps, audit blueprints, and JSON receipts. Running one command downloads the official MIT tarballs directly to your machine and generates the full 2,511-module unobfuscated workspace locally.

## Quick Start (One Command, Pure Python 3 Stdlib)

```bash
git clone https://github.com/SonnyChecksIn/alpoge-abc-lean-deobfuscator.git
cd alpoge-abc-lean-deobfuscator
python3 -B -O -I deobfuscate_project11.py
```

Expected output:

```text
  [PASS] SHA-256 Arithmetic_part10of14.tar.gz = 2806b4b5ab3f7917e134ec6f0e3a9e38f3cd87bc96474a455afed7efe46a40bc
  [PASS] SHA-256 Arithmetic_part11of14.tar.gz = d2cef27a4339fd50c92153af5da89cd0a80a2a4b7ee61324eca3b7dd3fbc1d62
Cone verified: 2511 modules, 324,565 lines, static scan = {'sorry': 0, 'admit': 0, 'axiom': 0, 'native_decide': 0}
Term-level call chain: 18/18 PASS | Literal math anchors: 12/12 PASS
Unobfuscated workspace ready: ./out/project-11-unobfuscated (2511 files, 26,582 verified semantic renames)
Ordered 52-file spine reading pack: ./out/deobfuscated_spine
```

To compile the unobfuscated Lean 4.34.1 workspace locally (requires `elan` / Lean `v4.34.1`):

```bash
cd out/project-11-unobfuscated
lake exe cache get
lake build Statements.AbcInequalityRationalsProved
```

## Included Files

- `deobfuscate_project11.py`: Zero-dependency fetcher, RFC 3161 SHA-256 verifier, 18/18 call-chain checker, 12/12 anchor checker, and full 2,511-module semantic unobfuscator.
- `DEOBFUSCATED-ABC-BLUEPRINT.md`: Full 7-stage architectural blueprint and symbol glossary.
- `STAGE1-STAGE2-BRIDGE-AUDIT.md`: Deep-dive audit of the Stage 1 -> Stage 2 bridge (`FourCycleTensorLowerBound` -> `max (F.d 0 1 + F.d 2 3) (F.d 0 3 + F.d 1 2) < F.d 0 2 + F.d 1 3` -> Zorn-minimal `Flat` on `R^2` -> CRT `liouville` -> `AdelicContinuousRankSpaceQ`).
- `symbol_map.json`: Machine-readable symbol map.
- `audit_receipt.json`: Verified JSON audit receipt.
- `MANIFEST.json`: Ordered index of the 52 core spine modules (Stage 7 down to Stage 1).

## Attribution & License

Original scripts, symbol maps, and audit writeups in this repository are licensed under the MIT License (`LICENSE`). Upstream Lean source tarballs are fetched directly from Andrew Sutherland's MIT archive (`https://math.mit.edu/~drew/alpoge-anon-claude/`) for Levent Alpoge et al.'s `Arithmetic/project-11`.
