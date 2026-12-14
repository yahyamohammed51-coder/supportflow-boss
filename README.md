# SupportFlow AI V5 — Boss Command Center
Standalone academic implementation for Mohammed Yahya, Group 4760. Keep V3 unchanged. See `START_HERE.txt` for detailed deployment and acceptance tests.

## Components
- `index.html`, `style.css`, `app.js`: authenticated dashboard, assignment, filtered task board, saved chat, employee overview, reports/CSV, history.
- `api/boss.js`: Vercel proxy and authenticated GitHub workflow dispatch.
- `backend/Code.gs`: separate Google Apps Script ledger, locking, task lifecycle, role-scoped grounded chat, daily email and proof.
- `cloud/worker.py`: executes real Qwen2.5:3b inference for assigned employee and validated PM delegations; installs official [ai-employees](https://github.com/markfulton/ai-employees) kits using `cloud/install_kits.py`.
- `.github/workflows/agency.yml`: cloud execution and artifact upload.
- `docs/`: proposal, plan, presentation, demonstration and checklist.

## Checks
`npm test` runs simulated backend and API tests. `node --check app.js`, `node --check api/boss.js`, `node --check < backend/Code.gs`, `python -m py_compile cloud/worker.py` check syntax. `python tests/browser_test.py` requires Python Playwright and Chromium; this environment denied local browser navigation, so live UI verification remains pending. No mock data is included in production paths.

## Security and scope
Use a new private repository, server-side fine-grained PAT, two independent random Apps Script credentials, HTTPS and synthetic/anonymized tasks. Boss password is held only in browser memory and checked on each request. Do not share credentials in GitHub. Real installation markers must be collected after cloud setup. This is a small academic prototype, not production-ready; V5 hosted execution and inbox evidence must be verified on your account. The chat is a deterministic natural-language intent interface, not an unrestricted generative assistant. No actual ticket resolution is inferred from an AI draft.
