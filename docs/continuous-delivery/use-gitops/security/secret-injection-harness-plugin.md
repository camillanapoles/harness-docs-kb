---
title: "secret-injection-harness-plugin"
path: /continuous-delivery/use-gitops/security/secret-injection-harness-plugin.md
depth: 3
in_degree: 4
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand how the plugin secret expressions during manifest rendering.
- How to secret injection in three steps.
- Understand which are supported \(Harness Secret Manager and HashiCorp Vault only\).
- Understand the and how to harden your setup.
- Understand the of the plugin.
- How to common secret resolution issues.

**Expressions and tool detection**

This topic covers secrets and security. For Helm and Kustomize detection, non-secret expression types, and the `HELM_ARGS` warning, go to [Harness expressions in GitOps manifests](../../../continuous-delivery/use-gitops/application/harness-expressions-in-gitops-applications.md).
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you use secret injection, make sure you have the following.
- **Feature flag**: `CDS_GITOPS_SECRET_RESOLUTION_ENABLED` must be enabled. Contact [Harness Support](mailto:support@harness.io) to enable it.
- **Minimum agent version**: v0.105.x or later.
- **Plugin sidecar image version**: `harness/gitops-agent-installer-helper:v0.3.0`.
- **GitOps Agent**: Agent with the plugin enabled. Go to for installation steps.
- **Secrets configured**: Secrets in Harness Secret Manager or HashiCorp Vault. Go to [Harness Secret Manager](../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md) to create secrets.
- **Kubernetes manifests**: A Git repository containing Kubernetes manifests where you want to inject secrets.

Version numbers on this page may have drifted. Go to the [GitOps release notes](../../../release-notes/software-delivery-agent/continuous-delivery/gitops-continuous-delivery.md) to find the latest recommended versions.
* * *

## Manifest rendering with the Config Management PluginDirect link to heading(manifest-rendering-with-the-config-management-plugin)

Argo CD normally controls manifest rendering end-to-end. The Config Management Plugin \(CMP\) intercepts that phase and hands it to Harness, which:
1. Scans manifests for `<+secrets.getValue("ref")>` expressions
2. Resolves secret references against Harness Secret Manager or HashiCorp Vault
3. Injects actual values into the manifest
4. Returns the rendered manifest to Argo CD for deployment

Because resolution happens at render time, you do not need to manually sync after adding expressions. Argo CD re-renders on the next sync and the values are there.

### Delegate requirementsDirect link to heading(delegate-requirements)

The GitOps agent handles secret resolution directly via the CMP sidecar. This makes it viable for pure GitOps setups where you want only the Argo CD stack, without running a Delegate alongside it.
* * *

## Configure Harness secrets in GitOpsDirect link to heading(configure-harness-secrets-in-gitops)

Before you start, enable the plugin on your agent \(go to for the steps\) and have a secret that exists in Harness. Then complete the following steps.

1

**Create a secret in Harness**

Go to your project and select **Secrets** -> **New Secret** -> **Text secret**. Note the identifier, for example, `prodDbPassword`.

2

**Reference the secret in a**`kind: Secret`**manifest**

Add the expression to the manifest.

Or use a service variable of type Secret:

3

**Commit, push, and sync**

The plugin resolves the expression at render time. The deployed `Secret` in the cluster contains the actual value \(base64-encoded as Kubernetes expects\).

To verify the value, run the following command.
* * *

## Supported secret sourcesDirect link to heading(supported-secret-sources)

The following table lists the secret sources that the plugin supports.

Source

Configuration

Harness Secret Manager

Built-in. Create a Text secret, reference by identifier.

HashiCorp Vault

Configure Vault connector in Harness; reference secrets via Harness secret entity pointing to Vault path

Only HashiCorp Vault and the Harness built-in Secret Manager are supported. Support for additional secret managers is planned but not yet available.

### Reference syntaxDirect link to heading(reference-syntax)

Use the syntax that matches the scope of the secret.

Scope

Syntax

Project

`<+secrets.getValue("secretIdentifier")>`

Account

`<+secrets.getValue("account.secretIdentifier")>`

Org

`<+secrets.getValue("org.secretIdentifier")>`

### Service and environment variables \(two-stage resolution\)Direct link to heading(using-serviceenvironment-variables-two-stage-resolution)

When a Harness variable is defined as type **Secret**, it resolves in two stages:

Stage

What happens

Manifest generation

`<+serviceVariables.name>` → `<+secrets.getValue("account.ref")>`

Deployment time

`<+secrets.getValue(...)>` → actual secret value injected
* * *

## Security modelDirect link to heading(security-model)

### Secret visibility and accessDirect link to heading(secret-visibility-and-access)

**Argo CD caches rendered manifests, including injected secret values, in Redis**

The rendered manifests \(with real secret values\) are stored in Argo CD's Redis instance and also exposed via the repo-server gRPC API. Anyone with access to either can read the resolved values.

The following table lists what each component can see.

Component

What it can see

