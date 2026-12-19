# Obligation Evidence Compiler

Loads a versioned JSON policy, validates unique requirement identifiers, and evaluates evidence events against declarative rules. The output preserves requirement-level pass/fail results for audit.

Run `python3 main.py`. This is an engineering evidence checker, not a legal conclusion or certification.

Evidence evaluation requires an explicit `action_id`; only events with the same identifier can satisfy requirements. Identifiers are caller-provided, not authenticated; this prototype does not enforce freshness, revocation, or replay protection for the same action.
