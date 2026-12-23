---
name: adversarial-robustness-tester
description: "Generate FGSM, PGD, and boundary adversarial examples for computer-vision models and measure robustness under attack. Use this skill when asked to adversarially test a classifier or detector, craft epsilon-ball perturbation attacks, run a robustness benchmark, or harden a vision model before deployment in adversarial conditions."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [adversarial-examples, fgsm, pgd, robustness, vision-security]
related: [ml-engineering/metrics-computation-suite, ai-security-compliance/ai-red-team-reporter, visualization/publication-figure-maker]
prerequisites: []
outputs: [python, markdown, json]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Adversarial Robustness Tester

## When To Use

- A vision model deploys to a hostile environment (fraud checks, content moderation, autonomous perception) and needs adversarial testing.
- A robustness benchmark (CIFAR-10-style epsilon sweeps) must be run before sign-off.
- Adversarial training is planned and baseline attack success rates are needed.
- A certification or client review asks for evidence under FGSM/PGD attacks.
- A model unexpectedly flips on near-duplicate images and the boundary behavior needs mapping.

## Workflow

1. Freeze the evaluation protocol: dataset split, epsilon grid (e.g., 0.01 to 0.1 in L-inf), attack iteration counts, and step sizes.
2. Run the clean baseline and record accuracy before any perturbation.
3. Implement FGSM as the single-step baseline; verify it reproduces the expected drop on a known model.
4. Implement PGD with 10 to 50 iterations and random starts; this is the reference attack.
5. Add a transfer test: craft examples on a surrogate and evaluate on the target to measure transferability.
6. Compute per-class attack success: which categories collapse first under epsilon.
7. Run the defense under test (adversarial training, input transformation, certification) and regenerate the sweep.
8. Plot accuracy versus epsilon for each attack and defense combination.
9. Report the smallest epsilon where robust accuracy drops below the accepted threshold.
10. Attach the full config (seeds, steps, norms) so the benchmark is reproducible.

## Inputs

- The model checkpoint and its preprocessing pipeline (normalization, resizing).
- A held-out evaluation set with ground-truth labels.
- The epsilon grid and norm (L-inf unless specified).
- The accepted robust-accuracy threshold at each epsilon.

## Outputs

- A robustness report: clean accuracy, FGSM/PGD curves, per-class breakdown.
- Attack implementation scripts with fixed seeds and configs.
- The smallest epsilon breaching the threshold, per attack.
- Defense comparison curves if a defense was evaluated.

## Key Rules

- Perturbations are computed in the same normalized space the model consumes, or the attack is invalid.
- Every attack respects the epsilon budget exactly; clipping back to the valid pixel range is mandatory.
- PGD with random starts is the reference; FGSM alone understates risk.
- Fixed seeds for every run; the benchmark must reproduce to the digit.
- Per-class results are mandatory: aggregate robustness hides the first class to fall.
- Transfer attacks are reported separately from white-box results.
- Epsilon values are stated in the input's native scale (0-255 or 0-1), never ambiguous.
- A defense is credited only against attacks run after the defense, never against cached examples.

## Examples

```python
"""FGSM and PGD attack steps for an L-inf threat model.

The functions operate on batched tensors with gradients; the caller
provides the model, the loss, and the epsilon budget. Clipping keeps
every adversarial example inside the valid input range.
"""

def FgsmStep(model, lossFn, images, labels, epsilon):
    # Single-step sign-gradient attack.
    images = images.clone().detach().requires_grad_(True)
    outputs = model(images)
    loss = lossFn(outputs, labels)
    loss.backward()
    perturbed = images + epsilon * images.grad.sign()
    return perturbed.clamp(0.0, 1.0).detach()


def PgdAttack(model, lossFn, images, labels, epsilon, alpha, iterations, randomStart=True):
    # Iterative attack with random restart inside the epsilon ball.
    delta = torch.zeros_like(images)
    if (randomStart):
        delta.uniform_(-epsilon, epsilon)
        delta = torch.clamp(images + delta, 0.0, 1.0) - images
    for _ in range(iterations):
        perturbed = (images + delta).clone().detach().requires_grad_(True)
        outputs = model(perturbed)
        loss = lossFn(outputs, labels)
        loss.backward()
        step = alpha * perturbed.grad.sign()
        delta = delta + step
        delta = torch.clamp(delta, -epsilon, epsilon)
        delta = torch.clamp(images + delta, 0.0, 1.0) - images
    return (images + delta).detach()


def RobustAccuracy(model, loader, attackFn, device) -> float:
    # Fraction of predictions that survive the attack unchanged and correct.
    correct = 0
    total = 0
    for images, labels in loader:
        images, labels = images.to(device), labels.to(device)
        advImages = attackFn(images, labels)
        predictions = model(advImages).argmax(dim=1)
        correct += int((predictions == labels).sum().item())
        total += labels.size(0)
    return correct / max(total, 1)
```
