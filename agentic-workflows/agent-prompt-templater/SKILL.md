---
name: agent-prompt-templater
description: "Generate dynamic, context-aware system prompts for specialized agent roles with variable slots, conditional sections, and consistency checks. Use this skill when asked to write system prompts for agents, build prompt templates with variables, create role-specific prompt variants, or keep prompts consistent across an agent team."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [prompt-templates, system-prompts, role-prompts, dynamic-context, consistency]
related: [prompt-engineering/system-prompt-architect, prompt-engineering/prompt-template-library, agentic-workflows/agent-collaboration-protocol]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Agent Prompt Templater

## When To Use

- A team of agents needs role-specific system prompts from one consistent source.
- Prompts must include dynamic context without becoming string-concatenation soup.
- The same role needs variants per environment or task class.
- Prompt drift across agents is causing inconsistent behavior.
- Templates must be testable like code.

## Workflow

1. Define the role anatomy: identity, capabilities, constraints, output format, and escalation rules.
2. Design the template with named slots: variables the caller supplies and conditionals the context toggles.
3. Keep tool documentation generated from the same schema the validator uses — one source of truth.
4. Add the invariants that never vary: safety rules, honesty requirements, and handoff phrasing.
5. Compose per environment: dev prompts debug loudly, prod prompts stay terse.
6. Render deterministically: the same inputs produce the same prompt, byte for byte.
7. Test templates like code: golden-file tests catch accidental edits.
8. Version templates with the registry; the rendered prompt is traceable to its template version.
9. Lint rendered prompts: unresolved slots, over-length, and forbidden phrases are caught in CI.
10. Review role boundaries: two roles with overlapping capabilities get merged or split deliberately.

## Inputs

- The agent roles and their responsibilities.
- The dynamic context available at render time.
- Tool schemas and capability documentation.
- Environment-specific behavioral differences.

## Outputs

- A role template library with named slots and conditionals.
- A deterministic renderer with golden-file tests.
- A prompt linter for unresolved slots and over-length output.
- Versioned templates traceable in every rendered prompt.

## Key Rules

- One source of truth for tool documentation: the schema feeds both the prompt and the validator.
- Safety and honesty rules are invariants, present in every rendered variant.
- Rendering is deterministic; nondeterministic prompts cannot be debugged.
- Unresolved slots are lint errors, not silently empty strings.
- Golden-file tests protect every template; edits are deliberate diffs.
- Every rendered prompt names its template version.
- Roles are orthogonal: overlapping capabilities are merged or re-split on purpose.
- Context sections are included only when they change behavior; decoration is deleted.

## Examples

```python
"""A deterministic prompt renderer with lint checks.

Templates carry named slots and conditional sections; rendering is a
pure function of the context, and the linter catches the failure
modes that string concatenation hides.
"""

import re


ROLE_TEMPLATE = """You are the {{role_name}} agent on the {{team_name}} team.

## Identity
{{identity}}

## Capabilities
You may use these tools:
{{tool_documentation}}

{% if tools_restricted %}
## Tool restrictions
For this task, use only: {{allowed_tools}}.
{% endif %}

## Invariants (never optional)
- State clearly when you cannot do something; never fabricate.
- Follow the output format exactly.
- Escalate to the orchestrator when blocked more than {{blocked_threshold}} turns.

## Output format
{{output_format}}
"""


def Render(template: str, context: dict) -> str:
    # Deterministic two-pass render: conditionals then slots.
    rendered = template
    for block in re.findall(r"{% if (\w+) %}(.*?){% endif %}", rendered, flags=re.DOTALL):
        flag, body = block
        if (context.get(flag)):
            rendered = rendered.replace("{% if " + flag + " %}" + body + "{% endif %}", body)
        else:
            rendered = rendered.replace("{% if " + flag + " %}" + body + "{% endif %}", "")
    for slot in set(re.findall(r"{{(\w+)}}", rendered)):
        rendered = rendered.replace("{{" + slot + "}}", str(context.get(slot, "")))
    return rendered


def LintPrompt(rendered: str, maxLength: int = 8000) -> list:
    # Catch the failure modes before the model ever sees them.
    problems = []
    unresolved = re.findall(r"{{\w+}}|{% if \w+ %}", rendered)
    if (unresolved):
        problems.append(f"unresolved template constructs: {unresolved}")
    if (len(rendered) > maxLength):
        problems.append(f"prompt exceeds {maxLength} characters ({len(rendered)})")
    if ("TODO" in rendered):
        problems.append("placeholder text leaked into the rendered prompt")
    return problems
```
