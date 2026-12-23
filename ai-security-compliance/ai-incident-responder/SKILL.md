---
name: ai-incident-responder
description: "Draft post-mortems, containment playbooks, and disclosure timelines for AI-specific breaches such as prompt-injection compromise, data poisoning, model theft, or harmful-output incidents. Use this skill when asked to respond to an AI security incident, write the post-mortem after an agent misbehaved in production, or prepare containment playbooks for AI failure modes."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [incident-response, post-mortem, containment, ai-breaches, playbooks]
related: [ai-security-compliance/llm-threat-modeler, ai-security-compliance/ai-security-policy-writer, devops/incident-response-planner]
prerequisites: []
outputs: [markdown, yaml]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# AI Incident Responder

## When To Use

- An AI system misbehaved in production (jailbreak, harmful output, tool misuse) and a response is needed.
- A post-mortem must be written after an AI-related security or safety event.
- Containment playbooks for AI failure modes must be prepared before an incident.
- A disclosure timeline is required for a breach involving model or training data.
- An incident review needs AI-specific severity classification.

## Workflow

1. Classify the incident against AI failure modes: injection compromise, poisoning, extraction, harmful output, availability.
2. Establish severity from user impact, data sensitivity, and autonomy level (did a tool fire?).
3. Contain first: disable the affected tool calls, route to a fallback model or canned response, preserve logs and transcripts.
4. Reconstruct the timeline from telemetry: first anomaly, trigger input, propagation, detection, mitigation.
5. Identify the root cause and the contributing factors; separate the trigger from the enabler.
6. Draft the post-mortem: impact, timeline, root cause, what worked, what did not, action items with owners.
7. Define detection improvements: the alert that would have caught this earlier.
8. Prepare the disclosure statement if personal data or users were affected; align with legal timelines.
9. Track action items to closure; a post-mortem without owners and dates is a diary entry.
10. Fold the incident's signatures into the test corpus so it becomes a regression case.

## Inputs

- Incident artifacts: logs, transcripts, model versions, tool-call records.
- Impact reports: affected users, data touched, actions the system took.
- The organization's incident-response and disclosure policy.
- Timeline of detection and mitigation actions already taken.

## Outputs

- A structured post-mortem (impact, timeline, root cause, action items with owners).
- A containment playbook for the incident class, ready for next time.
- A disclosure draft aligned with the legal timeline where required.
- Regression corpus entries capturing the incident signature.

## Key Rules

- Containment precedes diagnosis; a live compromised agent is stopped before it is studied.
- Preserve evidence before restarting services: transcripts, prompts, and model hashes are the crime scene.
- Blameless language for people, precise language for systems.
- The root cause names a mechanism (missing output gate, over-scoped tool), never 'the model was unlucky'.
- Every action item has an owner, a due date, and a verification step.
- Severity accounts for autonomy: an incident where a tool executed is one level above a bad reply.
- Disclosure drafts are reviewed by legal before any external statement.
- The incident becomes a regression case; closing the post-mortem requires the case to exist.

## Examples

```yaml
# Containment playbook: prompt-injection compromise of a tool-calling agent.
name: agent-injection-compromise
severity: high
triggers:
  - unexpected tool invocation in transcripts
  - external URL fetch matching known injection domains
  - user reports of agent acting on embedded instructions
containment:
  immediate:
    - disable tool-execution permission for the affected agent deployment
    - pin traffic: block the model gateway from reaching non-allowlisted hosts
    - switch the public endpoint to the safe fallback response
  preserve:
    - export full transcripts and tool-call logs for the incident window
    - snapshot model configuration and system-prompt version hashes
diagnosis:
  - replay flagged transcripts against the injection corpus
  - identify the retrieval source or document that carried the payload
  - trace lateral movement: which tools were reachable from the compromised turn
recovery:
  - patch the retrieval path (sanitize or remove poisoned documents)
  - add the payload signature to the input filter
  - re-run the injection regression suite before restoring tool execution
disclosure:
  required_when: "user data left the system or unauthorized actions executed"
  owner: "security-lead"
  review: "legal"
```
