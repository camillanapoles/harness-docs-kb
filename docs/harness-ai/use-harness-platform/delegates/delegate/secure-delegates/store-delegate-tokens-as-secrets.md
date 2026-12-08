---
title: "store-delegate-tokens-as-secrets"
path: /harness-ai/use-harness-platform/delegates/delegate/secure-delegates/store-delegate-tokens-as-secrets.md
depth: 5
in_degree: 4
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can store your delegate tokens as a Kubernetes secret instead of a ConfigMap.

To store the delegate token as a Kubernetes secret, do the following:
1. Create a Kubernetes secret. For details, go to the Kubernetes documentation: [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/).
2. Create a `delegate-token.yaml` file.
```
apiVersion: v1
kind: Secret
metadata:
name: token-secret
namespace: harness-delegate-ng
type: Opaque
stringData:
DELEGATE_TOKEN: <Delegate-token-value>
```
3. Run the following to apply the YAML file.
```
kubectl -f delegate-token.yaml
```
4. Modify the `delegate.yaml` file to provide the reference to the secret you created.
```
  - name: DELEGATE_TOKEN
valueFrom:
secretKeyRef:
name: token-secret
key: DELEGATE_TOKEN
```
| [Previous Delegate on a Read-Only File System](../../../../../harness-ai/use-harness-platform/delegates/delegate/secure-delegates/delegate-read-only-file-system-config-guide.md) | [Next Truststore Override for Delegates](../../../../../harness-ai/use-harness-platform/delegates/delegate/secure-delegates/trust-store-override-for-delegates.md) |

Last updated 1 month ago

Was this helpful?