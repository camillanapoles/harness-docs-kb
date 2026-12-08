---
title: "Replace the placeholders in the commands below with your values"
path: /web-application-and-api-protection/api-security-testing/advanced-usage/downloading-scan-results-using-the-fpr-api.md
depth: 3
in_degree: 1
out_degree: 4
images_b64: 0
---
# Replace the placeholders in the commands below with your values

# Downloading FPR for a specific scan run number
curl -OJ 'https://api.traceable.ai/rest/v1/download/fortify/fpr?suiteId=<scanId>&runNumber=<runNumber>' \
-H 'Authorization: <traceable-api-key>'

# Downloading FPR for the latest scan run
curl -OJ 'https://api-dev-sandbox.traceable.ai/rest/v1/download/fortify/fpr?suiteId=<scanId>' \
-H 'Authorization: <traceable-api-key>'
```html
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable provides the FPR API to download Fortify Project Results \(FPR\) files generated from your APIST scans. You can extract these files to access detailed information on the detected issues, enabling you to analyze further and integrate with your security workflows.

To enable this API for your account, you must contact Traceable Support.

The following sections highlight the API details and the parameters you can use to download the scan results.

## API detailsDirect link to heading(api-details)
- **URI**: `https://api.traceable.ai/rest/v1/download/fortify/fpr`
- **Method**: `GET`

## ParametersDirect link to heading(parameters)
- **suiteId** \(required\): The Scan ID \(previously Suite ID\) of the scan that contains the scan run number.
 To download the scan results, you must have access to the associated environment.
- **runNumber** \(optional\): The specific run number for which you wish to download the FPR.
 If you do not provide this field, Traceable downloads the FPR for the latest scan run, by default.

## Authorization headerDirect link to heading(authorization-header)
- **Header Key**: `Authorization`
- **Header Value**: `<traceable-api-key>`. Go to to learn about generating the API key.
* * *

## OutputDirect link to heading(output)

The API downloads the results in a file having the following format: `<scanName>_<runNumber>.fpr`. Unzipping this file extracts the `webinspect.xml` file containing the issue details.
* * *

## Sample requestsDirect link to heading(sample-requests)

The following are sample requests you can use to download the scan results:
* * *

## Next stepsDirect link to heading(next-steps)

Go to [Understanding API Dependencies](../../../web-application-and-api-protection/api-security-testing/advanced-usage/understanding-api-dependencies.md) for details.

Go to [Postman collections with APIST](../../../web-application-and-api-protection/api-security-testing/advanced-usage/postman-collections-with-ast.md) for details.

Go to [Policies](../../../web-application-and-api-protection/api-security-testing/advanced-usage/policies.md) for details.

| [Previous Advanced Usage](../../../web-application-and-api-protection/api-security-testing/advanced-usage.md) | [Next Understanding API Dependencies](../../../web-application-and-api-protection/api-security-testing/advanced-usage/understanding-api-dependencies.md) |

Last updated 1 month ago

Was this helpful?
```