Argo CD Redis

Cached rendered manifests with injected values

Argo CD repo-server API

Same cached manifests via gRPC

Harness UI

Secret values are masked

Kubernetes cluster

Secrets stored base64-encoded; requires cluster RBAC to read

### Hardening checklistDirect link to heading(hardening-checklist)

Complete the following actions to reduce the risk of secret exposure.
1. **Network policies**: Block direct access to Argo CD's Redis and repo-server from workloads that do not need it. Verify your cluster enforces these policies.
2. **Dedicated Argo CD cluster**: Run Argo CD on a cluster with no other tenant workloads; minimizes lateral movement risk.
3. **RBAC**: Restrict who can read Kubernetes `Secret` resources and who can access Argo CD components.
4. **Audit logs**: Monitor access to Argo CD components for unauthorized reads.

For more information, go to [Argo CD secret management: mitigating risks of injection plugins](https://argo-cd.readthedocs.io/en/stable/operator-manual/secret-management/#mitigating-risks-of-secret-injection-plugins).

### Best practicesDirect link to heading(best-practices)

Follow these practices when you use secret injection.
- Define secrets in Harness before referencing them in manifests
- Test in non-production environments before relying on secret injection in production
- Use RBAC to control who can modify secret expressions in `Application` manifests
- Avoid `HELM_ARGS`: it passes unsanitized strings to the shell. For more information, go to .
* * *

## LimitationsDirect link to heading(limitations)

The following limitations apply to secret injection with the plugin.

### Application source type is reported as PluginDirect link to heading(application-source-type-is-reported-as-plugin)

When the CMP is active, Argo CD reports source type as **Plugin** instead of Helm/Directory. Features that rely on source type detection \(Helm chart path listing, auto-type detection\) do not work. For more information, see the [upstream issue](https://github.com/argoproj/argo-cd/issues/8949#issuecomment-1680739649).

**Workaround**: Specify application source paths manually instead of relying on Argo CD's path discovery UI.

### Kustomize secretGenerator is unverifiedDirect link to heading(kustomize-secretgenerator-is-unverified)

Secret injection into `kind: Secret` objects produced by Kustomize's `secretGenerator` has not been verified. `secretGenerator` output is already base64-encoded before the plugin sees it, and the plugin does not re-encode substituted values. Use plain `Secret` manifests \(not `secretGenerator`\) until this is confirmed.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

This section covers common secret resolution issues and how to resolve them.

Secret not found
1. Confirm the secret exists in Harness \(correct scope: project, org, or account\).
2. Check the identifier in the expression matches exactly \(case-sensitive, no extra spaces\).
3. Confirm you have permission to read the secret at that scope.

Expression not replaced

`<+secrets.getValue("ref")>` appears literally in the deployed pod:
1. Verify the plugin is installed: `kubectl get pods -n <agent-namespace>` should show `argocd-harness-plugin` as a running container on the repo-server pod.
2. Check sidecar logs: `kubectl logs -n <agent-namespace> <repo-server-pod> -c argocd-harness-plugin`
3. Confirm expression syntax: `<+secrets.getValue("identifier")>` with double quotes.

Secret resolves to empty
1. Secret exists but has no value; check in Harness Secrets.
2. Access denied; verify RBAC permissions for the GitOps agent service account.
* * *

## Next stepsDirect link to heading(next-steps)
- [Harness expressions in GitOps manifests](../../../continuous-delivery/use-gitops/application/harness-expressions-in-gitops-applications.md): Tool detection, non-secret expressions, and agent setup
- [External Secrets integration](../../../continuous-delivery/use-gitops/security/external-secrets-integration.md): Integrate External Secrets Operator with Harness GitOps
- [SOPS integration](../../../continuous-delivery/use-gitops/security/sops.md): Use Mozilla SOPS for encrypted secrets in Git
- [Create a GitOps application](../../../continuous-delivery/use-gitops/get-started/harness-cd-git-ops-quickstart.md): Set up your first ArgoCD application in Harness

| [Previous Integrate External Secrets](../../../continuous-delivery/use-gitops/security/external-secrets-integration.md) | [Next Audit Trail for GitOps](../../../continuous-delivery/use-gitops/security/audit-trail.md) |

Last updated 27 days ago

Was this helpful?
```
apiVersion: v1
kind: Secret
metadata:
 name: app-secrets
 namespace: default
type: Opaque
stringData:
 db-password: <+secrets.getValue("prodDbPassword")>
```
```
stringData:
 db-password: <+serviceVariables.dbPassword>
 # Resolves: <+serviceVariables.dbPassword> → <+secrets.getValue("account.prodDbPassword")> → actual value
```
```bash
kubectl get secret app-secrets -n default -o jsonpath='{.data.db-password}' | base64 -d
```
```
secret "secretIdentifier" not found
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness Argo CD Config Management Plugin resolves secret expressions in your manifests during Argo CD's rendering phase, before anything is applied to the cluster. No Harness Delegate is required.