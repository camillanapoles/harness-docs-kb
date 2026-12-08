---
title: "customer-user-does-not-have-access-to-create-change-request"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/customer-user-does-not-have-access-to-create-change-request.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A Managed Customer user will need to have a different group assigned to them in order to have the functionality to [file a change request.](https://support.armory.io/support?id=kb_article&sysparm_article=KB0010267)
- Log in to the ServiceNow Admin Portal\* In the Navigation bar, Search for `User`, and either look for the `User List` option under the Armory heading, or the `Users` option under the `Organization` heading.\* Search for the user and click on them\* Go to the `Groups` tab near the bottom and click on `Edit…`\* Remove `Armory - Customers` and instead add `Armory - Managed Customers`\* Click Save

| [Previous Custom runjobs intermittently failing with "Access denied to application" error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/custom-runjobs-intermittently-failing-with-access-denied-to-application-error.md) | [Next Customers Unable to Access Resources due to GitHub sunseting Deprecated Teams API Endpoints](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/customers-unable-to-access-resources-due-to-github-sunseting-deprecated-teams-api-endpoints.md) |

Last updated 1 month ago

Was this helpful?