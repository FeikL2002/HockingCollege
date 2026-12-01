# Incident Triage and Escalation Playbook

**Course:** CYBR-2102 - Cisco CCNA Security  
**Semester:** Autumn 2026  
**Knowledge Area:** Organizational Security  
**Skills Demonstrated:** Evidence preservation, triage, competing-hypothesis analysis, response ownership, escalation, recovery verification, and concise handoffs  
**Crosscutting Concepts:** Confidentiality, Integrity, Availability, Risk, Adversarial Thinking, Systems Thinking, Responsible AI  
**Updated:** December 1, 2026

[Portfolio index](../README.md) | [System Security](../System-Security/Data-to-Decision-Playbook.md) | [Connection Security companion](../Connection-Security/Network-Evidence-Review.md)

## Overview

This playbook turns an alert into a documented investigation decision that another analyst can evaluate. It keeps four questions visible: what the evidence establishes, what remains unknown, what should happen next, and who can authorize it.

Use it for authorized training or organizational investigations. An alert is an investigative lead. Its urgency, reputation labels, location differences, or event count do not by themselves establish compromise. This procedure does not grant access, incident-command authority, or permission to change a system.

## What Was Done

The procedure was developed from Week 8 evidence collection, incident-handling exercises, and a guided investigation simulation. The system-information collection and simulation were actually operated and recorded with Codex assistance. This public artifact presents the reusable method and a separate original fictional example. Original logs, vendor screens, course answers, scores, and private review records remain in the course evidence collection.

## Ordered Triage Procedure

| Step | Input and action | Evidence recorded | Owner and boundary |
|---|---|---|---|
| 1. Register the trigger | Read the original alert and identify the specific question, case, account/asset, original interval, timezone, and permitted environment. | Case ID; source and collection date; trigger; known scope; missing context. | Intake analyst. Request approval before expanding access or scope. |
| 2. Preserve the source | Preserve original exports and relevant volatile data using the approved collection procedure. Record commands and collection effects. Work from copies. | Evidence ID, origin, start/end time, timezone, collector role, file hash where useful, private location, and handling history. | Authorized collector. Do not shut down, isolate, or wipe a system merely to collect evidence. |
| 3. Validate identity and coverage | Check the full indicator, host/account attribution, timestamp format, actual fields, and source coverage. Compare relevant raw records with the summary. | Identity match; query/filter/window; source coverage and gaps; exact field or row supporting the claim. | Investigating analyst. External reputation remains context until local evidence corroborates it. |
| 4. Test competing explanations | Separate observed facts from inferences. Compare the suspicious explanation with a plausible legitimate explanation. Identify the next evidence that distinguishes them. | Claim-to-evidence table; confidence and limitations; alternative; unresolved questions. | Analyst, with senior review for material uncertainty. A missing record in incomplete data is not proof of absence. |
| 5. Make a triage recommendation | Evaluate the organization's incident criteria, potential impact, evidence strength, and time sensitivity. Recommend investigate, escalate, or close with a reason. | Decision basis; urgency rationale; missing evidence; proposed recipient and response deadline. | Analyst recommends. Designated lead owns incident declaration, prioritization, and closure under policy. |
| 6. Hand off and obtain authorization | Send a concise, traceable handoff to the appropriate role. Separate completed work, recommendations, approvals, and pending tasks. Record actual acceptance. | Handoff version; evidence references; next check; approver; approval scope/time; recipient acceptance if received. | Receiving analyst/incident lead. A plan, queued task, or successful workflow run is not proof of containment. |
| 7. Verify outcomes and improve | After authorized action, test the intended technical/business outcome and monitoring coverage. Preserve unresolved risks and lessons. | Action result; recovery criteria; test evidence; residual risk; closure approval; improvement owner/date. | System/service owner validates restoration; incident lead authorizes closure. One clean check is insufficient by itself. |

### Workflow

**Trigger → scope and preserve → validate records → test alternatives → investigate / escalate / propose closure → authorized response → verified recovery and improvement.**

If a source is missing or unreliable, return to evidence collection. If an approval or owner acceptance is missing, keep the action pending. Do not convert a recommendation into a completed action in the narrative.

## Decision and Authority Table

| Decision | Conditions to document | Next action | Approval limit |
|---|---|---|---|
| Continue investigating | A credible lead exists, but identity, outcome, scope, or coverage is unresolved. | Preserve available records and request the specific corroborating source. | Analyst uses existing authorized read access; new scope/access needs approval. |
| Escalate promptly | Evidence meets organizational escalation criteria, suggests material impact, or needs authority the analyst does not hold. | Provide facts, uncertainty, impact rationale, and a concrete recommendation to the incident lead. | The lead decides incident classification and response authorization. An alert label alone does not make that decision. |
| Propose closure | The lead is adequately explained, relevant coverage is sufficient, contradictory evidence is resolved, and no required follow-up remains. | Document the explanation, checks performed, residual uncertainty, and monitoring/follow-up owner. | Authorized case owner or lead approves closure; AI cannot approve it. |
| Perform containment or recovery | The action, target, business risk, evidence impact, rollback, and success criteria are understood. | Execute only the approved action, then verify its actual result. | Named incident authority and relevant system owner authorize according to policy. No universal automatic isolation rule is assumed. |

## Reusable Handoff Template

