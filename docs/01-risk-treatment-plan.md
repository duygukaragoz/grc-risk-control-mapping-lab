# Risk Treatment Plan

Four risks stay **High** after the controls that exist today. Scores come from `data/risks.csv`; the likelihood and impact values are my own judgement (see `00-scope-and-method.md`).

| Order | Risk | Residual | Decision | Action | Closes control gap |
|---|---|---|---|---|---|
| 1 | R09 An attack goes unseen because network and host logs are not collected | 12 High | Mitigate | Forward nftables and FRR logs to the SOC lab's Elastic and add a port-scan detection rule | C16 |
| 2 | R10 A vulnerable container image is exploited on the host | 12 High | Mitigate | Pin the Elastic version, run an image scanner over all three labs, record the findings | C17, C14 |
| 3 | R02 A firewall rule change opens a forbidden path | 10 High | Mitigate | Run `tests/policy-test.sh` automatically on every change to `rules.nft` (CI) | C01 |
| 4 | R04 Unauthenticated BGP session is spoofed | 12 High | Accept | Documented acceptance: the sessions run between containers on one host. A real network would need MD5 or TTL security and RPKI | C19 |

## Why this order

- R09 first: it is the weakest link in the detection story, and fixing it ties the network lab to the SOC lab.
- R10 second: it is cheap (one scanner) and applies to all three labs.
- R02 third: the tests already exist, so the only work is running them automatically.
- R04 is accepted because mitigating it in a one-host lab shows nothing real. The acceptance is written down with its reason, which is what a risk register needs.

## Medium risks worth a second look

- **R01** (account takeover, residual 8): the lockout and MFA settings are configured but were never exercised in a live login. Testing them end to end would justify lowering the likelihood, or would show the settings do not work.
- **R05** (orphaned accounts, residual 8): the JML script and the access review exist, but nobody schedules them. A control that runs only by hand is weaker than its rating suggests.

## Not planned

R06 (audit log integrity), R07 (secret leak), R08 (no TLS), R11 (data loss) and R12 (container escape) stay Medium or Low. Each has an acceptance reason in the register.

## Status

None of the actions above is done. This is a plan, not a record of fixes.
