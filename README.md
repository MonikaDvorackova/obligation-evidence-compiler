# Obligation Evidence Compiler

[![CI](https://github.com/MonikaDvorackova/obligation-evidence-compiler/actions/workflows/ci.yml/badge.svg)](https://github.com/MonikaDvorackova/obligation-evidence-compiler/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

## Overview

Loads a versioned JSON policy, validates unique requirement identifiers, and evaluates evidence events against declarative rules. The output preserves requirement-level pass/fail results for audit.

## Quickstart

```sh
python3 main.py
```

## Verification

```sh
python3 -m unittest discover -v
```

## Scope and limitations

Caller-provided action IDs are not authenticated; no freshness or revocation enforcement.

## Portfolio

Part of the [engineering prototype collection](https://github.com/MonikaDvorackova/MonikaDvorackova/blob/main/ENGINEERING.md).
