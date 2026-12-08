---
title: "authenticate-gcp-key-in-run-step"
path: /continuous-integration/new-experience/use-harness-ci/secure-harness-ci/authenticate-gcp-key-in-run-step.md
depth: 4
in_degree: 5
out_degree: 4
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page explains how to handle JSON-formatted GCP credentials in scripts, such as in Run steps or Background steps. The information on this page **does not** apply to `.json` credentials supplied to [Harness GCP connectors](../../../../harness-platform/new-experience/harness-platform-resources/connectors/cloud-providers/gcs-connector-settings-reference.md).

[Harness secrets](../../../../harness-platform/new-experience/harness-platform-resources/secrets.md) with new line characters or other shell-interpreted special characters can cause errors in scripts you run in Harness pipelines. For example, attempting to parse a standard JSON-formatted GCP secret can cause errors such as `Could not read json file secret.json: Invalid control character at: line #, column #`.

To avoid these errors, you need to:
1. Run the following command to generate a base64-encoded version of your JSON file:

```
base64 <path-to-your-json-file> > encoded-secret.txt
```
1. Save the base64-encoded file as a [Harness file secret](../../../../harness-platform/new-experience/harness-platform-resources/secrets/add-file-secrets.md).
2. In your pipeline, in the step where you need to use the GCP secret, decode the file secret and write it to a `.json` file. For example, this command decodes a Harness file secret named `my_secret` and writes it to `/harness/secrets.json`.
```
echo <+secrets.getValue("my_secret")> | base64 --decode > /harness/secrets.json
```
If your secret contains line breaks, you can `cat` the secret in a special-purpose code block, for example:
```
cat > /harness/secrets.json << 'EOF'
MySecret:<+secrets.getValue("my_secret")>
EOF
```
Decoded secrets in `cat` aren't because Harness no longer recognizes the contents as a secret.
3. Use the `.json` file as needed for GCP authentication in your `gcloud` commands, such as:
```
gcloud auth activate-service-account YOUR_SERVICE_ACCOUNT --key-file=/harness/secrets.json
```
| [Previous Using GitHub App Tokens Securely in Harness CI Pipelines](../../../../continuous-integration/new-experience/use-harness-ci/secure-harness-ci/github-app-token-in-harness.md) | [Next OIDC with GCP WIF for Harness Cloud](../../../../continuous-integration/new-experience/use-harness-ci/secure-harness-ci/configure-oidc-gcp-wif-ci-hosted.md) |

Last updated 6 days ago

Was this helpful?