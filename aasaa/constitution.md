# AASAA Engineering Constitution

Version 1.0 — proposed, pending adoption by each project.

## I. Evidence first
Every requirement has a testable acceptance criterion. Distinguish proposed, implemented, locally tested, CI-tested, staged and production-verified work. Record commit IDs, test output and environment, not unsupported success claims.

## II. Small reversible delivery
Use isolated branches, minimal changes, reviewable commits, migrations with restore tests, explicit rollback and release notes. Never modify an existing live environment as an incidental step. Prefer stable, documented dependencies and no paid activation without authorization.

## III. Privacy and security by design
Least privilege, server-side authorization, safe secret storage, data minimization, redacted logs, abuse prevention and dependency review. Never expose secrets or personal information in public repositories. Security testing must stay inside authorized environments.

## IV. Quality and accessibility
Test normal, negative, edge and recovery paths. Check responsive behavior, accessibility, localization and performance against stated targets. Test on real devices when platform behavior matters. Use human review for safety-critical and regulated outputs.

## V. Production control
Require independent review for high-risk changes and explicit compliance approval for regulated changes. Test payments and notifications in sandbox first. No live funds movement or app publishing based on a template alone. A gate pass is not authorization to deploy.

## Governance
Document deviations, owners, risk acceptance, evidence and expiry. Project-specific law and safety requirements take precedence. No fabricated verification. Update this constitution through a reviewed pull request.
