---
title: "custom-deployment-faqs"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/custom/custom-deployment-faqs.md
depth: 4
in_degree: 0
out_degree: 2
images_b64: 0
---
#### How can we access helm repo name from the Helm connector?Direct link to heading(how-can-we-access-helm-repo-name-from-the-helm-connector)

We do not have a direct variable exposed for reading the repo name from the connector. The connector variable is only available in Custom deployment template. For normal usage we can make an api call to get the connector details and get the repo name from the "helmRepoUrl" attribute.

#### Can we disable the Fetch Instances in Custom deployment stage?Direct link to heading(can-we-disable-the-fetch-instances-in-custom-deployment-stage)

No, Fetch instances manifest check the deployed resources exist to be used at surface up on dashboard. Disabling such is not an available option.

#### What does expression infra.variables.projectID mean?Direct link to heading(what-does-expression-infravariablesprojectid-mean)

There are no variables inside an infrastructure definition. But, When you are using a custom deployment template in your infrastructure you can use variables inside that.

#### How to do a Flank Deployment in Harness?Direct link to heading(how-to-do-a-flank-deployment-in-harness)

You can use deployment templates for this use case. You can find more information on this [here](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/custom/custom-deployment-tutorial.md).

#### Does Harness provide Salesforce Deployment Template?Direct link to heading(does-harness-provide-salesforce-deployment-template)

Yes, Salesforce deployment template will help users deploy salesforce application and is available for users For more details, go to .

#### How does Harness support Google Cloud Run Deployment Templates?Direct link to heading(how-does-harness-support-google-cloud-run-deployment-templates)

Google Cloud Run Deployment Templates help in deployment template will help users deploy Google Cloud Run-based services For more details, go to .

#### Does Harness provide template library for Elastic Beanstalk services?Direct link to heading(does-harness-provide-template-library-for-elastic-beanstalk-services)

Yes ,Elastic Beanstalk Deployment template is used for deployment template will help users deploy Elastic Beanstalk services. For more details, go to .

#### Does Harness support deployment template to access variables such as a project variable?Direct link to heading(does-harness-support-deployment-template-to-access-variables-such-as-a-project-variable)

Yes, when using a custom deployment template in the infrastructure, one can use variables inside that. Project-level variables can be fetched using the `<+project.variableName>` syntax in the deployment template.

#### Can we specify a harness expression as a string in shell step?Direct link to heading(can-we-specify-a-harness-expression-as-a-string-in-shell-step)

Any expression in harness pipeline will be evaluated and hence currently it is not possible to pass the expression as part of the shell step as astring as it gets evaluated as well.

#### Does Harness support to configure a repository for Python packages in Nexus Artifact Source?Direct link to heading(does-harness-support-to-configure-a-repository-for-python-packages-in-nexus-artifact-source)

Nexus Artifact Source does not support Python \(PyPi\) package types. It only supports deployment of Zip, Tar, or container-based packages. For Python packages, consider using a different repository type or configuring a custom artifact source.

| [Previous Custom deployments using Deployment Templates](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/custom/custom-deployment-tutorial.md) | [Next Tanzu Application Services](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/tanzu.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article addresses some frequently asked questions about Custom deployments in Harness.