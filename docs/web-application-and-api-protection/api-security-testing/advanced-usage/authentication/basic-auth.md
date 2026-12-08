---
title: "set user"
path: /web-application-and-api-protection/api-security-testing/advanced-usage/authentication/basic-auth.md
depth: 4
in_degree: 4
out_degree: 3
images_b64: 0
---
## ConfigurationsDirect link to heading(configurations)

Basic Auth mechanism has the following configurations:

Configuration

Description

**Username**

The username of the user or the application.

**Password**

The password for the user or application.

**Header Value Template** \(Optional\)

Basic Authentication works by directly encoding the `username:password` pair into a *base64* string and replacing it in the `Authorization` header, `{{value}}` placeholder:
* * *

## ExampleDirect link to heading(example)

The following are some samples that you can use to configure the *Basic Auth* mechanism in the Advanced mode:

### Sample 1Direct link to heading(sample-1)

```ruby
import base64

def basic_auth_hook(scanctx: ScanContext, pluginctx: PluginContext, testcase: TestCase, **kwargs) -> list[Assertion]:
    attributes = testcase.get_attributes()
    username = "TOKEN_VALUE
    password = "TOKEN_VALUE"
    # set user
    normal_user = True
    bola_user = False
    # Encode the credentials in Base64
    auth_string = base64.b64encode(f"{username}:{password}".encode()).decode()
    header_value = "Basic %s" % auth_string
    attributes.set("mutated.auth.attribute", "mutated.http.request.header.authorization")
    attributes.delete("mutated\.http\.request\.cookie", regex=True)
    attributes.delete("mutated.http.request.header.cookie")

    #attributes.set("mutated.role.user", username)
    attributes.set("mutated.http.request.header.authorization", header_value)
    return []
```
### Sample 2Direct link to heading(sample-2)
* * *

## Next stepsDirect link to heading(next-steps)

Go to [API Key](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/authentication/api-key.md) for details.

Go to [Bearer](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/authentication/bearer.md) for details.

Go to [Content Signature](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/authentication/content-signature.md) for details.

| [Previous API Key](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/authentication/api-key.md) | [Next Bearer](../../../../web-application-and-api-protection/api-security-testing/advanced-usage/authentication/bearer.md) |

Last updated 1 month ago

Was this helpful?
```
Authorization: Basic {{value}}
```
def basic_auth_hook(scanctx: ScanContext, pluginctx: PluginContext, testcase: TestCase, **kwargs) -> list[Assertion]:
attributes = testcase.get_attributes()
username = "TOKEN_VALUE"
password = "TOKEN_VALUE"
logger.info("Invoked zendesk custom auth for url" + attributes.get_one("mutated.http.request.url", "") + " and plugin " + pluginctx.get_plugin())
header_value_format = "Basic {{value}}"
# set user
normal_user = True
bola_user = False
# Encode the credentials in Base64
auth_string = base64.b64encode(f"{username}:{password}".encode()).decode()
header_value = header_value_format.replace("{{value}}", str(auth_string))
attributes.set("mutated.auth.attribute", "mutated.http.request.header.Authorization")

if normal_user:
attributes.set("mutated.role.user", header_value)
attributes.set("mutated.http.request.header.Authorization", header_value)
if bola_user:
attributes.set("mutated.role.bolauser", header_value)
return []
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Basic Authentication \(Basic Auth\) is a simple and commonly used method for securing web resources and APIs. The client authenticates by sending a username and password in the HTTP request header. These credentials are base64-encoded before transmission.