```text
Case / authorized scope:
Trigger and original event time + timezone:
Collection time and source coverage:
Supported observations with evidence IDs and exact fields:
Interpretation / confidence:
Unknowns and alternative explanation:
Work actually performed and its results:
Recommended next evidence check:
Proposed receiving role and urgency rationale:
Approval needed before any response change:
Recipient acceptance / approval actually received, or pending:
Follow-up owner, due time, and success criteria:
```

### Required AI Handoff Method

1. Write the analyst's own notes first: four observations with evidence IDs and time/context, two unknowns, and an alternative explanation. Keep each training case separate.
2. Remove account names, private system details, vendor questions/answers, and raw evidence from the AI input. Use the approved tool and retain the actual tool/date/prompt/response privately.
3. Ask for a concise handoff restricted to those notes. Require evidence references, uncertainty, proposed next check and receiving role. Require proposed actions to remain proposals.
4. Personally verify two material statements against original sources. Record the exact source/field and result, including whether any action was only proposed or lacked authorization.
5. Correct unsupported claims, preserve the analyst's final judgment, and mark a note "Analyst reviewed" only after that review has actually occurred. Obtain genuine partner/instructor feedback when the course requires it.

## Evidence: Original Fictional Practice Example

The following records are invented for this playbook. They are not vendor simulation answers, production events, or evidence of work for a real client. All example times are UTC on December 1, 2026.

| ID | Invented record | Supported observation | Limit |
|---|---|---|---|
| P1 | 09:00 - An authentication record for demo-user reports a successful sign-in from 198.51.100.24. | The supplied record labels that authentication successful. | It does not establish the person's identity or approval. |
| P2 | 09:08 - A second record for demo-user reports a successful sign-in from 203.0.113.18; a location rule raises an alert. | Two different source addresses appear eight minutes apart. | Geolocation, shared egress, session linkage, and clocks need validation. |
| P3 | 09:12 - The case contains a proposed identity-provider review task, still unassigned; no response action is recorded. | A next step was documented but has not been assigned or completed. | A task entry is not a containment result or receiving-owner acceptance. |
| P4 | 09:15 - The authorized-user/VPN context and endpoint telemetry have not been supplied. | Two material evidence gaps remain. | No supported conclusion about endpoint execution or the legitimacy of travel is available. |

**Decision:** Continue investigating and hand off to an identity analyst. Approved VPN/shared egress is a plausible alternative to account misuse. Request original sign-in/session/MFA and known egress context. Seek incident-lead approval before any account or session change.

**Example handoff - fictional, authored illustration:**

> Two supplied authentication records show successful sign-ins for demo-user from different source addresses eight minutes apart [P1-P2]. A location rule raised an alert, but the records do not establish who controlled the sessions. Approved VPN or shared egress remains a plausible explanation. User/VPN context and endpoint telemetry are missing [P4]. A proposed identity-provider review task remains unassigned, with no response action recorded [P3]. The recommended next step is for an identity analyst to compare original session and MFA records, validate timestamps, and confirm authorized activity and known egress. Account restrictions or session revocation require the designated incident authority's approval. Keep the case open pending corroboration and an accepted handoff; no containment, confirmed compromise, or recovery is claimed.

This invented handoff is a teaching illustration, not a substitute for the actual Week 8 AI transcript or required student verification.

## AI Use and Verification

Codex assisted with the Week 8 lab/simulation operation, evidence organization, technical interpretation, and writing on December 1, 2026. Operator checks compared case classification and response-task completion with original saved screens. The resulting language preserves an unresolved classification and distinguishes applying a plan from completing response actions. A mismatch between a selected automation name and a later displayed result was retained as unresolved rather than described as a proven execution of the selected workflow.

The method also checks guidance currency against the primary NIST publication. NIST SP 800-61 Rev. 3, published April 2025, supersedes Rev. 2 and aligns incident response with CSF 2.0. Preparation spans Govern, Identify, and Protect; detection/analysis maps to Detect; response and recovery map to Respond and Recover, with improvement throughout. This is a method reference, not delegated authority. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

The operator's checks are not represented as independent student checks or real peer feedback. The private course verification record must identify the actual student review, corrections, and final judgment before claiming those requirements complete. Raw transcripts and original screenshots remain private. This public disclosure will be updated to reflect that completed review when available.

## Limitations and Reflection

This procedure is a training method, not an organization's approved response plan. Retention gaps, clock errors, misleading summaries, and missing endpoint/session context can change a conclusion. An automation success indicator confirms only what the recorded action result supports; it does not establish business recovery or authorize further actions.

The practical lesson is to make the next decision testable. A useful handoff names the evidence, uncertainty, next check, and receiving role. Separating a case label from an evidence-supported conclusion, and a planned response from its verified outcome, prevents an incoming analyst from inheriting an unsupported claim.

## Cybersecurity and Professional Connection

Tier 1 analysts can document the lead and evidence boundary; Tier 2 or specialist analysts can test the competing explanations. Incident leads, identity teams, and system owners retain their respective decision and execution responsibilities. Clear evidence references and approval records support accountability, integrity, and risk-based response. This artifact does not claim professional incident-response employment or a community-client engagement.

## Sources

- [NIST SP 800-61 Rev. 3 - current incident-response guidance](https://csrc.nist.gov/pubs/sp/800/61/r3/final), April 2025; publication status checked December 1, 2026.
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework), for organizational cybersecurity risk outcomes.
- Hocking College CYBR-2102 Week 8 instructions and Cisco NetAcad learning activities, Autumn 2026. Course originals are retained privately; this procedure, tables, template, and fictional example are original explanatory work prepared with disclosed assistance.

