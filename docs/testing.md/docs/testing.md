# Testing: the Bench

Every DOTs release is attacked before it ships. The Bench is the autonomous adversarial test run that every app and release must pass before publication.

## How it works

1. The strongest models in the DOTs catalog run the test as attackers: they map the target, hunt for vulnerabilities across the OWASP Top 10 and beyond, and chain findings the way a real penetration test does.
2. Every finding is validated with a working proof of concept. A report without a reproduction does not block a release; a validated finding does.
3. Validated findings are fixed, and the test runs again. The release stays blocked until the retest passes.

## The test record

Each release carries its test record: the model used, the targets tested, findings by severity, and the status of each finding (fixed and retested, or open). Exploit details of an unfixed finding are never published; they are released only after the fix is in production.

## Scope

The Bench tests only DOTs systems and apps. It runs before release, on staging and release candidates, never against third-party systems.
