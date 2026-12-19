---
paths:
  - "src/app/api/**"
  - "src/lib/supabase*"
  - "supabase/**"
---

# Backend Development Rules

## Database (Supabase)
- ALWAYS enable Row Level Security on every table
- Create RLS policies for SELECT, INSERT, UPDATE, DELETE
- Add indexes on columns used in WHERE, ORDER BY, and JOIN clauses
- **Index every foreign-key column and every column an RLS policy filters on** (e.g. `tenant_id`, `user_id`) (v3.9, C7)
- **RLS policies call functions as `(select fn())`**, e.g. `using (tenant_id = (select current_tenant_id()))` and `(select auth.uid())` — the sub-select is evaluated once per query instead of once per row (v3.9, C7). Check: `grep` over `supabase/migrations/` finds no policy that calls `auth.uid()` or a helper function without `select`.
- Use foreign keys with ON DELETE CASCADE where appropriate
- Never skip RLS - security first

## API Routes
- Validate all inputs using Zod schemas before processing
- Always check authentication: verify user session exists
- Return meaningful error messages with appropriate HTTP status codes
- Use `.limit()` on all list queries

## Query Patterns
- Use Supabase joins instead of N+1 query loops
- Use `unstable_cache` from Next.js for rarely-changing data
- Always handle errors from Supabase responses

## Security
- Never hardcode secrets in source code
- Use environment variables for all credentials
- Validate and sanitize all user input
- Use parameterized queries (Supabase handles this)

## Lessons learned in real projects   ⟶ added from real project experience
- ⟶ **Lesson — Use the right Supabase client:** user-scoped routes use the anon + cookies SSR client (RLS applies). Trusted server-to-server routes (e.g. creating records on behalf of others) use the **service-role** client (`SUPABASE_SERVICE_ROLE_KEY`, no cookies, `import 'server-only'`) — never the anon client. In a real build a trusted route used the anon client, RLS blocked its inserts, and the "fix" was to disable RLS — a security hole that only masked the real bug.
- ⟶ **Lesson — Migrations are the single source of truth for the schema:** any change made in the SQL editor must be captured as a numbered migration in the same commit. Migrations and the live DB must never disagree.
- ⟶ **Lesson — Never call your own API route over HTTP from another route:** extract shared logic into a function and call it directly.
- ⟶ **Lesson — Structured LLM output uses tool use, not marker-parsing:** when a model must return structured data (a payload, a widget spec), use the Anthropic tool-use / function-calling API with a JSON schema — do NOT ask it to emit bracketed markers in prose and regex-parse them. Marker-parsing is non-deterministic and was a recurring failure source.
