---
title: "delegate-overview"
path: /harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/delegate-overview.md
depth: 4
in_degree: 12
out_degree: 8
images_b64: 1
---
### Architecture overviewDirect link to heading(architecture-overview)

Delegate 3.x implements a multi-layered task execution framework that separates concerns between routing, infrastructure management, and step execution.

#### Task execution layersDirect link to heading(task-execution-layers)

The delegate task framework consists of three distinct layers:
- **Transportation layer**: Handles routing of tasks to delegates and manages scheduling configuration, including timeouts, retries, and cron settings. This layer operates in Harness Manager.
- **Driver layer**: Manages launching and executing tasks on different platforms and infrastructures such as local Docker, VM pools, and Kubernetes clusters. This layer is implemented in the delegate.
- **Task layer**: Executes the actual step logic through module services and plugins. This layer is shared between Harness Manager and the delegate.

This separation ensures each component is responsible for a focused set of concerns, making the system more maintainable and extensible.

#### Transactional execution modelDirect link to heading(transactional-execution-model)

The core concept in Delegate 3.x is that each CI stage is modeled as a **transaction**. A transaction provides a shared state boundary for all tasks within a stage and guarantees the cleanup of resources created during execution.

Transactional execution is implemented through three task types:
- **Init**: Initializes the execution environment and persisted state. For example, this includes cloning source code repositories, setting up Docker networks and volumes, and establishing shared variables.
- **Execute**: Runs individual pipeline steps using the environment and state created during initialization.
- **Cleanup**: Removes all resources created during initialization and execution, including Docker containers, networks, volumes, and any running subprocesses.

All tasks belonging to the same transaction are assigned the same transaction ID and are routed to the same delegate group, ensuring state consistency throughout the stage lifecycle.

#### Infrastructure driversDirect link to heading(infrastructure-drivers)

Delegate 3.x supports multiple infrastructure drivers for executing transactional workloads:
- **Local driver**: Executes transactions directly on the host machine where the delegate runs. The init phase creates Docker networks and volumes, the execute phase can run commands directly on the host or within containers \(including support for containerless execution\), and the cleanup phase removes all Docker resources and terminates subprocesses.
- **VM driver**: Executes transactions on virtual machines provisioned from a pool. The init phase provisions a VM and prepares the execution environment, the execute phase forwards work to the provisioned VM, and the cleanup phase releases the VM back to the pool.
- **Kubernetes driver**: Executes transactions within a Kubernetes cluster. The init phase creates the necessary Kubernetes resources \(pods, services, volumes\), the execute phase forwards work to the initialized containers, and the cleanup phase removes all Kubernetes resources created during initialization.

The driver abstraction allows the same pipeline logic to run across different infrastructure types with consistent behavior.

### Task routing and selectionDirect link to heading(task-routing-and-selection)

Tasks are routed to delegates based on routing policies and delegate selectors specified in the task request. Delegate 3.x does not support the capability check framework used by the legacy delegate. When tasks must be routed to delegates with specific configurations or network access, selectors must be explicitly configured to target those delegates.

Go to [Use delegate selectors](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) to configure selector-based routing.

### Secrets managementDirect link to heading(secrets-management)

Delegate 3.x integrates with your secret engines to fetch and inject secrets into the task execution process. Secret identifiers are provided as part of the task request, and secret expressions in the task payload are automatically replaced with decrypted values at runtime. Secrets are never persisted to disk or written to logs in plain text. The delegate automatically masks sensitive strings in all log output to prevent accidental disclosure.

### Capacity management and queuingDirect link to heading(capacity-management-and-queuing)

Delegate 3.x introduces stage-level capacity management through the `MAX_STAGES` configuration setting. This setting limits the number of concurrent stages a delegate can execute. When a delegate reaches its capacity limit, additional stage requests are queued on the server side until capacity becomes available.

This approach prevents resource exhaustion on the host machine and provides consistent performance. The queuing mechanism ensures work is not lost and is processed as soon as delegate capacity becomes available.

Task cancellation is supported for local \(Docker\) infrastructure, allowing running tasks to be terminated when a pipeline is aborted or canceled.

![][img-1]

