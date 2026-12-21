# GRC Lab: Risk Assessment and Control Mapping of Three Security Labs

A small governance, risk and compliance exercise. I took my own three security labs, listed their assets, rated the risks, mapped the controls they contain to **NIST CSF 2.0** and **ISO/IEC 27001:2022 Annex A**, and wrote down the gaps.

This is a learning project. It is not an ISMS, a certification or an audit, and the labs are not production systems. The point is to practise the workflow: scope, assets, risks, controls, evidence, treatment.

## The three labs in scope

| Lab | What it does |
|---|---|
| [SSH SIEM detection lab](https://github.com/duygukaragoz/ssh-siem-detection-lab) | Elastic, Filebeat and three detection rules for SSH attacks |
| [Keycloak IAM lifecycle lab](https://github.com/duygukaragoz/keycloak-iam-lifecycle-lab) | Joiner/mover/leaver script and access review on Keycloak |
| [eBGP and zoned firewall network lab](https://github.com/duygukaragoz/ebgp-nftables-network-lab) | FRR routers with prefix filters and an nftables default-deny firewall |

## What is in this repo

| File | Content |
|---|---|
| [docs/00-scope-and-method.md](docs/00-scope-and-method.md) | Scope, frameworks, risk method, evidence rule |
| [docs/01-risk-treatment-plan.md](docs/01-risk-treatment-plan.md) | The four High residual risks and what to do about each |
| `data/assets.csv` | 12 assets with a criticality from 1 to 5 |
| `data/risks.csv` | 12 risks with inherent and residual scores |
| `data/controls.csv` | 20 controls with CSF and Annex A numbers, status and evidence files |
| `tools/validate.py` | Checks the data (see below) |
| `reference/` | The CSF 2.0 subcategory IDs and the Annex A control numbers used for checking |

## Result in numbers

- **Controls:** 10 implemented, 4 partial, 6 not implemented.
- **Risks before controls:** 8 High, 4 Medium.
- **Risks after the controls that exist today:** 4 High, 7 Medium, 1 Low.

The four High risks are: logs from the network are not collected (R09), container images are not scanned (R10), a firewall change could open a forbidden path (R02) and BGP sessions are unauthenticated (R04). The treatment plan says what I would do about each and which one I would accept.

## How the checks work

```bash
python3 tools/validate.py
```

The validator confirms that:

- every CSF subcategory and Annex A number in `controls.csv` exists in `reference/`;
- every score equals likelihood times impact and the rating matches the score;
- a residual score is never higher than the inherent one;
- every control that is `implemented` or `partial` has evidence, and each evidence file exists in the lab repo it names;
- every risk points at real controls and every control is used by a risk.

I also broke the data on purpose (a wrong score, a missing evidence file) and confirmed the validator reports both. By default it looks for the lab repos in the folder next to this repo (the parent directory); pass `--labs-root` for another folder, or `--skip-evidence` to check only the data.

## Limits you should know about

- **The likelihood and impact values are my judgement.** Nothing was measured. The validator checks arithmetic and references, not whether a 3 should be a 4.
- **The risk ratings treat three localhost labs as if they were a small internal system.** They say nothing about a real organisation.
- **"Implemented" means a file in a lab repo shows it.** Several controls are configured but were not exercised end to end. Those are marked `partial`, for example MFA and account lockout.
- **No ISO text is reproduced.** The standard is copyrighted. The data holds control numbers and my own short wording.
- **Reference lists are not checked against the official documents.** The CSF IDs come from a public mirror of the NIST taxonomy and the Annex A list is the 2022 numbering scheme. Check the official publications before using this data for anything formal.
- **The treatment plan is a plan.** None of its actions has been done yet.

## Why I built it

Many security and risk roles ask for risk assessment, framework mapping (ISO 27001, NIST CSF) and control evaluation. I had labs but no document that showed I can reason about them in those terms. This repo is that document.
