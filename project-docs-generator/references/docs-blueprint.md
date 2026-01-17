# Documentation Blueprint (Docs-as-Code)

This blueprint is a general-purpose structure that scales from small projects to large, regulated systems.

Use it as-is, or trim modules that do not apply.

## Recommended structure

```
docs/
  README.md
  DOCS_GOVERNANCE.md
  STYLE_GUIDE.md
  00-project-charter.md
  00-vision-roadmap.md
  00-ai-agent-implementation-plan.md (optional)
  01-discovery/
  02-architecture/
  03-modules/
  04-infrastructure/
  06-compliance/        (optional)
  07-operations/        (optional)
specs/                  (optional but recommended for distributed systems)
  openapi/
  asyncapi/
  files/
epics/                  (optional)
  _templates/
  sprints/              (optional)
prototypes/             (optional)
AGENT.md                (optional)
```

## What each part is for

- `docs/README.md`: canonical navigation entrypoint.
- `DOCS_GOVERNANCE.md`: owners, statuses, review cadence, approval gates.
- `STYLE_GUIDE.md`: tone, structure, normative language (SHALL/SHOULD/MAY), link rules.
- `00-*`: strategy documents (why, what, sequencing).
- `00-ai-agent-implementation-plan.md`: entrypoint for AI code agent sprint execution (if used).
- `01-discovery/`: stakeholder maps, journeys, UI/UX planning, constraints.
- `02-architecture/`: C4 diagrams, service catalog, integration patterns, security and observability architecture, ADRs.
- `03-modules/`: per-module/service specs, linking to contracts.
- `04-infrastructure/`: environments, CI/CD, deployment and platform concerns.
- `06-compliance/`: sources register, requirements summary, traceability matrix, retention/legal hold, obligations register.
- `07-operations/`: runbooks, incident response, DR, reconciliation/correction procedures.
- `specs/`: versioned contracts (OpenAPI/AsyncAPI/file schemas); reviewed like code.
- `epics/`: delivery planning (phase → epic → story) with acceptance criteria and outputs.
- `epics/sprints/`: sprint plan and per-sprint backlogs/refinement (if sprints are used).
- `prototypes/`: short-lived experiments and POCs (explicitly non-production).
- `AGENT.md`: AI agent operational guide and tech stack decisions (if used).

## Minimal set (if the project is small)

- `docs/README.md`
- `docs/DOCS_GOVERNANCE.md`
- `docs/STYLE_GUIDE.md`
- `docs/00-project-charter.md`
- `docs/02-architecture/README.md`
- `docs/03-modules/README.md`

## Regulated set (if compliance/audit applies)

Add:

- `docs/06-compliance/*`
- `docs/07-operations/*`
- `specs/*` and contract quality gates
- traceability matrix linking requirements → controls → evidence → docs → backlog

## Product + UX set (if UI/UX planning applies)

Add discovery and UX artifacts under `docs/01-discovery/`:

- `customer-journeys.md`
- `screen-inventory.md`
- `wireframe-checklist.md`
- `ui-ux-user-stories.md`
- `ui-ux-sprint-mapping.md`
- `ui-screen-backlog.md`
- `design-backlog.md`