Queuing

For details on configuring capacity limits, use cases, and how stages are distributed across delegates, go to [Capacity-Based Stage Queuing](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/capacity-based-stage-queuing.md).

### Standalone tasksDirect link to heading(standalone-tasks)

Not all delegate tasks fit the transactional model. Delegate 3.x supports standalone tasks through the CGI \(Common Gateway Interface\) driver. CGI is a protocol for executing binaries through an HTTP interface, suitable for lightweight synchronous operations that don't require the full transaction lifecycle.

Examples of standalone tasks include connector validation tests and Git repository status checks. These operations complete quickly and don't create persistent resources that require cleanup.

### Logging and observabilityDirect link to heading(logging-and-observability)

Delegate 3.x implements structured logging where each request creates a log client that is passed to task handlers. Logs include label context such as task identifiers, transaction IDs, and step names, making it easier to trace execution across distributed systems.

Remote logging to centralized services can be enabled through configuration. All sensitive strings are automatically masked before logs are written. The delegate publishes metrics about task execution, capacity utilization, and system health.

Go to [OpenTelemetry observability](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/configure-opentelemetry-observability.md) to export delegate logs and metrics to your own observability stack.

### Legacy task supportDirect link to heading(legacy-task-support)

When integration with legacy delegate functionality is required, Delegate 3.x can use a delegate-sidecar mechanism. The sidecar runs alongside Delegate 3.x and handles execution of specific tasks that require legacy delegate implementations. This bridge mechanism enables gradual migration and ensures compatibility during the transition period.

### System requirementsDirect link to heading(system-requirements)

Delegate 3.x runs on infrastructure managed by you. It requires outbound network access to Harness Manager and to any external systems referenced in pipelines, including source code repositories, artifact registries, secret managers, and deployment targets.

Because the delegate runs directly on the host machine rather than in a container with resource limits, capacity planning should account for the expected workload. Resource consumption depends on the number of concurrent stages configured through `MAX_STAGES` and the resource requirements of the steps being executed.

### Proxy configurationDirect link to heading(proxy-configuration)

For environments that require proxy servers for outbound connectivity, the delegate supports standard proxy configuration. Proxy settings can be specified in the delegate configuration file.

Go to [Configure delegate proxy settings](../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/proxy/configure-delegate-proxy-settings.md) to configure proxy settings for the delegate.

### Future enhancementsDirect link to heading(future-enhancements)

Several capabilities are planned for future releases:
- **Perpetual tasks**: A framework for long-running background tasks such as artifact polling for triggers. This capability is not yet implemented in Delegate 3.x.
- **Enhanced connector support**: Expanded support for additional source code management systems, artifact repositories, and cloud providers.
- **Mutual TLS**: Support for mutual TLS authentication for enhanced security in zero-trust environments.

### Next stepsDirect link to heading(installation-and-configuration)

Continue with one of the following topics:
- [Install Harness Delegate](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-macos.md): Detailed installation instructions and configuration options.
- [Feature Parity](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md): A detailed comparison with the legacy delegate, current support status, and the development roadmap.
- [Legacy delegate documentation](../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-concepts/delegate-overview.md): Information about the legacy delegate.

