---
title: "how-to-find-the-tam-account-executive-sales-engineer-solutions-architect-for-an-account"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-find-the-tam-account-executive-sales-engineer-solutions-architect-for-an-account.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### Salesforce Account LookupDirect link to heading(salesforce-account-lookup)
- Log in to Salesforce via Okta
- Click on the Apps grid icon in the upper left \(3x3 dots\)
- Search for **Opportunities**
- Click on the result
- Search for the customer that you want to look up using the **Search the List** field
- Look for the **Customer Name** with the "Land" or "Closed Won" marker. The other ones are either pilots or lost bids. **Do not look them up using the "stage" column**
- Click on the opportunity

Click on the Details Tab and you will see a list of the personnel assigned:
- Opportunity Owner \(Account Executive\)
- Sales Engineer
- Technical Account Manager
- Solutions Architect
- When you are done, close the tabs

### View the assigned personnel via Salesforce ReportDirect link to heading(view-the-assigned-personnel-via-salesforce-report)

In addition, you can also create a customized report that summarizes and pulls the data from all accounts in to a table. There is a pre-existing report at: [https://armory.lightning.force.com/lightning/r/Report/00O5x000007mqwqEAA/view](https://armory.lightning.force.com/lightning/r/Report/00O5x000007mqwqEAA/view)

| [Previous How to enable an Artifactory Helm repo trigger from jFrog Artifactory](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-enable-an-artifactory-helm-repo-trigger-from-jfrog-artifactory.md) | [Next How to fix TLS error "Reason- extension \(5\) should not be presented in certificate\_request."](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-fix-tls-error-reason-extension-should-not-be-presented-in-certificate-request.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You may need to contact the Technical Account Manager for any of the customers at Armory. This can be because they are the official liaison for the company, or they have better visibility with the contacts in the company.

To get the record of truth with regards to which TAM is servicing a customer first use Salesforce. If all else fails, you can either contact @tams or go to the appropriate Slack Channel for the Company [\+How are Armory’s Slack Channels Organized?](https://paper.dropbox.com/doc/71hfYqPYoBiyNRq9QMsic)