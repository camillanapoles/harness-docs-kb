---
title: "hide-logs-using-regex"
path: /harness-ai/use-harness-platform/delegates/delegate/manage-delegates/hide-logs-using-regex.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Harness Delegate version 24.01.82110 or later is required to use this feature.

To hide log information based on regex, do the following:
1. Create a `sanitize-patterns.txt` file in your local that contains all of the regexes that you want to hide in logs.
This file can contain multiple regexes. Add each regex on a new line. In the example below, we have added two expressions.
```
<CreditCard>.*?</CreditCard>
<accountID>.*?</accountID>
```
2. Create the ConfigMap in the same namespace where you are installing the delegate.
```
kubectl create configmap <CONFIGMAP_NAME> --from-file sanitize-patterns.txt -n <NAMESPACE>
```
3. Mount the volume under the `/opt/harness-delegate` path in your delegate YAML file.
```
volumeMounts:
       - name: "config"
mountPath: "/opt/harness-delegate/sanitize-patterns.txt"
subPath: sanitize-patterns.txt
volumes:
      - name: "config"
configMap:
name: "<YOUR_CONFIGMAP_FILE_NAME>"
```
4. Apply the Kubernetes YAML.

| [Previous Delegate Selectors](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) | [Next Upgrade Legacy Delegate](../../../../../harness-ai/use-harness-platform/delegates/delegate/manage-delegates/upgrade-legacy-delegate.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness sanitizes deployment logs and any script outputs to mask text secret values and JSON web tokens \(JWTs\) by default. Go to [Secrets and log sanitization](../../../../../harness-ai/use-harness-platform/secrets/secrets-management/secrets-and-log-sanitization.md) to understand default log sanitization. You can mask other sensitive information from log streams using regular expressions based on your needs. This will remove the information you define from logs in the Harness UI.