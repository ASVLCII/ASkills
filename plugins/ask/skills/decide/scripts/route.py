"""Classify one proposed project action without executing it."""
import argparse

PERMISSIONS = ("granted", "missing", "prohibited", "denied")
IMPACTS = ("reversible", "material")
BASES = ("explicit", "settled", "open", "stale", "conflicting")
SCOPES = ("requested", "read-only", "outside")


def route(permission, impact, basis, check, *, scope="requested"):
    fields = ((permission, PERMISSIONS), (impact, IMPACTS),
              (basis, BASES), (scope, SCOPES))
    if type(check) is not bool or any(
            type(value) is not str or value not in allowed
            for value, allowed in fields):
        return "STOP", "Invalid classification. Check the inputs before proceeding."
    if permission in ("prohibited", "denied") or scope != "requested":
        return "STOP", "Skip this action and continue allowed work."
    if check:
        return "INVESTIGATE", "Run only the authorized check, then reassess."
    if permission == "missing":
        return "ASK", "Request only the missing authorization."
    if basis in ("explicit", "settled"):
        return "ACT", "Apply the current choice and verify the result."
    if impact == "reversible":
        return "ACT", "Choose the simplest viable option and verify it."
    return "ASK", "Explain the unresolved tradeoff and recommend one option."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--permission", required=True, choices=PERMISSIONS,
                        help="Authority for this exact action. Denial is final.")
    parser.add_argument("--impact", required=True, choices=IMPACTS,
                        help="Reversible requires low impact and easy rollback.")
    parser.add_argument("--basis", required=True, choices=BASES,
                        help="Settled requires matching scope and current assumptions.")
    parser.add_argument("--scope", choices=SCOPES, default="requested",
                        help="Use read-only for a proposed change during review.")
    parser.add_argument("--check", action="store_true",
                        help="An authorized fact check could change the outcome.")
    print(*route(**vars(parser.parse_args())))
