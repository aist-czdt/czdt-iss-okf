---
type: Failure Mode
title: MAAP API timeouts from the NAT hairpin
description: DPS workers called the public MAAP API URL, hairpinning through the NAT and overloading it, so jobs saw MAAP API timeouts; fixed by pointing workers at the private MAAP API URL.
tags: [failure, infrastructure, maap, fixed, interview-harvest]
remediation: escalate
generated: { by: czdt-okf-interviewer/claude-opus-5-5, at: 2026-11-07T00:00:00Z }
status: deprecated
sources:
  - { title: "CZDT team meeting, 2026-11-06", resource: "evidence:ER-2026-11-06-01" }
relations:
  - { predicate: caused_by, target: /services/maap-dps.md }
  - { predicate: related_to, target: /failures/maap-api-connection-refused.md }
  - { predicate: handled_by, target: /agents/triage.md }
---

# MAAP API timeouts from the NAT hairpin

## What happened

For a while many jobs failed with MAAP API timeouts. The cause was network, not code. DPS workers reached the MAAP API through its public URL, which hairpinned through the NAT and overloaded it. The MAAP team changed the network so that everything uses the **private** MAAP API URL, and the timeouts stopped.

## Signature

None recorded: the meeting gave no log text. Old logs with MAAP API timeouts from before the fix belong here, not to an EV-specific cause.

## Remediation

None needed now (`deprecated`). If MAAP API timeouts come back, check first whether workers are calling the public URL again, and escalate to the MAAP team.

## Note for triage

As of 2026-11-06, the team reports no general class of pipeline error remaining: new errors are looked at one by one, and some are EV-specific. Two other things seen that week were brief service outages, not failure modes: SDAP was offline for a short time, and 444 jobs sat queued during an AWS outage.

<!-- review:generated -->
## Review state

**Not reviewed by a person.** Drafted by `czdt-okf-interviewer/claude-opus-5-5` on 2026-11-07; nobody has checked it. The page is deprecated: it describes behavior that has been fixed or replaced.
<!-- /review:generated -->
