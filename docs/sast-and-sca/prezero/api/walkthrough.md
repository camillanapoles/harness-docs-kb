---
title: "walkthrough"
path: /sast-and-sca/prezero/api/walkthrough.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

Before proceeding, you should have:
- Submitted an app to Qwiet for analysis
- Have the following information available:
 - Your access token and org ID \(both are available in the [Qwiet Dashboard](https://app.shiftleft.io/user/profile)\)
 - Your app ID \(e.g., if you submitted your app via the CLI and named it `HelloShiftLeft`, this value would also be your app ID\)

For all of these examples, you can use the command-line interface on your machine, though a tool like [Postman](https://www.postman.com/) would be helpful. You can use [our Postman Collection](https://www.postman.com/qwietai/workspace/qwiet-docs/collection/9829310-6abcb060-4b87-4cc5-9aff-950fe22d8483) specifically for these examples.

## API authenticationDirect link to heading(api-authentication)

The Qwiet API uses bearer authentication, which means that you must pass in a bearer token before you make calls to any of the endpoints. More specifically, you must provide your Qwiet access token in the HTTP `Authorization` request header before proceeding.

## Example 1: List findings for the latest scan of the appDirect link to heading(example-1-list-findings-for-the-latest-scan-of-the-app)

Endpoint to use:

This endpoint requires you to pass your org ID and app ID in the URL to obtain the findings for the latest scan of your app:

```bash
curl \
--request GET 'https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings' \
--header 'Authorization: Bearer {yourAccessToken}'
```
You should receive a response whose beginning looks similar to the following:

## Example 2: Get details for a specific findingDirect link to heading(example-2-get-details-for-a-specific-finding)

Endpoint to use:

Once you've returned the complete list of findings for your application, you can look at specific findings. To do so, you'll need \(in addition to the app ID and the org ID\) the finding ID. This can be obtained from the results of the call you executed in Example 1.f

## Example 3: Get the packages used in an applicationDirect link to heading(example-3-get-the-packages-used-in-an-application)

When listing the findings for a specific application, you can add a \(query\) parameter to your API call to get the OSS packages that are used in the application: `?type=package`

## Example 4: Get a list of apps that your org has scannedDirect link to heading(example-4-get-a-list-of-apps-that-your-org-has-scanned)

Endpoint to use:

In addition to detailed information like scans and their findings, you can get higher-level data points, such as the list of applications that your org has submitted to Qwiet for analysis.

You should receive a response that looks similar to the following:

| [Previous Reference ↗](../../../sast-and-sca/prezero/api/api.md) | [Next Working with the Qwiet API's tokens endpoints](../../../sast-and-sca/prezero/api/tokens.md) |

Last updated 2 months ago

Was this helpful?
```
{
  "ok": true,
  "response": {
    "scan": {
      "id": "49",
      "internal_id": "sl/d64f..",
      "app": "HelloShiftLeft",
      "version": "1c545...7627",
      "successful": true,
      "started_at": "2021-10-26T14:59:54.701507Z",
      "completed_at": "2021-10-26T15:01:05.206619Z",
      "language": "java",
      "number_of_expressions": 1243
    },
    "findings": [
      {
        "id": "699",
        "app": "HelloShiftLeft",
        "type": "oss_vuln",
        "title": "pkg:maven/com.fasterxml.jackson.core/jackson-databind@2.8.6",
        "description": "FasterXML jackson-databind 2.x before 2.9.10.4 mishandles the interaction between serialization gadgets and typing, related to br.com.anteros.dbcp.AnterosDBCPConfig (aka anteros-core).",
      // ...
}
```
```bash
curl \
--request GET 'https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}' \
--header 'Authorization: Bearer {yourAccessToken}'
```
```
{
  "ok": true,
  "response": {
    "id": "49",
    "app": "HelloShiftLeft",
    "type": "vuln",
    "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response in `CustomerController.getCustomer`",
    "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure. Many web applications and APIs do not protect sensitive data, such as financial and healthcare. Attackers may steal or modify such weakly protected data to conduct credit card fraud, identity theft, or other crimes.\n\n\n## Countermeasures\n\n This vulnerability can be prevented by ensuring that sensitive data is encrypted/hashed with strong up-to-date standard algorithms.\n\n## Additional information\n\n**[CWE-200](https://cwe.mitre.org/data/definitions/200.md)**\n\n**[OWASP-A3](https://owasp.org/www-project-top-ten/OWASP_Top_Ten_2017/Top_10-2017_A3-Sensitive_Data_Exposure)**",
    "internal_id": "sensitive-to-http/84c15341ed3ed3c523bace3d8c912e3b",
    "severity": "info",
    "owasp_category": "a3-sensitive-data-exposure",
    "category": "Sensitive Data Leak",
    "version_first_seen": "66359c1ae87cb912bea990776683e75390e3e6b8",
    "scan_first_seen": "11",
    "created_at": "2020-05-26T14:20:33.759611Z",
    "details": {
      "Link": "https://owasp.org/www-project-top-ten/OWASP_Top_Ten_2017/Top_10-2017_A3-Sensitive_Data_Exposure",
      "dataflow": {
        "list": [
          {
            "location": {
              "line_number": 120,
              "package_name": "io.shiftleft.controller",
              "class_name": "io.shiftleft.controller.CustomerController",
              "method_name": "io.shiftleft.controller.CustomerController.getCustomer:io.shiftleft.model.Customer(java.lang.Long)",
              "short_method_name": "getCustomer",
              "file_name": "io/shiftleft/controller/CustomerController.java"
            },
       //...
}
```
```bash
curl \
--request GET 'https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings?type=package' \
--header 'Authorization: Bearer {yourAccessToken}'
```
```
{
  "ok": true,
  "response": {
    "scan": {
      "id": "49",
      "internal_id": "sl/d64f2...",
      "app": "HelloShiftLeft",
      "version": "1c5456538997f174d475487587a0b0ed77917627",
      "successful": true,
      "started_at": "2021-10-26T14:59:54.701507Z",
      "completed_at": "2021-10-26T15:01:05.206619Z",
      "language": "java",
      "number_of_expressions": 1243
    },
    "findings": [
      {
        "id": "626",
        "app": "HelloShiftLeft",
        "type": "package",
        "title": "org.springframework/spring-test",
        "description": "",
        "internal_id": "package/4b89c07bc5a7b82b05934570851f1393",
        "severity": "",
        "owasp_category": "",
        "category": "",
        "version_first_seen": "1c5456538997f174d475487587a0b0ed77917627",
        "scan_first_seen": "48",
        "created_at": "2021-10-26T14:55:18.926306Z",
        "details": {
          "package_url": "pkg:maven/org.springframework/spring-test@4.3.6.RELEASE"
        },
        //...
}
```
```bash
curl \
--request GET 'https://app.shiftleft.io/api/v4/orgs/{orgID}/apps' \
--header 'Authorization: Bearer {yourAccessToken}'
```
```
{
  "ok": true,
  "response": [
    {
      "id": "shiftleft-java-demo",
      "name": "shiftleft-java-demo",
      "tags": [
        {
          "key": "group",
          "value": "demo-apps"
        }
      ]
    },
    // ...
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following article shows how you can use the Qwiet API to view information about your applications, their scan results, and any vulnerabilities, secrets, or insights identified by Qwiet. The API is an alternative to viewing similar information in the Dashboard.