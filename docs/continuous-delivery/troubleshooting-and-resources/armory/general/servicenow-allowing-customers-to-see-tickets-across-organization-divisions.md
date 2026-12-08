---
title: "servicenow-allowing-customers-to-see-tickets-across-organization-divisions"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/servicenow-allowing-customers-to-see-tickets-across-organization-divisions.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Customers \(e.g. Apple\) may want their team to be able to see all tickets that are opened across the entire Apple Organization when they are logged in and looking at their \(ServiceNow\) Company's tickets. In Apple's case, they have quite a few divisions: Apple - ACSApple - CloudTechApple - JMETIn this example, user Ravi who is a part of CloudTech needs to be able to see all tickets across Apple. Likewise, all users in JMET will be able to see all tickets across all Apple divisions when using the user view to manage their organization's tickets in ServiceNow Austin created a business rule that allows this to happen. To set this for an organization, they need will need
- Multiple Accounts Created \([https://support.armory.io/support?id=kb\_article\_view&sysparm\_article=KB0010283](https://support.armory.io/support?id=kb_article_view&sysparm_article=KB0010283)\) \(In this example, Apple - ACS, Apple - CloudTech, Apple - JMET were all created\)\* A Master Organization Account needs to be created, but ***it should not*** have the `Customer checkbox` checked \([https://support.armory.io/support?id=kb\_article\_view&sysparm\_article=KB0010283](https://support.armory.io/support?id=kb_article_view&sysparm_article=KB0010283)\) \(In this example, Apple was created\) Once this is done, perform the following for each account
- Log in to the ServiceNow Backend\* Find the `Account` for each division \(e.g. Apple - ACS\)\* In the `Parent` field, add the Master Organization account \(e.g. Apple\)\* Save and Update\* Do the same for each other Division \(e.g. Apple - CloudTech, Apple - JMET\)

| [Previous ServiceNow - All About Support Cases, Navigation and Anatomy](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/servicenow-all-about-support-cases-navigation-and-anatomy.md) | [Next ServiceNow - Attaching KB Articles](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/servicenow-attaching-kb-articles.md) |

Last updated 1 month ago

Was this helpful?