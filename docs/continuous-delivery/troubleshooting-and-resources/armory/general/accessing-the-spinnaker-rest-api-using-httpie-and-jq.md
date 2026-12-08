---
title: "accessing-the-spinnaker-rest-api-using-httpie-and-jq"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/accessing-the-spinnaker-rest-api-using-httpie-and-jq.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Spinnaker Gate Session Cookie, below is just an example.Direct link to heading(spinnaker-gate-session-cookie-below-is-just-an-example)

SPINCOOK='Cookie:SESSION=YjdhNDg3NmQtZjE5Zi00xxxxxxxxxx'

## Spinnaker pipeline ID, below is just an example.Direct link to heading(spinnaker-pipeline-id-below-is-just-an-example)

PIPEID='01EWXEEZTZPX09FE86XA7S75BA'

## Spinnaker Application NameDirect link to heading(spinnaker-application-name)

APP=spintest

## Create httpie session named test. Then use the session name for all the following calls.Direct link to heading(create-httpie-session-named-test-then-use-the-session-name-for-all-the-following-calls)

## Setting verify to no will skip host SSL certificate verification.Direct link to heading(setting-verify-to-no-will-skip-host-ssl-certificate-verification)

## This setting should only be used if GATE is using a self-signed certificate.Direct link to heading(this-setting-should-only-be-used-if-gate-is-using-a-self-signed-certificate)

## This will eliminate having to pass the cookie which gets trickyDirect link to heading(this-will-eliminate-having-to-pass-the-cookie-which-gets-tricky)

eval http --verify=no --session=test $GATE/applications "'"$SPINCOOK"'"

## create/update applications and projects \(see example below for min-app-create.json\)Direct link to heading(createupdate-applications-and-projects-see-example-below-for-min-app-createjson)

eval http --verify=no --session=test POST $GATE/tasks

The following is an example of `min-app-create.json` file which will create an application `app1` with minimal configuration and can be used as a test.

For more information on the Spinnaker API please refer to: [https://spinnaker.io/reference/api](https://spinnaker.io/reference/api) and [https://docs.armory.io/docs/spinnaker-user-guides/writing-scripts/](https://docs.armory.io/docs/spinnaker-user-guides/writing-scripts/).

| [Previous Accessing Clouddriver Endpoints to help in Troubleshooting Armory Scale Agent issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/accessing-clouddriver-endpoints-to-help-in-troubleshooting-armory-scale-agent-issues.md) | [Next Accounts with liveManifestCalls Set to True Have Incorrect Dynamic Lookup Results](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/accounts-with-livemanifestcalls-set-to-true-have-incorrect-dynamic-lookup-results.md) |

Last updated 1 month ago

Was this helpful?
```perl
 {
  "job": [
    {
      "type": "createApplication",
      "application": {
        "cloudProviders": "kubernetes",
        "instancePort": 80,
        "providerSettings": {
          "aws": {
            "useAmiBlockDeviceMappings": false
          }
        },
        "name": "app1",
        "email": "app@example.com",
        "permissions": {
          "READ": [
            "superadmins",
            "qa"
          ],
          "EXECUTE": [
            "superadmins"
          ],
          "WRITE": [
            "superadmins"
          ]
        }
      },
      "user": "test_user"
    }
  ],
  "application": "app1",
  "description": "Create Application: app1"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### IntroductionDirect link to heading(introduction)

This article advises about how to use `HTTPie` to access the `Spinnaker REST API`. It provides guidelines about using the Spinnaker API programmatically.

### PrerequisitesDirect link to heading(prerequisites)

The `Spinnaker REST API` can be accessed using `HTTPie`. The results can be filtered and formatted by `jq`.The following are the prerequisites for accessing the Spinnaker API in this KB:
- The Spinnaker API \(Gate\) URL.
- Download and install of HTTPie: [https://httpie.io/](https://httpie.io/) and jq: [https://stedolan.github.io/jq/download/](https://stedolan.github.io/jq/download/)

**Note:** For long term use, consider the use of `x509 certificates` for Spinnaker to make the calls. For development cases, a session cookie after logging in to Spinnaker can be used to test the `REST API` call. In the examples below, a session cookie will be used.

### InstructionsDirect link to heading(instructions)

### Attain a session cookieDirect link to heading(attain-a-session-cookie)
- Log on to the `Deck GUI`.
- Open the **Developer Tools** of your browser.
- Go to the **Network** tab -> find the call to **user** on the left tab.
- Look for the **Request Headers** and the **cookie** parameter. This cookie will need to be set when making API calls.
- Note that this cookie does expire after some time and is not permanent.

### Using the Spinnaker REST APIDirect link to heading(using-the-spinnaker-rest-api)

In the following examples we have set the parameters as follows: **Gate URL** GATE=http://x.x.x.x