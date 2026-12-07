# App Studio decisions

The durable agreement between learner and AI. Update only agreed decisions and
actual evidence; pending is a valid state. Keep explanations/help in
[LEARNING.md](LEARNING.md), not a second copy here.

## Current stage

- **Current feature:** APP-001.
- **Status:** Neutral foundation; learner scope and decisions pending.
- **Next step:** Confirm the local clone and SSH origin, run setup and try the page.
- **Implementation marker:** `studio.json` starts at `implemented_through: 0`.

This repository owns application code. Server/proxy changes and production
deployment are outside these three local-development lessons. Prepared helpers
are reusable foundations, not evidence that unfinished routes are implemented.

## APP-001 · Branded homepage

**Scope:** make the neutral FastAPI homepage express one chosen identity with
a simple original SVG mark, coherent copy, navigation and shared style tokens.
Keep account actions honest about their unfinished state.

| Decision | Agreement |
| Member accessing admin API | Denied with HTTP 403 |
|---|---|
| Visitor and concrete use situation | Pending |
| Reused IS117 brand, or name / promise / primary archetype | Pending |
| One visible choice and visitor benefit | Pending |
| Own issue / branch / PR | Pending |

**Keep when:** the agreed identity is visible and usable at desktop/narrow widths;
full foundation + APP-001 checks pass; AI review and the learner's actual check
interpretation/browser observation/keep reason are recorded; reviewed evidence
and verified GitHub state are linked below.

## APP-002 · Signup, login and logout

**Scope:** add browser forms and REST behavior for member signup, login, a private
dashboard and logout backed by SQLite. Reuse the prepared password/JWT/CSRF/session
helpers; keep data local. New accounts cannot choose their role.

| Decision | Agreement |
| Member accessing admin API | Denied with HTTP 403 |
|---|---|
| Expected public/private behavior and account flow | Pending |
| Valid and rejected cases to demonstrate | Pending |
| Own issue / branch / PR | Pending |

**Keep when:** the agreed forms/API work; duplicate/invalid signup and wrong
credentials are rejected; passwords are hashed; authentication uses validated,
expiring JWTs with protected cookies and CSRF; private requests require a live
session and logout revokes it. Full cumulative checks, AI review, actual learner
contributions and GitHub state are recorded. This is not a production-security certification.

## APP-003 · Server-enforced roles

**Scope:** enforce a small member/admin boundary in the API and browser. Assign
roles only through the trusted local terminal command; use current server-side
permissions, including for an existing session after a role change.

| Visitor | Homepage | Member area | Admin area/API |
|---|---|---|---|
| Anonymous | Allowed | Login required | Login required |
| Member | Allowed | Allowed | Forbidden |
| Admin | Allowed | Allowed | Allowed |

| Decision | Agreement |
| Member accessing admin API | Denied with HTTP 403 |
|---|---|
| Intended admin-only result | A logged-in member receives 403 Forbidden; an admin receives access. |
| Actual allowed/denied request evidence | Pending |
| Own issue / branch / PR | Pending |

**Keep when:** a direct request cannot bypass the role boundary, role changes
take effect as specified, new signup remains member-only, and full cumulative
checks plus AI review pass. Link the learner's actual interpretation/observation,
reviewed record and verified GitHub result. Hidden navigation alone is insufficient.

## Evidence

Link actual files/checks and the student's own issues/PRs. No fabricated URLs,
customer research or claims that a timestamp proves learning.

| Feature | Files / own issue / PR | Actual checks and learner observations | Kept / GitHub state |
|---|---|---|---|
| APP-001 | Pending | Not run; learner contributions pending | Pending |
| APP-002 | Pending | Unfinished; explicit contracts not yet passed | Pending |
| APP-003 | Pending | Unfinished; explicit contracts not yet passed | Pending |

The instructor's reference branches show possible implementations. They do not
establish this repository's completion or the learner's own reasoning.


## APP-001 Implementation Results

### Agreed design
- Brand: DesignSpace
- Audience: Students and aspiring designers.
- Promise: Organize your ideas and create with confidence.
- Archetype: Creator.
- Design: Pastel pink and blue, rounded cards and clear navigation.

### Design revision
The learner liked the original homepage but requested more
visual detail and a pink and blue color scheme.

### Implementation
- [Brand configuration](app/brand.json)
- [Homepage](app/templates/home.html)
- [Shared styling](app/static/site.css)
- [Original SVG logo](app/static/logo.svg)
- [APP-001 issue](https://github.com/jec87/is373-app-studio/issues/1)

### Verification
Command: `python3 studio.py check`

- Black and Pylint completed successfully.
- 98 foundation tests passed.
- 2 homepage acceptance tests passed.
- 2 real Chromium browser tests passed.
- Full APP-001 checks passed after the redesign.
- One dependency deprecation warning remains.
- Implementation stage set to 1.

Pull request and GitHub CI verification are pending.
