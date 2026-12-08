---
title: "docker-delegate-environment-variables"
path: /harness-platform/use-harness-platform/delegates/delegate/delegate-reference/docker-delegate-environment-variables.md
depth: 5
in_degree: 2
out_degree: 5
images_b64: 0
---
#### ACCOUNT\IDDirect link to heading(accountid)

The Harness account ID for the account with which this delegate registers.

```
- ACCOUNT_ID = XXXXXXxxxxxxxxxx
```
#### DELEGATE\TOKENDirect link to heading(delegatetoken)

The Harness account token that is used to register the delegate.

```
- DELEGATE_TOKEN = XXXXXXxxxxxxxxxx
```
#### MANAGER\HOST\AND\PORTDirect link to heading(managerhostandport)

The Harness SaaS manager URL. `https` indicates port 443.

```
- MANAGER_HOST_AND_PORT = https://app.harness.io
```
#### DELEGATE\NAMEDirect link to heading(delegatename)

The name of the delegate. This is the name that appears in Harness when the delegate is registered.

You can automate delegate creation by omitting the name and using a script to copy the delegate YAML file, giving a unique name to the `value` of the delegate name for each newly created delegate you want to register.

Go to [Automate delegate installation](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/automate-delegate-installation.md) to set up automated delegate creation.

```
- name: DELEGATE_NAME
 value: qa
```
#### NEXT\GENDirect link to heading(nextgen)

Indicates whether the delegate registers in Harness NextGen \(`true`\) or FirstGen \(`false`\).

#### DELEGATE\DESCRIPTIONDirect link to heading(delegatedescription)

The description that is given to the delegate in Harness Manager or YAML before the delegate registers. The description appears on the delegate details page in Harness Manager.

#### DELEGATE\TYPEDirect link to heading(delegatetype)

The type of the delegate.

#### DELEGATE\TAGSDirect link to heading(delegatetags)

The tags that were added to the delegate in Harness Manager or YAML before delegate registration.

Harness generates tags based on the delegate name. You can add others. The tags appear on the delegate details page in Harness Manager.

Go to to create tags, and go to [Select delegates with tags](../../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) to apply them to delegate selection.

#### DELEGATE\TASK\LIMITDirect link to heading(delegatetasklimit)

The maximum number of tasks the delegate can perform at one time. Delegate operations are categorized as different types of tasks.

#### PROXY\MANAGERDirect link to heading(proxymanager)

Indicates whether to use Harness Manager or a proxy. A value of `true` indicates an outbound proxy of traffic to Harness.

The default value is `true`.

#### INIT\SCRIPTDirect link to heading(initscript)

You can use this environment variable to run scripts on the delegate. For example, you can add a script to `INIT_SCRIPT` to install software on the delegate pod. The software is installed after you apply the delegate YAML.

A multiline script must follow the YAML spec for [literal scalar style](https://yaml.org/spec/1.2-old/spec.md#id2795688).

Go to [Build custom delegate images with third-party tools](../../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/build-custom-delegate-images-with-third-party-tools.md) to see how to add tools to the delegate image.

#### See alsoDirect link to heading(see-also)

[Delegate environment variables](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/delegate-environment-variables.md)

| [Previous Environment Variables](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/delegate-environment-variables.md) | [Next Sample YAML files](../../../../../harness-platform/use-harness-platform/delegates/delegate/delegate-reference/yaml.md) |

Last updated 1 month ago

Was this helpful?
```
- name: NEXT_GEN
 value: "true"
```
```
- name: DELEGATE_DESCRIPTION
 value: ""
```
```
- name: DELEGATE_TYPE
 value: "DOCKER"
```
```
- name: DELEGATE_TAGS
 value: ""
```
```
- name: DELEGATE_TASK_LIMIT
 value: "50"
```
```
- PROXY_MANAGER = true
```
```bash
- INIT_SCRIPT = echo hello world!
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following environment variables are available for use in the Docker delegate manifest. Some of these variables are included in the YAML by default; you can specify others based on use case.