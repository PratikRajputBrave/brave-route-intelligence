# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-07-18

### Added
- Restructured code repository into a standard PEP-517 package layout (`brave_trace`).
- Created command line entry script `brave-trace` matching the existing trace functionality.
- Configured dependencies (`rich`, `requests`, `ipwhois`) in `pyproject.toml`.
- Added absolute package import structure inside `brave_trace`.
- Implemented real unit tests for route parsing and routing classification.
- Created `LICENSE`, `CHANGELOG.md`, and `CONTRIBUTING.md`.