| [Previous Delegate 3.x \(Closed Beta\)](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta.md) | [Next Feature Parity](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CLOSED BETA**

Delegate 3.x is currently in closed beta and available only to select users. The product team determines access based on current supported use cases. Go to [Feature Parity](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) for the latest details.

Delegate 3.x is a lightweight service that runs in your infrastructure to execute pipeline work. Unlike the legacy delegate, which is deployed as a container application in Kubernetes or Docker environments, Delegate 3.x uses a transaction-based execution model, with stages executed as a sequence of initialization, execution, and cleanup tasks. This model provides consistent stage execution across different infrastructure types and ensures reliable cleanup of resources created during stage execution.

Delegate 3.x operates alongside the legacy delegate. The legacy delegate continues to support the full range of Harness modules and capabilities. In contrast, Delegate 3.x provides full parity across all modules on Harness Cloud \(hosted\) and focuses on CI pipelines when self-hosted on a local machine or Kubernetes cluster, using a unified task framework optimized for those workloads.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAx8AAAF0CAMAAAB11nQnAAABTWlDQ1BpY2MAAHjafdDPSgJRFMfx7/QHqTSiIiJazKZFYCU6tYg2phGBi0ELq904ThroNIwT0c6HkHoD6c8DSNSiRwiCgiBoUQTRLnBTMl2dhVLUOVzuhx+cy+VAl1+zrEIPUDQdO7m6LG9ubcu+NyQC9DHHiKaXrKiqJgBa96+q3yEB3M4036qeL55JL8+pY2P+Ij2YfeX/6s8aJR34AhTdsh2QQoB64FhNl4FRW3xKuIJwzvMJwhnPVwjb68mY8A0wpOe1rPATEMx05LkOFwv7Ol5JgN8wN1LAODBJnBUSomVSRFAIi46T/mNGac3E2MPiEJtdcuRxkIliiS5gCK9hojNLUDhMSJyF5q5/7rCdlR9haRgkpZ2pATg1YcxoZ1PvMFGGy4ql2RrglVTvKe1Ewp4HatB75LofafBNQ+PedT9rrtuoQvcDXNe/Af0BY36Q4aI0AAACo1BMVEX4+PgjIyNnZ2cYGBjJyclTU1P///+JiYnExMT6+vpNTU38/Pz5+flMTEyGhoalpaX7+/vc3Nw/Pz8tLS04ODifn5/x8fHR0dG7u7s8PDz29vahoaHX19fGxsbIyMgxMTFbW1uzs7Ps7Ozu7u7p6en9/f3T09O5ublUVFRJSUl5eXl8fHwrKyuTk5NdXV2RkZGmpqbU1NRpaWno6OiQkJCvr69WVlZOTk7S0tKYmJjr6+tjY2ONjY3a2trCwcKgoKCPj4/+/v6AgICoqKicnJzm5uZPT0/KysqVlZWenp63t7fk5OSUlJS+vr5sbGxlZWWkpKSDg4OLi4tERETDw8OampqOjo6MjIzFxcXHx8eioqLOzs7d3d2bm5unp6ejo6Nvb2+6urpLS0uIiIgpKSkXFxcZGRlaWlp/f3+1tbWBgYFXV1fLy8s3Nzc9PT0uLi5cXFxDQ0NGRkYzMzMiIiJVVVVBQUEcHBw+Pj5ISEgnJydkZGTDwsNAQEAbGxsgICBRUVFKSkpeXl52dnYlJSWdnZ1hYWE5OTksLCwdHR3W1tZiYmJycnKIh4hSUlLNzc2ysrKurq5NTE1oaGjCwsKZmZm8vLx+fn4TExOCgoJ7e3vQ0NDg4ODw8PBtbW2SkpJ1dXWxsbHi4uKrq6sWFhZgYGC0tLRxcXGXl5epqalzc3Pb29tHR0e9vb2qqqpubm5wcHBZWVlFRUX19fWKioqsrKzy8vLZ2dnMzMzt7e2EhISwsLDV1dVfX193d3dmZmZ4eHhYWFhCQkLY2Nitra1QUFBqamrBwcHe3t40NDTPz8/q6urj4+Nra2vl5eW2trb09PQeHh7f398mJibh4eGHh4f39/fz8/PAwMDv7++FhYV9fX2/v790dHTn5+cSEhKWlpZcPzWGAAAaqElEQVR42uzTMWsTcQCG8Wd0Eiqlg6KptGhL00mKOBl00i7i4uK3EgfR6iAoBhFrStQqd2dEpdamiQl3Xgv++1GUNOnRNNBmf37z844vkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJkiRJknSMehRFC/fOc2Aiyhlt8xcjPF7be8JJXX8OnzksT5IM4G40A3yKmsCP6CvQTU7Rl756u/roJzyMek4PQli+WZ3euQStqGe3aIfN3llYSpHG8DHMx9OTIWHgQrjCaJ1tjnoW4tXwghOq7nCuwWHNEG4D90P4C2dLoQLMbDQyWvONOn0vw5dkMlxmLY7LnThOBiG/y6Vo/V24SBZex/9tFe2QvNOothOksf6xBFTCNpAvD/6RdjMAmi0A8okMKJpC1rkGT6+yb7MOkHabAEzNUoyhmQJQGfGPLWCx948/YbdcAz6EdW6039OXhz1Iz8wBfP8GB+HUxlwOtQelWhbeDLVDFtsr3AorSOP+g/I/duzvJ607DuP4c9Gk3CiBKFERWFfijxbajVWpuqZm0XixmazNrGnWpRf7X3a1mBpdlqXtNjUQpeC0TsUpEaEUEBG+HhQpzudf2fccD4dk3tR7Xnckz+fynXM4PgwOkdmo1kdQIatr+L6FoqcXnW9JmtFO3tU32p0ZcPDzoBuIe6DKyF1+Dd+Q7HVD3CH97tox2lxUFhELvSDpFRvA0G6GNy76WFF/W3fVPnz+B9rTBPf4mNP1DJmvAMlrtT6MoYNdkDLLZdnH5S1mwqoRSMVD4JYooqHhyn0MWfGvMrsZ8NhkH88Yn18QrTbPnTcLDCOWeDUfUFDhu7K+gZRPAaEmSG/EV1C1+O/vC/s+7ZUIH4KKo6s9UDu28M/SZ9yJhdZ+tH5a4g3kWNj6o/OijyAL6OQcz5GjGU2rkNb8DKHOTu4tbqLWhzH0ssNIaCourRtbzdIvKgc0JitfoKHh6n3EXRC7TucSHbKPAUaczqapaxwD+sNIls5PfyfAQm0DKc1XG8IMIOkKv4akPQ6iya1oeWdBDINVwMs1/XiJ58D4aCykvV/tBWBXisb71exP7/E4dionrTzfaKUFQLGJAaCu816KNNf6MIZVRQ2T5Kz+/+N5fXvJ2JOsdRQNDVfuY29qkMIlFWQfv9IlpaZZAT6E0ZalktD6qG0gdbi8c7wJjIn+ClTjPIJky5Nh8QTsAyIs6cfNHqj0PraZ662i3secsLX0qX0kqPoAoJnHtMPYOADkdmnT+zCG0ywBprYFRspcvryFX6iuQ1eiHQ0NV+0jyeETPgIq3W7ZxyJzQDR6wFOgKVwU+QOM8AQs1DZQTVpjfwEm+srQ3GcQeN46wHQRYhJsBr4UZf14hG7gtzO1DyuwISb5EvU+KpxkRfbxkssWi2VGKWOcE/AxCV1Ba++MGb0PY1hiFdK81sflLWYLqh1I3tvAa3GMhoar9HGc7p5weXLIK93uFSUn+0jy59JT3kVvuG2Y4bKoFrtctEH8/YW+gSpDmrCltJ+l0yZIxexUMioWBpipXGcz6HrqzOZrxw94+2szLbKPH5Qu4BatwKA3qfeBGfog+6gqRQAOrh8oqyfIeRJl49tsdnunrd0KvQ9jCDPz3fvftjBa5qO0qmJs/yfC4GiVY2ho+Hg3KXl8zwB3jExEMEY3+gTFShGbKSZ6/bArFMd04j3j+uZCj+sE69RAtd9CEe9wp8jV/n7wLflJxTh+J+h6iEAI++QhopwAjrh90cd3CLIbpxwVVUgn2VSPcg7AxH+gO0qR3DuElJ9C0RgC0ylSBJIoU/MfO3fz0nQcwHH846B1i2yVsA7hFAuJsDQCEQYaiNJmeQjKw6DwILlSwR4v3aLOPRD0YInaA0U2FnoRB9nDHM5sbgzTr39KuI1JxdLEqT99v25fvp/v8X39mrLs9k8XDpnvdQJWKDmnjHhsUko2T0ihJskZi6dbmkxtcptISFJpiSSZYLJaWnzsjCkt4ZLumVL9p8SbRK6bWHx5W+dUQMBqGTve8Nq81cqYoHJxPdw/q2Up6k2LCdhoCqtCI1+0QuX1yiURGk1qWfoH0sICAAAAAAAAAAAAAAAAAAAAAAAAAAAAAOTUPrjgcwN/ygJ/c4XDt16Gy4bual09ngM2mGql9PVLwQdD92ttP91N56Si2toyrbExA2wwJxb72OFudLSdcpxu90+98Hsar40rK/JO+TezymaxfmY2ifnf+ujQsCOimx7fxYqK7mOSSirTjj77KGCryvTh1RPHpGye5sM+n++spLaatI7OIwK2qkwfTzN91J93BWweZZV4xwVsWX1t0vS+VB8B2TzOquud5U5lJZMCkBXYKwAAAAAAAAAAAAAAAACAdSRPdl8ugJX4m3qFteFuNVe7tsFKLhlzu1hYAz3mStAOi6k+c8dUCXk3Y3rssKCpLrNHyLOo8dphScPfWr8K+eW/4bTDmqJmRMgrj5m2w6o+FAh5td202GFV06ZFyCevidthVZ/McyGfbGanHVZVbILCv8RfvR98FJY0HlFO7ih9bEr0sZQBExrdbQ5IP3I3UGdq6GNToo8lJM28FN91UDLRhWNhQpLiEaVUun6xW28vTcZxHMe/yPp4kWu03+a2nHNBC7S2iYYlS+zkCLroYiF2uKjb/pWQuipYR4LCoiaZYW6T2tSddOdnJyq//0rbmNLV03P5IL/35ff+xefbuQVY+jikSR//qcH5FtGmgRzMfucKM5uITFXOmo9RPMk8NUcVoyGpxce82+3uuwo8mgPQp8z4FGCvDyeXB4CmFx/GseoFsPQUuDU26hv3QKaS9KGLhpgTS2tELd5qbCRfvH1XpRzXlChHS47zzmHHTWqnycfydOXee5GGqACwrNnEhgeKBVZxHYj9gf8iJsRtIBxB02yfvBuchUwl6UMfOc9td0eDi7Sp7DVfMb0uN6jB0Rx7Xa4zXNLsYwtA/s6BD7PR1PXhE/F9H4FQo+MjlAZwwQqZStKHHioME9HODx7s+LBnuZpkerNCRJ+iRT470u6GZh/h2LdFUTjwYbQJpeOjZg1Sz8eDiYdtHzviKzxEBJlK0oceKnKFiH5zhrhYKud36RrXY9yiFke/s50o81n7fgT6g5YCII73fOCSL9PxcfSLv+fDfsqyEI4ooo6iEAIylaQPPdSqZmNxu8NMVF7dLf8qnR7hwXVOpVMcbWRHc5VkgtR93P/3vzpxZBEwGoABsd72UTde6fhARjzr+cATcz5y2fIYwKT0oZr0oYsq28ycKBCl+OdQlcs1dpHdwe5qPz13ME9luj7mtfnAjFjA2MfSy+kQ2j5gE10fmBX7PpAXkb/s3VlL1HEUxvEny0PgljPumUxaKEQqWaaFF2UKhllYSUaESRsFvYOKKMKgqG7Cos2isiQ1EQWXcktKnVxmmmnczryUMhC6KPXC/+SPeT6X5/57deAcibXlhT3JZx8LYh8rhLfBizlpY0hyewDE53vgG48FsCkN8xbvo3lARPyHPXG77fbcfsmLEJHtv/q4IxLmeD7fx3DMS5HsYrv9U5fQAtjHSpU67izJcLkxZ8l9/MkzJotp41ZxEexjxUrZmzvZjqWp4v7cYOzDaud1VshUJfoAZKVCvS9kqkH9BrJSkZ4TMlTblWqQtZx6T8hMHzUdZK2Jq6vuCpnoqJaBrPZabx0SMs66KS3OAVkuvUYvlyesIZN09rg0pAgUAGkXbiiZxtYJCpRjx/1kkPrGLhARERERERERERERERER0f8zW7glhExy2x8PCoyiKlVdTSZR1WsJoAA4cFov7kgVMkl4ZU+ttoIsV3nmbKOQeQoitBxktUs6LWSiPdW8c2K5Un0mZKZ2jQBZK7FGyFTXNQ9kpS/6TshUazUfZKUE5UM1cyXpDMhKdTogZKzaQQQlz9vmDw+HAAyP4B/c+yaH2EeQC9Y+3mhvT4ymA65R/F2Kfn6qU+wjuAVpHz71Ax5bBqCjAHzRXgDwjOC3nFQANx1A9ngq+whqQdqHV50+oH8NElWzkltUNQqIculXWyS6+lRzi/A+GajThuXrY7/D4diW5ZGKaREpPSWZCSJSNlKQ6RaZDZH4R7KxKVzkx1aRE5HFoa1eoQWwDyutV+2tbwd8OuDt7nv84pULQ/rd3aEdY4k7kzckHgSAuJYWLF8fUc6JiSOhFdI0N5g5KfaYXSK26Hh792Zx/2Tv7p6buu88jn+Wga+NjWysI2zJsoV5MNjY2GDAOPGy5TkkIU8Lmc2mS3e622k7OzvTi/ZyrzrNdrppm20zSSYPDQwtAQIBQ0gwsg3YBj/K1qMlyxi+/lN6JINpKTJyY6k9nM/rgvn9uPC5es+Rjs7v93NJ4TJZZRwS6borJ51vBso+HxOaB/vIqartt1VLAQ2iP3Zv8lPF8XACCfWP6Gafr0FDwLrWaP9i9rFJRLwvP+yjvSPdh9NR+qCPJqM71cfe3SKSeI0npc+HfeTQeDWA0RtaDg3CPazRPsWJywDO+4PauNr0Ig70NfZjMfu41LXjPZf7YR9lzmCqD0eFEbvfx8SqgzD7cLwhewDsEcqMfeRQUCMApnUIGgyFxwLYr/EuTSKp/k51A0NfhGLDzhgWtQ/HlSVGhUjHV6k+9onx7KBrNNWH7G4aut9H8aVmsw/nUrlnGEaFUGbsI4eS0eGubrfHCYSvBMJ3QhtWa/k1HRgcUH9iuH4k0teLGl0zODh4bXE/X712CfKrMyLS877ZhzRcTPcRd+y934cMGR/clbuvi6mefcyLfeRQ5Laq9o4DA3rTG9XwhPrg9mhNtAAfe1Rbh2Ka5lvcPirrN8uO+nFMGrFUH+VOI9WHVBgP+pBvGXel0wjG427eP+bFPnIrcS6BlHUhVMbiACqeiSMZXgVg/bpcvF+yxexDfMau2hLDqF8jYqwVOWqUtTlEZPtsH78SKa45IbK0yTAObuT3j/mwjzxbGx57vi4ay8P7V8VJeZL4l0LzYx955tvbOnWV7ycS+/gzfL+d+H7738i/6V0hq+L6qBSuryWur82M+zPQY+3S/wCZuL8P/aU9Du7vk3s+7g9nTecc3EAxD9L7i/6G+4taC/cX/XPcn5q4P/U8eL4B8XwDIiIiIiIiIiIiIiIiIqK/G9uCx2bIQo4Ft4HypLNHyXJ6OkH5cFi1aVXhUrKQwlVNqv8Iyr0fahH3hLOgj4v0h6Bcu6A/FbKkn+q/g3Ir8ZMf80QDi8KPf5IA5dSMvipkUa/qDCinfv0LIcv6xa9BOfWzIiHLKvoZKKf+cErIsk79AU+T+NmOSx+OABgNIINd26eqcR/7IFv1cVp7b7p0IxAN4vG+rU2v6A7MYh9kpz6SOgPEnXWABlPTsgRM8QDStq0F0HsJaN+JWeyD7NRHQseSQP9SeFSbqy6railQGtVhZwm6+1RbDyA5ikpPE2bltY9ITU1Nz6ZxeWFGRN5vliubReTM+9LkFpGXA/Ga0K6mmMi9JSKJ5qb6EzGh+bCPhfOq9p65CiT1VqKn75OTp6IY0YmYX/0hz86qas8rAN5qDHcjLb99VLkikZETrbMHpl84LS3Gv4p8dEEM17MizrKQUV5h9NRKzCXxtz84N/66q1IoM/bx16jaflu1FNAg+mP3Jj9VHA8nkFD/iG72+Ro0BKz5IHwDafnuQ0Q2GMVzfbQfSaT7aO940IfTUZrq47NLtSLSHBHKjH0s3Hg1gNEbWg4Nwj2s0T7FicsAzvuD2rja9CJMO7Qfafntw+jq8i4rkLk+vtvyX+k+ypzB+304KoyY2UfJZpEVQLFQZuxj4YIaATCtQ9BgKDwWwH6Nd2kSSfV3qhsY+iL07hagWqeRluc+rnxkfEdky3UROfu5tLjXu95I9fHsoGv0fh+yu2nIJZtmROoNY5VQZuxj4ZLR4a5ut8cJhK8EwndCG1Zr+TUdGBxQf2K4fiTS14uSxrb+uug1zMnr56ugKybuHhE5U2D2If/vHEv1IQ0XH/QRd+x1yYV2Mb32vNA82MfCRW6rau84MKA3vVENT6gPbo/WRAvwsUe1dQjrL4Z1+L8xK+99yPWm2ojxXO2G+jWpPmTMSPdR7jTu9yEVhktG63cni9sO8v4xH/bxV0mcSyBlXQiVsTiAimfiSIZXAVi/Dim/C2BO3vu45vq97HAarn/Zk+5j1Jwaa0WOpvtoc4jIdpfIgZddhvMYX4ufD/tYHGvDY8/XRWPILP+/D67bI09Q/DuhebGPReLb2zp1FRnx93OydR9/Y9//gZBl/eD7oJz6uUvIslw/B+XUL7VbyKK69ZegnJrUi0IWdVEnQbnVpF8JWdJX2gTKscj39IKQBV3Q70VAueZr1HffEbKYd97VRh8o9062q/5o5zKykJ0/Um0/CcoLX8OR6D+QhUSPfMSbBxERERERERERERERERERYTrl4SA/o/xfFkQL5XBoiZocy03pUUmmkUNNk5lGmrI8w2hSTY4Mo/xdFkQLMaVaVFRYYCoU0/yjghRZ8CjzH87/ZYtXgChrg0WFYi8r+TGLsmPLXbELlIFQdpaLDamCKBt7xIYKeQOhrDjs9t1jFh9jUTamtUDsqIB9UBam1J73D1kOIvaRyUrYQvxsx6UPRwCMBpDRhutxEPuwYR+ntfemSzcC0SAy+dqjlaDH+yexJ3v0kdQZIO6sAzSYmpYlYIoHkLZtLVLuKPvI4tfBbVcONj0DiYyJSOCGbKxJiTwy/aympuf6U7D3XeGELR7wJnQsCfQvhUe1ueqyqpYCpVEddpagu0+19QDwUvh19vHkPtY5No1ULOkoTp8KV2bIliVbTZWPTL0tWzvfMtrE6uzyC7pXtffMVSCptxI9fZ+cPBXFiE7E/OoPeXZWVXtewfroqxvZx5P7OOYQkZDTNxfEdUl5ZOptEJHDLWJ1dukDVdtvq5YCGkR/7N7kp4rj4QQS6h/RzT5fg4b+twfsI4s+xmbEtOnYXBCOQ4cO7ZdHpuk+3nCK1dmkj/FqAKM3tBwahHtYo32KE5cBnPcHtXG1aZ/eOX5Rt5eBHmfqt4Uy6+03xfTa7nQQu1yyZZnX690nj0zTfVRY/4Qsm/QR1AiAaR2CBkPhsQD2a7xLk0iqv1PdwNAXwbq6OqfWjYDmf767uUnkWu2yNWsNiDx38MEHqkem6T721YjVFU7ADpLR4a5ut8cJhK8EwndCG1Zr+TUdGBxQf2K4fiTS1wuAn6+y6SPi+u6X9e31cXF+a+XJ0x/IlrvLTbWPTL2bln/9nHONWJ49nu8icltVe8eBAb3pjWp4Qn1we7QmWoCPPaqtQzC52ceT+5C2Hper/chL8n8Owxj7Wr5jpKx5ZPqm+U/9q2J9NukDSJxLIGVdCJWxOICKZ+JIhlcBWL8OlG0fpi9XyvigiJQvlz9V/jQuEbFNH39hbXjs+bpoDMTVg+zjMXx7W6eugthHZoUltnh+Rd/USrGlAi6wJS4/5/pB+oaO2vEF9wKdAtGTTWuR2E8RP15RdqbsuAKdG8RR9oHYb/9EEGVrylH7xH1yn57teYsKuP8uLdAKc3Nzu2zgzm/mtEDzH53xdB0PAiIiIiIiIiIiIiIiIiIiokU37XA41FSywlQyN3KoaTrTSFNWZBhNq8mReTR3sQyjzJd1ZL6s6YmXtceOcrSodagWFRSZZt8wnBul/68w06goRTKMZv/INxhlvGzBfJeVLC5Ry0OnaCEm7LZ2pJav/hL3dsjsf7hunbi1Q0aF3NiBsrRHbKiIX9MpKyViR7yBUFam7fbd/L4irj8kngydGR9hUVZ9iD1Z6keQ+NmOSx+OABgNIIP3Dh8+/B6Ifdiwj9Pae9OlG4FoEI93T53nz98GLbLpCbEnK/WR1Bkg7qwDNJialiVgigeQtm0tgJc0CcqBWrGlwklYR0LHkkD/UnhUm6suq2opUBrVYWcJuvtUWw9gxnP1Qhsoh32MNNS/3CUSGRORwA3ZWJMSeWFGRN5vlt2p2dvyWU1Nz/V3xPKsdTKCV7X3zFUgqbcSPX2fnDwVxYhOxPzqD3l2VlV7XkGLRsP6z6Cc9dHmaj539Ij34VHpS7aaKks3iciF09LRbM66xduytfMto02szlp9oGr7bdVSQIPoj92b/FRxPJxAQv0jutnna9DQ4YLKrxu0H5SrPm6UiEiVUTnXx3VJmevj1sOToQ+3iNVZqo/xagCjN7QcGoR7WKN9ihOXAZz3B7VxtelFmM7pLdDimv5PmVVsLBWT69tzfTgOHTq0/2EfLeb0hdk+3nCK1Vmqj6BGAEzrEDQYCo8FsF/jXZpEUv2d6gaGvgh1nAWqef/I3fNdGFvFVH803ccul2xZ5vV6983eRs5+Lh2nzengbB8VLrG6Qiu9X5KMDnd1uz1OIHwlEL4T+mN799MSRRjHAfw5PWabEDtlmWH+SVPpUIekggwTtfASdAg69II6ShDRrUtBF7soFUIGWQlG/lkl2XjeSjtBpNTGZm2x7edzme9c5nf6MsMM8zwDJ1L7s7T0Zik933o3tLz2ajHcP718fLAYqFc/YvfVuHnsYjbdm4UYpybzYuSOLsQYH7fser4a744Nr5He74a11ymlxfchLKWXnetptZS6wtGO1L3eEh50pDTyNkysrKaOs4G69eNUcf78jZHhGIuXDz58dC+e+dRa0b+WTfUPDPXE2fH8dKxzuHVuqtgTG15D9SOErSdbIdf3IRzb2KyEIxc2w8fVw5V0si/k2icCdexHfDF5qLjw9FK805ZlK3PxdpbrieeK2aGbY3E2y03fyrJs6HpsfA3Wj+/0rq5cG1zfCNTX3fhN+1hcns+PrXGnvv/xF5FG70foujKyPR/4wvfzZv5+zo/oh61vqY3VGf4w+7NRkwOxGbXoB36wrSp5vKI2bc1YkJLbB7Upp+YryMEAtWorxYp9ufg3U/wnY1v2WYCXX1IOrYVCKVWUCoWdaSZPo9VSyhV+lvbnYbRK+jqsSqo6dub3xlr5ir0ob1eUd6ftXNh72n252lMdx5YtnAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADQtD4DJlDc6D2saNIAAAAASUVORK5CYII=
