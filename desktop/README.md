# FUSION AI Knowledge Desktop (Lite)

A lightweight Windows-first local knowledge manager. The first desktop MVP uses only Python's standard library: Tkinter for UI and SQLite/FTS5 for storage and keyword search.

## Target machine
- Windows 11
- 8 GB RAM
- NVIDIA RTX 2050 4 GB (not required by this MVP)
- SSD storage

## MVP features
- Add and search text knowledge locally.
- SQLite database with full-text search when SQLite FTS5 is available.
- No cloud account, paid server, or GPU required.
- Data stays under the user's local application data folder.
- Designed to become the shared knowledge source for AI DETECT, Fusion HUD and AI-FUSION through a local API in a later phase.

## Run on Windows
1. Install Python 3.11 or newer and enable **Add Python to PATH**.
2. Open this folder in File Explorer.
3. Double-click `run_windows.bat`.

No third-party packages are required for the text-knowledge MVP.

## Data location
`%LOCALAPPDATA%\\FusionAIKnowledge\\knowledge.db`

The app creates the database automatically on first launch. Back it up by closing the app and copying the `FusionAIKnowledge` folder.

## Current limits
This is an early desktop MVP, not a trained AI model. It stores and retrieves knowledge; it does not update neural-network weights. Image ingestion, duplicate detection, semantic/vector search, knowledge graph visualization, Google Search import, local API and installer packaging are planned follow-up modules.
