# Task API — Node.js

A small REST API for task management, implemented with Node.js built-in modules only. It demonstrates HTTP routing, JSON request validation, status codes, filtering, integration tests and a health endpoint without hiding the fundamentals behind a framework.

## Requirements

- Node.js 20 or newer
- npm (included with Node.js)

No third-party packages are required.

## Run locally

```bash
cd projects/node/task-api
npm test
npm start
```

The server listens on port 3000 by default. Set `PORT` to change it.

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/health` | Readiness check |
| GET | `/tasks` | List tasks |
| GET | `/tasks?completed=true` | Filter by completion |
| POST | `/tasks` | Create a task |
| PATCH | `/tasks/:id` | Change completion state |
| DELETE | `/tasks/:id` | Delete a task |

Example creation request:

```bash
curl -i -X POST http://localhost:3000/tasks \
  -H 'content-type: application/json' \
  -d '{"title":"Review REST status codes"}'
```

A task contains `id`, `title`, `completed` and `createdAt`. Titles are trimmed and must contain between 1 and 120 characters. Request bodies are limited to 16 KiB. Invalid JSON, invalid filters, unknown tasks and unknown routes receive explicit error responses.

## Design notes and limitations

- The HTTP server is created by a factory so tests can bind to an ephemeral port.
- The collection is held in memory. Data is intentionally reset when the process restarts; this is a learning project, not production persistence.
- Authentication, pagination, rate limiting, database persistence, CORS and production observability are out of scope.
- The API uses Node's built-in `node:test` and `fetch`, keeping the runtime dependency-free.

## Tests

`npm test` runs integration tests against a real local HTTP server. The suite covers readiness, CRUD flow, filtering, malformed input, validation and missing routes.

## AI assistance

This contribution may have been prepared with AI assistance. The repository owner should review the implementation, run the tests, understand the trade-offs and adapt it before presenting it as personal work.
