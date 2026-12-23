---
name: data-storyteller
description: "Convert analytical findings into narrative-driven business presentations: message hierarchy, evidence sequencing, and audience-calibrated language. Use this skill when asked to present analysis to executives, turn findings into a decision narrative, build a data-driven story arc, or write insight summaries that drive action."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [data-storytelling, narrative, executive-communication, insights, presentations]
related: [data-storytelling/narrative-arc-designer, business-intelligence/kpi-dashboard-designer, visualization/publication-figure-maker]
prerequisites: []
outputs: [markdown, python]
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

# Data Storyteller

## When To Use

- An analysis must become a presentation that drives a decision.
- Executives need findings in their language, not the analyst's.
- A story arc must organize evidence, not just decorate it.
- Insight summaries must land as actions, not observations.
- A data narrative must survive being retold without the analyst.

## Workflow

1. Start with the decision and the recommendation; the analysis supports it, it is not the protagonist.
2. Write the headline test: the entire story stated in one sentence a VP can repeat; if it cannot be, it is not done.
3. Structure the arc: situation, complication, resolution — the audience feels tension before the answer lands.
4. Sequence the evidence: each chart makes exactly one point, and the points build in order; a chart making two points makes none.
5. Calibrate the language to the audience: numbers become comparisons, rates become outcomes, and jargon becomes consequence.
6. Choose comparison anchors: versus target, versus last period, versus peer — a number alone persuades nobody.
7. Anticipate the objections: the skeptical executive's top three questions get pre-answered slides.
8. End with the ask: the decision, the owner, and the cost of not deciding.
9. Design for retelling: the deck works forwarded without the presenter; the one-liner survives intact.
10. Rehearse the 30-second version; if it cannot be told briefly, it cannot be remembered at all.

## Inputs

- The analytical findings and their confidence.
- The audience, their decisions, and their objections.
- The recommendation the evidence supports.
- The time and format constraints of the presentation.

## Outputs

- A story arc with a one-sentence headline that passes the repeat test.
- An evidence sequence: one point per chart, building in order.
- Audience-calibrated language with comparison anchors.
- An ending with the decision, owner, and cost of inaction.

## Key Rules

- The recommendation leads; the analysis is the supporting actor, not the plot.
- One chart, one point; a chart that needs a paragraph of explanation is a table or a rewrite.
- Numbers carry anchors — target, prior period, or peer; naked numbers persuade only the already-convinced.
- Uncertainty is stated in audience terms: 'the effect is between 2 and 5 percent', not 'p equals 0.04'.
- Objections are pre-answered; the skeptic's question answered before it is asked.
- Every story ends in an ask: decision, owner, and the cost of deciding nothing.
- The deck survives forwarding: captions and titles carry the story without the presenter.
- The 30-second version exists; stories that cannot be brief cannot be retold.

## Examples

````markdown
## Story arc: from analysis to decision (worked skeleton)

**Headline (the repeat test):**
"Free-tier onboarding loses 41% of signups at the email-verification
step; auto-verifying during signup recovers ~$310k ARR this quarter."

**Arc:**

1. **Situation** — "Signup growth hit plan (12.4k/week), but activation
   is 22% under target."
   Chart: signup volume vs activation rate, 12 weeks. One point:
   the gap.

2. **Complication** — "The gap is not distributed; one step owns it."
   Chart: funnel with email-verification carrying the 41% drop,
   versus the next-worst step (7%). Anchor: 41% vs 7%.

3. **Evidence** — "Auto-verification tested on 5% of traffic for 3
   weeks: activation +9.2 points, CI [7.1, 11.3], support tickets -14%."
   Chart: treatment vs control with the interval. One point: it works
   and we know how well.

4. **Objection pre-answers** —
   - "Fraud risk?" — phone-verification volume unchanged (p 0.7).
   - "Deliverability?" — bounce rate flat (CI includes 0).
   - "Cost?" — $1.1k/month in verification API spend, shown on the slide.

5. **Resolution / the ask** — "Roll out to 100% on Monday; owner: growth
   platform; review at 2 weeks. Not deciding costs ~$310k ARR per
   quarter while the effect is verified."

**Retelling check:** the headline alone carries the decision; the
deck forwarded to a VP who missed the meeting lands the same ask.
````
