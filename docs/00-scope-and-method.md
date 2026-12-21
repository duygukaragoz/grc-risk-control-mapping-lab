# Scope and Method

## What this is

A risk assessment and a control mapping of my own three home labs. It is a learning project that practises the GRC workflow (scope, assets, risks, controls, evidence, treatment). It is not an ISMS, not a certification, and not an audit.

## Scope

In scope, the three public labs:

| Lab | Repo |
|---|---|
| SSH SIEM detection lab (Elastic, Filebeat, detection rules) | ssh-siem-detection-lab |
| Keycloak IAM lifecycle lab (joiner/mover/leaver, access review) | keycloak-iam-lifecycle-lab |
| eBGP and zoned firewall network lab (FRR, nftables) | ebgp-nftables-network-lab |

Out of scope: my laptop and home network beyond the Docker host, the GitHub account itself, any organisation or production system. The labs run only on `localhost` and hold no real data, so the risk ratings describe the labs as if they were a small internal system, to practise the method. They are not claims about a real organisation.

## Frameworks used

- **NIST CSF 2.0** (subcategory IDs such as `PR.AA-05`). Public NIST material.
- **ISO/IEC 27001:2022 Annex A** (control numbers such as `8.15`). Only the control numbers and my own short wording appear here, not the standard's text, which is copyrighted.

Control numbers are checked by `tools/validate.py` against the reference lists in `reference/`. The CSF list comes from the public NIST taxonomy (106 subcategories). The Annex A list is the numbering scheme of the 2022 edition (93 controls).

## Risk method

Qualitative, in the spirit of NIST SP 800-30 (risk = likelihood x impact). It does not claim to follow that standard.

- **Likelihood** 1 to 5: 1 rare, 2 unlikely, 3 possible, 4 likely, 5 almost certain, in the lab context over a year.
- **Impact** 1 to 5: 1 negligible, 2 minor, 3 moderate, 4 major, 5 severe, judged against the asset's stated purpose.
- **Score** = likelihood x impact. **Rating:** 1 to 4 Low, 5 to 9 Medium, 10 to 16 High, 17 to 25 Critical.
- Each risk records an inherent score (before controls) and a residual score (after the controls that exist today), with the controls named. Likelihood and impact values are my judgement, not measurements. The validator checks the arithmetic and the references, not the judgement.

## Evidence rule

A control counts as `implemented` only if a file in one of the three repos shows it, and the mapping cites that file. Controls that are configured but not tested are `partial`. Anything the labs do not do is listed as `not implemented`, not left out.

## Files

| File | Purpose |
|---|---|
| `data/assets.csv` | Asset register |
| `data/risks.csv` | Risk register (next step) |
| `data/controls.csv` | Control mapping with evidence (next step) |
| `tools/validate.py` | Checks IDs, arithmetic, and that cited evidence files exist |
