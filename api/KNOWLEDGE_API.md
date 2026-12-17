# Planned Local Knowledge API

- `POST /v1/facts` — submit a sourced candidate fact.
- `GET /v1/search?q=...` — keyword/semantic search.
- `POST /v1/entities` — create an entity.
- `POST /v1/relations` — connect entities.
- `POST /v1/images/register` — register image metadata and hash.
- `GET /v1/health` — engine health.

## Security requirements
- Bind to `127.0.0.1` by default.
- Require per-client tokens.
- Validate request size, type and fields.
- Do not expose arbitrary filesystem paths or raw database files.
- Keep internet search as an optional source adapter; cache only sourced and validated results.
