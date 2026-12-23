---
name: llm-infrastructure-provisioner
description: "Deploy scalable LLM serving infrastructure with Terraform and Helm: GPU node pools, inference server deployments, autoscaling, and storage. Use this skill when asked to provision GPU infrastructure for inference, write Terraform for LLM serving, configure autoscaling for variable load, or set up a production inference platform."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [infrastructure, terraform, helm, gpu-clusters, autoscaling]
related: [llmops-production/gpu-resource-allocator, devops/terraform-module-author, devops/kubernetes-manifest-builder]
prerequisites: []
outputs: [python, hcl, yaml, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Infrastructure Provisioner

## When To Use

- Self-hosted LLM serving needs reproducible infrastructure.
- GPU node pools must autoscale with inference load.
- Terraform and Helm modules for the inference platform need authoring.
- Environments (dev, staging, prod) must be provisioned consistently.
- Cost controls are required on GPU spend.

## Workflow

1. Size the platform: model memory, KV-cache budget, target concurrency, and requests per second.
2. Write the Terraform layer: node pools with GPU labels, taints, and autoscaling bounds per environment.
3. Write the Helm layer: inference server deployment, service, config maps, and health probes.
4. Configure autoscaling on a real signal (queue depth or tokens per second), never raw CPU.
5. Attach storage: model weights on read-only volumes or object storage with warmup jobs.
6. Wire observability at provisioning time: metrics server, dashboards, and alerts deploy with the stack.
7. Set cost guards: budget alerts, scale-to-zero for dev, and off-hours downscaling.
8. Codify the environment differences: same modules, different values files.
9. Test the full lifecycle in staging: scale up, node failure, rollout rollback.
10. Document the runbook: provisioning, scaling behavior, and the cost model.

## Inputs

- The serving requirements: models, target throughput, latency SLOs.
- The cloud provider and its GPU availability.
- The Kubernetes platform and existing tooling.
- Budget constraints and environment topology.

## Outputs

- Terraform modules for GPU node pools with autoscaling bounds.
- Helm charts for the inference servers with probes and config.
- Autoscaling configuration on inference-relevant signals.
- Cost guards: budgets, scale-to-zero, and the documented cost model.

## Key Rules

- Infrastructure is code; console changes are drift incidents.
- Autoscaling reacts to inference signals (queue depth, tokens per second), not CPU.
- Dev and staging scale to zero; GPUs idling on dev are budget fires.
- Model storage is read-only and shared; every pod does not download its own weights.
- Health probes cover readiness (model loaded) distinct from liveness (process alive).
- Every environment is the same modules with different values — divergence is a defect.
- Cost alerts fire before the budget is exceeded, with an owner.
- Node failure and rollout rollback are rehearsed in staging before prod exists.

## Examples

```hcl
# GPU node pool for LLM inference with autoscaling bounds.
resource "aws_eks_node_group" "inference_gpu" {
  cluster_name    = var.cluster_name
  node_group_name = "inference-gpu"
  node_role_arn   = var.inference_node_role_arn

  # Autoscaling bounds: the platform signal scales inside this range.
  scaling_config {
    desired_size = var.gpu_desired
    min_size     = var.gpu_min
    max_size     = var.gpu_max
  }

  # GPU instance types with label and taint for inference-only scheduling.
  instance_types = var.gpu_instance_types
  labels = {
    "node.pool"     = "inference-gpu"
    "workload.type" = "llm-inference"
  }
  taints {
    key    = "nvidia.com/gpu"
    value  = "dedicated"
    effect = "NO_SCHEDULE"
  }

  tags = local.common_tags
}

# Budget guard: alert before the month's GPU spend is exceeded.
resource "aws_budgets_budget" "gpu_spend" {
  name         = "inference-gpu-monthly"
  budget_type  = "COST"
  limit_amount = var.gpu_monthly_budget
  time_unit    = "MONTHLY"

  notification {
    comparison_operator        = "GREATER_THAN"
    threshold                  = 80
    threshold_type             = "PERCENTAGE"
    notification_type          = "EMAIL"
    subscriber_email_addresses = [var.budget_alert_email]
  }
}
```
