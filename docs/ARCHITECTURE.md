# FUSION Knowledge Architecture

`AI apps -> local Knowledge API -> KnowledgeRepository -> SQLite/Room`

## Modules
- **collector**: accepts user text, documents and trusted external-source results.
- **processor**: normalizes content and extracts candidate facts.
- **knowledge**: entities, facts, relations, provenance and confidence.
- **search**: keyword search first; vector retrieval later.
- **vision**: image hashes, dimensions, labels and model provenance.
- **api**: controlled access for connected applications.
- **export**: portable ZIP/JSON backup and restore.

## Ingestion flow
1. Receive content and identify its source.
2. Normalize and validate the input.
3. Extract candidate facts; do not assume extracted claims are true.
4. Attach source, timestamp, confidence and review status.
5. Store facts and relationships without deleting conflicting evidence.
6. Make approved records available to retrieval.

## Shared access and security
The first deployment is a local database. A future Android service may expose a loopback-only API with per-client tokens. Never expose an unauthenticated database API to public Wi-Fi.

## Image storage
Keep original, compressed and thumbnail files separately. Use SHA-256 for exact duplicates. Add perceptual hashes and embeddings later for similarity search, but require conservative identity checks before associating images with the same real-world object.
