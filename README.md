# FUSION AI KNOWLEDGE v1.0

**Universal, offline-first knowledge engine** for AI DETECT, Fusion HUD and AI-FUSION.

## Initial foundation
- Structured facts with provenance, confidence and review status.
- Entities and relationships for a knowledge graph.
- Repository interface for interchangeable SQLite/Room storage.
- Exact-image duplicate detection using SHA-256.
- Architecture and local API contract.

## Current limitations
This is a starter foundation, not a finished Android app or trained AI model. It does not train neural-network weights. Semantic/vector search, Google Search integration, image perceptual hashing, Android UI, Room implementation and the authenticated local API are subsequent milestones.

## Data principles
1. Preserve source and capture time for every fact.
2. Keep confidence separate from verification status.
3. Preserve contradictory claims rather than silently replacing them.
4. SHA-256 detects byte-identical files only.
5. Do not automatically merge different objects based only on category or visual similarity.
6. Keep original images separate from compressed copies and thumbnails.
7. Default to local storage; do not collect GPS or sensitive personal data unnecessarily.

See [Architecture](docs/ARCHITECTURE.md) and [API contract](api/KNOWLEDGE_API.md).
