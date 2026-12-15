"""Check one local receipt for consistency, never for truth."""
import json
import os
import re
import stat
import sys
from datetime import date

LIMIT = 65536
BASE = set("id date project target scope limits next source freshness provenance method "
           "coverage delta reason signal state verification disposition exception".split())


def require(condition):
    if not condition:
        raise ValueError()


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def day(value):
    parsed = date.fromisoformat(value)
    require(parsed.isoformat() == value)
    return parsed


def validate(r):
    require(type(r) is dict and BASE <= r.keys())
    keys = BASE.copy()
    for k, v in r.items():
        if k == "ran":
            require(v is True)
        else:
            require(type(v) is str and v.strip() and v.isprintable())
    for k in ("id", "signal", "prior"):
        if k in r:
            require(re.fullmatch(r"[A-Za-z0-9_-]{1,64}", r[k]))
    when = day(r["date"])
    delta = r["delta"]
    require(delta in "BASELINE SAME GAINED LOST MIXED NOT_COMPARABLE".split())
    if "prior" in r:
        require(delta != "BASELINE" and r["prior"] != r["id"])
        keys.add("prior")
    else:
        require(delta in ("BASELINE", "NOT_COMPARABLE"))

    cov, prov, fresh = r["coverage"], r["provenance"], r["freshness"]
    require(cov in ("DONE", "PARTIAL", "BLOCKED", "NOT_RUN", "N/A"))
    require(fresh in ("CURRENT", "STALE", "MISSING", "BLOCKED"))
    if prov == "OBSERVED":
        require(r["method"] in ("EXECUTED", "INSPECTED"))
        require(fresh in ("CURRENT", "STALE"))
    else:
        require(prov in ("REPORTED_BY_EXECUTOR", "INFERRED", "NOT_VERIFIED"))
        require(r["method"] == "NONE")
    if fresh in ("MISSING", "BLOCKED"):
        require(prov == "NOT_VERIFIED")
    if delta == "LOST":
        require(cov != "DONE" and r["state"] != "RESOLVED")
    if delta == "GAINED":
        require(cov not in ("BLOCKED", "NOT_RUN") and prov != "NOT_VERIFIED")
    known = r["target"].strip().upper() != "UNKNOWN"
    if cov == "DONE":
        require(known and fresh == "CURRENT" and prov == "OBSERVED")
    if cov in ("BLOCKED", "NOT_RUN"):
        require(prov == "NOT_VERIFIED")

    state, verification = r["state"], r["verification"]
    if state == "RESOLVED":
        keys.update(("evidence", "origin", "origin_check"))
        require(known and r["origin"] in ("SOURCE_OF_RECORD", "INDEPENDENTLY_CONFIRMED"))
        if r["origin"] == "INDEPENDENTLY_CONFIRMED":
            require(r["method"] == "INSPECTED")
        require(prov == "OBSERVED" and fresh == "CURRENT")
        if r["disposition"] == "CORRECTED":
            keys.update(("ran", "scenario", "result"))
            require(cov == "DONE" and verification == "VERIFIED_WITHIN_SCOPE")
            require(r.get("result") == "PASS")
        else:
            require(r["disposition"] == "NOT_APPLICABLE" and cov == "N/A")
            require(verification == "NOT_VERIFIED" and r["method"] == "INSPECTED")
    else:
        require(state in ("OPEN", "NEEDS_DECISION") and cov != "N/A")
        require(verification in ("UNKNOWN", "NOT_VERIFIED"))
        require(r["disposition"] == "NONE")

    exc = r["exception"]
    if exc != "NONE":
        require(exc in ("PROPOSED", "OWNER_APPROVED", "EXPIRED", "REOPENED", "RESOLVED"))
        keys.update(("rationale", "risk_scope", "review", "basis"))
        due = day(r["review"])
        require((state == "RESOLVED") == (exc == "RESOLVED"))
        if exc in ("PROPOSED", "EXPIRED", "REOPENED"):
            require(state == "NEEDS_DECISION")
        if exc in ("OWNER_APPROVED", "EXPIRED", "REOPENED"):
            keys.add("approval")
        if exc == "RESOLVED" and "approval" in r:
            keys.add("approval")
        if exc == "OWNER_APPROVED":
            require(state == "OPEN")
        if exc in ("PROPOSED", "OWNER_APPROVED"):
            require(due > when)
        if exc == "EXPIRED":
            require(due <= when)
    require(keys == r.keys())


def main(args):
    if len(args) != 1:
        return 2
    try:
        path = args[0]
        if not stat.S_ISREG(os.lstat(path).st_mode):
            return 2
        flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
        with os.fdopen(os.open(path, flags), "rb") as stream:
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                return 2
            data = stream.read(LIMIT + 1)
        require(len(data) <= LIMIT)
        validate(json.loads(data.decode("utf-8"), object_pairs_hook=unique))
    except OSError:
        return 2
    except (ValueError, KeyError, RecursionError):
        return 1
    return 0


if __name__ == "__main__":
    status = main(sys.argv[1:])
    print(("Structurally consistent only. Evidence and safety unverified.",
           "Invalid receipt.", "Supply one readable local regular file.")[status])
    sys.exit(status)
