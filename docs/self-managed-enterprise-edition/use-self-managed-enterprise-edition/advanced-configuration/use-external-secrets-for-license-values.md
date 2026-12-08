---
title: "use-external-secrets-for-license-values"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/use-external-secrets-for-license-values.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
### Configure an external secret as a Harness license valueDirect link to heading(configure-an-external-secret-as-a-harness-license-value)

To configure a Kubernetes-based external secret as a NextGen Harness license value, do the following:
1. Create a Kubernetes secret that includes your NextGen Harness license.
2. Update your `override.yaml` file to include the following.

| [Previous Set up disaster recovery](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/set-up-disaster-recovery.md) | [Next Configure Autoscaling](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/use-hpa-for-autoscaling.md) |

Last updated 1 month ago

Was this helpful?

```
   global:
    license:
     secrets:
      kubernetesSecrets:
       - secretName: "harness-license"
        keys:
         NG_LICENSE: "ng"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Kubernetes external secrets enable Kubernetes resources to use external data stores securely. You can use Kubernetes-based external secrets for Harness Self-Managed Enterprise Edition license values in your Helm charts.

Currently, this feature is in . Contact [Harness Support](mailto:support@harness.io) to get your Harness Self-Managed Enterprise Edition license files.

The following values are available in `global.license.secrets.kubernetesSecrets`.
- `secretName`: Name of the Kubernetes secrets containing Harness license keys
- `keys.CG_LICENSE`: Name of the secret key containing a FirstGen License
- `keys.NG_LICENSE`: Name of the secret key containing a NextGen License
```
global:
license:
cg: ''
ng: ''
secrets:
kubernetesSecrets:
       - secretName: ""
keys:
CG_LICENSE: ""
NG_LICENSE: ""
```