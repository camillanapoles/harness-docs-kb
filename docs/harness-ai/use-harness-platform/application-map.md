---
title: "application-map"
path: /harness-ai/use-harness-platform/application-map.md
depth: 2
in_degree: 2
out_degree: 3
images_b64: 0
---
#### Before you beginDirect link to heading(before-you-begin)
- [Service discovery](../../harness-ai/use-harness-platform/service-discovery.md)
- [How Harness CE leverages Service Discovery?](https://app.gitbook.com/s/lSkpbpeYJ3rfGUkIrcyQ)
#### What is an Application Map?Direct link to heading(what-is-an-application-map)

An application map is a resource on the Harness Platform \(also known as the control plane\) used to bind multiple interacting [discovered services](https://app.gitbook.com/s/lSkpbpeYJ3rfGUkIrcyQ) into a single object, thereby allowing the users to act \(test, monitor, and so on\) on a group of services.

#### Why is an Application Map Required?Direct link to heading(why-is-an-application-map-required)

Application maps help:
- Test and monitor a group of services.
- Determine the resilience coverage and resilience score for the overall application map and its constituent services.
- Manage experiments associated with them.
- Perform trend analysis.

#### How to Use an Application Map?Direct link to heading(how-to-use-an-application-map)

Once you have a list of discovered services, Harness CE creates an application map \(using [auto-suggestion or manual service selection](https://app.gitbook.com/s/lSkpbpeYJ3rfGUkIrcyQ)\) based on your requirements. You can refer to the real-time topology view to get the connectivity representation.

You can , , and application maps.

#### Create Application MapDirect link to heading(create-application-map)
1. To create an application map, select **Project Settings**, and then select **Discovery**.

2. Select one of the discovery agents or . In this example, select a discovery agent that you created earlier.

3. Once you select a discovery agent, navigate to the **Application Maps** tab and select **New Application Map**.

4. Specify a name, description \(optional\), and tags \(optional\). Select **Continue**.

5. Select one or more discovered services that you wish to use and select **Next**.

6. Optionally, add service relationship details and select **Save Changes**.

7. Select **Save**.


#### Edit Application MapDirect link to heading(edit-application-map)
1. To edit an application map, select **More Options** \(⋮\), then select **Edit**. Make the necessary changes and select **Save**.


#### Delete Application MapDirect link to heading(delete-application-map)
1. To delete an application map, select **More Options** \(⋮\), then select **Delete**.

2. To confirm the deletion, select **Delete**.


| [Previous Monitored services](../../harness-ai/use-harness-platform/monitored-service.md) | [Next Platform Rate Limits](../../harness-ai/use-harness-platform/rate-limits.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes application maps, their significance, and how to create, edit, and delete them.