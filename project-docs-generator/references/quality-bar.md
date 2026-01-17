# Documentation Quality Bar (Implementation-Ready)

Use this checklist before marking a document “Approved”.

## Core quality gates

- Requirements are **testable** and unambiguous (clear inputs, outputs, constraints).
- Terminology is consistent (same names for the same concepts).
- Failure modes are explicit and have compensating actions.
- Ownership and review cadence are explicit.
- No broken repo-local links.

## Contract alignment gates (when contracts exist)

- Every referenced API has a stable identifier (`operationId` or equivalent).
- Every referenced event has a stable identifier (event `type`, topic/channel).
- Breaking changes have a migration plan and a compatibility window.

## Security and privacy gates

- Sensitive data is classified and handled appropriately.
- Logs and telemetry avoid leaking PII/secrets.
- Privileged actions are audited and attributable.

## Operability gates

- Metrics, alerts, dashboards, and runbooks exist for critical flows.
- DR and incident response expectations are documented and testable.

## UX and delivery gates (if UI/UX planning applies)

- Customer journeys map to UI/UX stories and screen inventory.
- Every UX story is mapped to a sprint and appears in the backlog.
- Design backlog exists for all UI surfaces and is aligned to sprints.

## Compliance/audit gates (optional)

If compliance/audit applies:

- Requirements are mapped to controls and evidence (traceability matrix).
- Retention and legal hold requirements are consistent and centrally defined.
