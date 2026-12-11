# AASAA Engineering Kit v1

An additive, upstream-compatible engineering layer for GitHub Spec Kit. Upstream licensing and CLI remain unchanged.

## Start
Install Python 3.11+ and uv. From an existing target repository, follow the upstream README and initialize Spec Kit with your chosen supported integration. Review generated changes on a separate branch before committing. Copy the constitution in this directory into the project's generated constitution location (check your installed version), then run the native specification, planning, task and implementation commands documented by upstream. Do not overwrite existing project policy without review.

1. Define scope, acceptance criteria, risks, and measurable outcomes.
2. Plan architecture, dependencies, migration, rollback and operational costs.
3. Implement a small independently testable slice on an isolated branch.
4. Run tests, dependency checks, privacy and security review; record immutable evidence.
5. Fill a copy of release.example.json. Run the gate below.
6. Have an authorized reviewer validate the evidence before deployment. Verify staging and production separately.

From this repository root:

    python -m unittest discover -s aasaa -p 'test_*.py' -v
    python aasaa/release_gate.py path/to/release.json

Exit 0 means the manifest satisfies structural policy only. It is not proof of passed tests, security, legal approval, or deployment. Exit 1 blocks release; exit 2 denotes an invalid or unreadable manifest. No network calls, credentials, paid services, or deployment actions are performed.

## Portfolio adoption
Use project-specific policies for Go Bharat / Go Saudi (vendor onboarding, order integrity, payment sandbox, localization), Momin Finance (ledger correctness, privacy, no real-money features without approvals), Buildverse (drawing accuracy and revision integrity), and NEXUS (model evaluation, consent and data isolation). Actual target repository connection, integration, and test runs are separate work. Keep private project identifiers, evidence links containing secrets, and customer data outside this public repository.

## Release tiers
All changes require acceptance, automated tests, dependency review, security/privacy review, and rollback evidence. High-risk changes additionally require staging and an independent review. Regulated changes additionally require an authorized compliance decision. Never treat a manifest or automated score as regulatory approval.
