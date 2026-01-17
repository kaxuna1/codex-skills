# Documentation Discovery Questionnaire (Ask First)

Use this questionnaire to gather enough inputs to create an implementation-ready documentation set.

## 1) Context and goals

1. What is the project/product name and a 1–2 sentence description?
2. Who is the primary audience for the docs?
   - developers, testers, operations/SRE, security, leadership, customers, auditors/regulators
3. What is “success” for this documentation set?
   - faster onboarding, fewer engineering questions, audit readiness, reliable operations, delivery alignment
4. Is this greenfield or an evolution/migration of an existing system?

## 2) System shape and boundaries

1. Architecture style: monolith, modular monolith, microservices, event-driven, data pipeline, hybrid?
2. Deployment target: on-prem, cloud, hybrid? Which region(s)?
3. What are the bounded contexts / modules / services?
4. What are the “critical flows” (3–10) the system must execute correctly?

## 3) Integration surfaces (contracts)

1. Synchronous APIs: REST/GraphQL/gRPC? Who are the consumers?
2. Async/eventing: message broker/streaming? Topics, ordering, delivery guarantees?
3. File/batch: SFTP, batch uploads, scheduled exports, ETL pipelines?
4. External systems: identity provider, payment gateways, third-party vendors, legacy systems?
5. Contract governance: do we version contracts? How do we manage breaking changes?

## 4) Data and correctness

1. Core data entities and identifiers: what are the canonical IDs?
2. Time semantics: what timestamps/dates matter (createdAt vs effectiveDate vs asOf)?
3. Consistency model: strong vs eventual consistency; where are the boundaries?
4. Immutability requirements: are any records append-only? How are corrections handled?

## 5) Non-functional requirements

1. Performance targets: latency SLOs, throughput, batch windows.
2. Availability targets: uptime, RTO/RPO, DR strategy.
3. Scalability expectations: growth assumptions, hotspots, partitioning strategy (if any).
4. Operability: required dashboards, alerts, runbooks.

## 6) Security and privacy

1. AuthN/Z model: OAuth2/OIDC, RBAC, ABAC, multi-tenant, SSO?
2. Sensitive data: PII, secrets, financial data, health data (etc). Any classification scheme?
3. Logging/telemetry: redaction/masking expectations, retention limits.
4. Threat model scope: what are the top abuse cases?

## 7) Compliance / audit (optional but important)

1. Is the project regulated (industry, jurisdiction) or subject to internal audit?
2. Which frameworks apply (examples): SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR, local regulations.
3. Do we need traceability: requirements → controls → evidence → backlog?
4. Retention and legal hold: any required retention schedule and deletion requirements?

## 8) Delivery and governance

1. Delivery approach: phases, releases, sprints? Sprint length?
2. Who owns which modules? Who approves changes (security, compliance, architecture)?
3. What is the definition of done for:
   - docs, specs/contracts, runbooks, compliance evidence

## 9) UI/UX and design scope (if applicable)

1. Which user surfaces exist (admin portal, client integration, end-user SDK)?
2. Do we need customer journeys, screen inventory, wireframe checklist, and UX story backlog?
3. Branding and localization requirements (white-labeling, custom themes, languages, RTL)?
4. Accessibility standard (WCAG level) and device targets (web, iOS, Android)?

## 10) Technology and implementation choices

1. Backend framework and language (Node/NestJS/TypeScript or other)?
2. Database and data access layer (Postgres/Prisma or other)?
3. Eventing and caching (Kafka/Redis or other)?
4. Auth/identity provider (Cognito/SSO)?
5. Frontend stack (React/TypeScript) and mobile strategy (React Native/Swift/Kotlin/Flutter)?
6. Infrastructure-as-code (Terraform/CDK/CloudFormation)?
7. Testing stack for backend, web, and mobile?

## 11) AI agent execution guidance

1. Do you want an AI agent entrypoint (AGENT.md) and sprint-by-sprint implementation plan?
2. Should the AI agent follow specific architecture patterns or methodologies?
3. What must the agent never change without approval?

## Output format (recommended)

Capture answers in a single “inputs” doc (or ticket) and link it from:

- `docs/00-project-charter.md`
- `docs/02-architecture/README.md`
