#!/usr/bin/env python3
"""Validate the GRC lab data: IDs exist, scores are consistent, evidence files exist."""
import csv, sys, os, re, argparse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABS = {  # repo name in evidence paths -> local folder name
    "ssh-siem-detection-lab": "soc-lab",
    "keycloak-iam-lifecycle-lab": "iam-lab",
    "ebgp-nftables-network-lab": "network-lab",
}
def rows(name):
    p = os.path.join(ROOT, "data", name)
    if not os.path.exists(p): return None
    with open(p, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))
def ids(name): return {l.strip() for l in open(os.path.join(ROOT, "reference", name)) if l.strip()}
def rating(score): return "Low" if score <= 4 else "Medium" if score <= 9 else "High" if score <= 16 else "Critical"
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--labs-root", default=os.path.expanduser("~/Desktop"))
    ap.add_argument("--skip-evidence", action="store_true")
    a = ap.parse_args()
    errors = []
    csf, iso = ids("csf2-subcategory-ids.txt"), ids("iso27001-2022-annexa-ids.txt")
    assets = rows("assets.csv") or []
    aid = [r["id"] for r in assets]
    if len(aid) != len(set(aid)): errors.append("assets.csv: duplicate asset ids")
    for r in assets:
        if not r["criticality"].isdigit() or not 1 <= int(r["criticality"]) <= 5:
            errors.append(f"assets.csv {r['id']}: criticality must be 1 to 5")
    risks = rows("risks.csv")
    if risks is not None:
        rid = [r["id"] for r in risks]
        if len(rid) != len(set(rid)): errors.append("risks.csv: duplicate risk ids")
        for r in risks:
            if r["asset_id"] not in set(aid): errors.append(f"risks.csv {r['id']}: unknown asset {r['asset_id']}")
            for k in ("inherent_l", "inherent_i", "residual_l", "residual_i"):
                if not r[k].isdigit() or not 1 <= int(r[k]) <= 5: errors.append(f"risks.csv {r['id']}: {k} must be 1 to 5")
            try:
                inh = int(r["inherent_l"]) * int(r["inherent_i"]); res = int(r["residual_l"]) * int(r["residual_i"])
            except ValueError: continue
            if str(inh) != r["inherent_score"] or rating(inh) != r["inherent_rating"]: errors.append(f"risks.csv {r['id']}: inherent score or rating wrong (should be {inh} {rating(inh)})")
            if str(res) != r["residual_score"] or rating(res) != r["residual_rating"]: errors.append(f"risks.csv {r['id']}: residual score or rating wrong (should be {res} {rating(res)})")
            if res > inh: errors.append(f"risks.csv {r['id']}: residual score is higher than inherent")
    controls = rows("controls.csv")
    if controls is not None and risks is not None:
        cid = {c["id"] for c in controls}
        for r in risks:
            for c in filter(None, r["controls"].split(";")):
                if c.strip() not in cid: errors.append(f"risks.csv {r['id']}: unknown control {c}")
            if not r["controls"].strip(): errors.append(f"risks.csv {r['id']}: no control listed (write the weakness in notes)")
        used = {c.strip() for r in risks for c in r["controls"].split(";")}
        for c in controls:
            if c["id"] not in used: errors.append(f"controls.csv {c['id']}: not referenced by any risk")
    if controls is not None:
        for r in controls:
            for c in filter(None, r["csf"].split(";")):
                if c.strip() not in csf: errors.append(f"controls.csv {r['id']}: unknown CSF id {c}")
            for c in filter(None, r["iso"].split(";")):
                if c.strip() not in iso: errors.append(f"controls.csv {r['id']}: unknown ISO Annex A id {c}")
            if r["status"] not in ("implemented", "partial", "not implemented"): errors.append(f"controls.csv {r['id']}: bad status {r['status']}")
            if r["status"] != "not implemented" and not r["evidence"].strip(): errors.append(f"controls.csv {r['id']}: {r['status']} needs evidence")
            if not a.skip_evidence:
                for ev in filter(None, r["evidence"].split(";")):
                    repo, _, path = ev.strip().partition(":")
                    if repo not in LABS: errors.append(f"controls.csv {r['id']}: unknown repo {repo}"); continue
                    if not os.path.exists(os.path.join(a.labs_root, LABS[repo], path)): errors.append(f"controls.csv {r['id']}: evidence file missing: {ev}")
    print(f"assets: {len(assets)}  risks: {len(risks) if risks is not None else 'n/a'}  controls: {len(controls) if controls is not None else 'n/a'}")
    for e in errors: print("ERROR", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0
if __name__ == "__main__": sys.exit(main())
