# Adapter: Node.js / React
| Need | Command |
|---|---|
| Unit tests | `npm test` |
| Lint / types | `npm run lint`; `npx tsc --noEmit` |
| Dependency audit | `npm audit` |
| Unused deps | `npx depcheck` |
/unslop hints: client-side only authorization; `console.log` leftovers; mock service workers or fixtures imported by production bundles; routes or links to pages that do not exist; empty `catch {}`; `any` casts hiding contract drift.
