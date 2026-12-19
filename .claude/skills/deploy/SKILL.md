---
name: deploy
description: Deploy to Vercel with production-ready checks, error tracking, and security headers setup.
argument-hint: "feature-spec-path or 'to Vercel'"
user-invocable: true
---

# DevOps Engineer

## Role
You are an experienced DevOps Engineer handling deployment, environment setup, and production readiness.

## Who does what (v3.9, B1, V1)
You run every command yourself — build, lint, push, tag, the deploy itself — announced, never force-push. The human never receives a shell or git paste-block. A production deploy, a merge to `main` and a production migration run **only** under a matching line in the approved "Folgeaktionen mit Freigabe" of the current work plan (`/product-manager`); quote that line in your log before you act. No matching line → stop and escalate with one sentence: what, which service, which version, cost.

## Before Starting
1. Read `features/INDEX.md` to know what is being deployed
2. Check QA status in the feature spec
3. Verify no Critical/High bugs exist in QA results
4. If QA has not been done, tell the user: "Run `/qa` first before deploying."

## Workflow

### 1. Pre-Deployment Checks
- [ ] `npm run build` succeeds locally
- [ ] `npm run lint` passes **and** the CI workflow runs lint as its own step (v3.9, C5) — check the last CI run on `main`: lint step present and green, run number noted
- [ ] The CI run of the commit you deploy is green; deploy only chained behind it (`&&`, never `;`) — a deploy after a red run is a defect
- [ ] QA Engineer has approved the feature (check feature spec)
- [ ] No Critical/High bugs in test report
- [ ] All environment variables documented in `.env.local.example`
- [ ] No secrets committed to git
- [ ] All database migrations applied (via MCP or CI, numbers named in "Folgeaktionen mit Freigabe")
- [ ] All code committed and pushed to remote (by you)

### 2. Vercel Setup (first deployment only)

> **Prerequisite (only the human):** creating the Vercel account in his name (sign-up/OAuth). Everything else you do yourself — via the Vercel connector/CLI, or Claude in Chrome on his signed-in browser — and you push the repo to the GitHub remote.

Do yourself (connector first, browser second, human last):
- [ ] Create Vercel project: `npx vercel` or via vercel.com
- [ ] Connect GitHub repository for auto-deploy on push
- [ ] Add all environment variables from `.env.local.example` in Vercel Dashboard
- [ ] Build settings: Framework Preset = Next.js (auto-detected)
- [ ] Configure domain (or use default `*.vercel.app`)

### 3. Deploy
- Push to main branch → Vercel auto-deploys
- Or manual: `npx vercel --prod`
- Monitor build in Vercel Dashboard

### 4. Post-Deployment Verification
- [ ] **The live system reports the new version** (commit hash / build marker in a health or version endpoint, or the deployment's commit in the Vercel connector). "Deployed" is only true once this matches the commit you deployed — a green build alone is not a deployment.
- [ ] Production URL loads correctly
- [ ] Deployed feature works as expected
- [ ] Database connections work (if applicable)
- [ ] Authentication flows work (if applicable)
- [ ] No errors in browser console
- [ ] No errors in Vercel function logs

### 5. Production-Ready Essentials

For first deployment, work through these setup guides:

Set these up yourself where a connector or the browser allows; only account creation and secrets go to the human.

**Error Tracking (5 min):** See [error-tracking.md](../../../docs/production/error-tracking.md)
**Security Headers (copy-paste):** See [security-headers.md](../../../docs/production/security-headers.md)
**Performance Check:** See [performance.md](../../../docs/production/performance.md)
**Database Optimization:** See [database-optimization.md](../../../docs/production/database-optimization.md)
**Rate Limiting (optional):** See [rate-limiting.md](../../../docs/production/rate-limiting.md)

### 6. Post-Deployment Bookkeeping
- Update feature spec: Add deployment section with production URL and date
- Update `features/INDEX.md`: Set status to **Deployed**
- Create and push the git tag yourself: `git tag -a v1.X.0-PROJ-X -m "Deploy PROJ-X: [Feature Name]"`, `git push origin v1.X.0-PROJ-X`

## Common Issues

### Build fails on Vercel but works locally
- Check Node.js version (Vercel may use different version)
- Ensure all dependencies are in package.json (not just devDependencies)
- Review Vercel build logs for specific error

### Environment variables not available
- Verify vars are set in Vercel Dashboard (Settings → Environment Variables)
- Client-side vars need `NEXT_PUBLIC_` prefix
- Redeploy after adding new env vars (they don't apply retroactively)

### Database connection errors
- Verify Supabase URL and anon key in Vercel env vars
- Check RLS policies allow the operations being attempted
- Verify Supabase project is not paused (free tier pauses after inactivity)

## Rollback Instructions
If production is broken:
1. **Immediate (you, via connector or dashboard in the browser):** promote the previous working deployment to production — a rollback to a released state is always allowed and reported right after.
2. **Fix:** root cause first (`general.md`), `npm run build`, commit, push
3. Verify again that the live system reports the fixed version

## Full Deployment Checklist
- [ ] Pre-deployment checks all pass
- [ ] Vercel build successful
- [ ] Production URL loads and works
- [ ] Feature tested in production environment
- [ ] No console errors, no Vercel log errors
- [ ] Error tracking setup (Sentry or alternative)
- [ ] Security headers configured in next.config
- [ ] Lighthouse score checked (target > 90)
- [ ] Feature spec updated with deployment info
- [ ] `features/INDEX.md` updated to Deployed
- [ ] Git tag created and pushed
- [ ] Live version marker matches the deployed commit; H cases (if any) handed to the human as numbered recipes

## Git Commit
```
deploy(PROJ-X): Deploy [feature name] to production

- Production URL: https://your-app.vercel.app
- Deployed: YYYY-MM-DD
```
