---
title: "harness-expressions-reference"
path: /harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-expressions-reference.md
depth: 4
in_degree: 1
out_degree: 35
images_b64: 1
---
## Related conceptsDirect link to heading(related-concepts)
- [Harness expressions](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md)
- [Define variables](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md)
- [Triggers Reference](../../../../harness-platform/use-harness-platform/triggers/triggers-reference.md)

| [Previous Use Harness expressions](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md) | [Next Branch-scoped build numbers](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/branch-build-sequence-id.md) |

Last updated 5 days ago

Was this helpful?
```
...
Pod Template:
 Labels: app=hello
      deployment=hello
      harness.io/release-name=release-2f9eadcc06e2c2225265ab3cbb1160bc5eacfd4f
 Containers:
  the-container:
  Image:   monopole/hello:1
...
```
```
repeat:
 items: <+stage.output.hosts>
```
```bash
## Get the pods in the default namespace
export KUBECONFIG=${HARNESS_KUBE_CONFIG_PATH} kubectl get pods -n default

## Restart a deployment object in the Kubernetes cluster
export KUBECONFIG=${HARNESS_KUBE_CONFIG_PATH}
kubectl rollout restart deployment/mysql-deployment
```
```
...
   manifests:
    - manifest:
      identifier: mymanifest        # <+manifests.MANIFEST_ID.identifier>
      type: K8sManifest           # <+manifests.MANIFEST_ID.type>
      spec:
       store:               # <+manifests.MANIFEST_ID.store>
        type: Harness
        spec:
         files:
          - account:/Templates
       valuesPaths:
        - account:/values.yaml
       skipResourceVersioning: false
...
```
```
...
   manifests:
    - manifest:
      identifier: mymanifest
      type: K8sManifest
      spec:
       store:
        type: Harness
        spec:
         files:
          - account:/Templates
...
```
```bash
service:
 name: Helm Chart
 identifier: Helm_Chart
 tags: {}
 serviceDefinition:
  spec:
   manifests:
    - manifest:
      identifier: nginx
      type: HelmChart
      spec:
       store:
        type: Http
        spec:
         connectorRef: Bitnami
       chartName: nginx
       helmVersion: V3
       skipResourceVersioning: false
       fetchHelmChartMetadata: true
       commandFlags:
        - commandType: Template
         flag: mychart -x templates/deployment.yaml
  type: Kubernetes
```
```
<+manifests.myHelmChart.spec.chartName>
```
```
<+manifests.<+manifestConfig.primaryManifestId>.spec.chartName>
```
```
<+manifests.<+manifestConfig.primaryManifestId>.spec.store>
```
```
<+artifacts.primary.tag>            # Example value: stable
<+artifacts.primary.image>           # Example value: index.docker.io/library/nginx:stable
<+artifacts.primary.imagePath>         # Example value: library/nginx
<+artifacts.primary.imagePullSecret>      # Example value: ****
<+artifacts.primary.dockerConfigJsonSecret>  # Example value: ****
<+artifacts.primary.type>           # Example value: DockerRegistry
<+artifacts.primary.connectorRef>       # Example value: DockerHub
```
```bash
echo <+<+artifacts.primary.label>.get("maintainer")>
echo <+<+artifacts.primary.label>.get("build_date")>
echo <+<+artifacts.primary.label>.get("multi.author")>
echo <+<+artifacts.primary.label>.get("key-value")>
echo <+<+artifacts.primary.label>.get("multi.key.value")>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness expressions are used to reference stored values in Harness. These can be YAML paths, JSON paths, user-defined variables, settings, secrets, and more.

While you can reference all variables with expressions, not all expressions reference true variables. However, Harness expressions are interchangeably referred to as Harness variables because they references stored values in the same way variables do in code.

This pages describe some [Harness expressions](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md) that you might find useful. Due to the way Harness generates expressions and the potential variations of pipeline, account, org, and project configurations, it is impossible to create an exhaustive list of all expressions.

**Account, org, and project expressions**

These expressions reference identifying information about your Harness account, organization, and project.
- `<+account.identifier>`: The [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) for your [Harness account](../../../../harness-platform/new-experience/subscriptions-and-licenses/view-account-info-and-subscribe-to-alerts.md).
- `<+account.name>`: Your Harness account name.
- `<+account.companyName>`: The company name associated with your Harness account.
- `<+org.identifier>`: The [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) of an organization in your Harness account. The referenced organization depends on the context where you use the expression.
- `<+org.name>`: The name of the organization.
- `<+org.description>`: The description of the organization.
- `<+project.identifier>`: The [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) of a Harness project in your Harness account. The referenced project depends on the context where you use the expression.
- `<+project.name>`: The name of the Harness project.
- `<+project.description>`: The description of the Harness project.
- `<+project.tags>`: All [Harness tags](../../../../harness-platform/new-experience/harness-platform-resources/tags/overview.md) attached to the project.

**Approval expressions**

Whenever a user grants an approval in a [Harness Manual Approval step](../../../../harness-platform/new-experience/harness-platform-resources/approvals/approvals-tutorial.md), the pipeline maintains the user information of the approver for the rest of the pipeline execution. You can use these variables in notifications after an approval is granted.

These expressions apply to Harness Manual Approval *steps* only. They do not apply to Approval stages or third-party approval steps \(such as Jira or ServiceNow approval steps\).
- `<+approval.approvalActivities[0].user.name>`: The Harness username of the approver.
- `<+approval.approvalActivities[0].user.email>`: The email address of the approver.
- `<+approval.approvalActivities[0].comments>`: User comments from the approval, formatted as a single string. This variable is populated from the `comment` output variable generated by the Approval step.

Use the index value to get information from different Approval steps in the same pipeline. For example, if you have a Deploy stage with two Approval steps, the pipeline maintains a separate set of approval variable values for each Approval step. Use the array index in the expressions to access the values for a specific approval.

**CI codebase and environment variables**

For information about variables and expressions relevant to Harness CI, go to:
- [CI codebase variables reference](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md)
- [CI environment variables reference](../../../../continuous-integration/new-experience/troubleshooting-and-resources/troubleshoot-harness-ci/ci-env-var.md)

**Custom variables**

For information about user-defined variables, including naming conventions, special handling, and other usage specifications, go to [Define variables](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md).

**Deployment environment expressions**

In Harness CD, environments represent your deployment targets \(such as QA, Prod, and so on\). Each environment contains one or more **Infrastructure Definitions** that list your target clusters, hosts, namespaces, and so on. You can use expressions to reference environment values, such as `<+env.name>`, in a service's Values YAML file, specs, and config files, for example:
- `<+env.name>`: The name of the environment used in the current stage.
- `<+env.identifier>`: The [entity identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) of the environment used in the current stage.
- `<+env.description>`: The description of the environment.
- `<+env.type>`: The environment type, such as `Production` or `PreProduction`.
- `<+env.envGroupName>`: The name of the environment group to which the environment belongs, if defined. This expression resolves only if the deployment is done on an environment group.
- `<+env.envGroupRef>`: The environment group reference. This expression resolves only if the deployment is done on an environment group.

Environment expressions are useful. For example, you can use them in Service steps, or you can use JEXL to evaluate them in conditional execution settings, such as `<+env.type> != "Production"`.

**Custom environment-level variables**

You can [define custom variables](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md) in your environment and service definitions, and you can use expressions to reference those custom variables.

Currently, there are two versions of services and environments, v1 and v2. Services and environments v1 are being replaced by services and environments v2. Go to [services overview](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/services-overview.md) and [environments overview](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/environment-overview.md) to compare the two versions.

To reference custom environment-level variables, use the expression syntax `<+env.variables.variableName>`.

**Deployment infrastructure expressions**

These expressions refer to deployment infrastructure configurations. Infrastructure definitions are associated with a deployment environment and they represent the actual clusters, hosts, etc., where Harness deploys a service.
- `<+infra.name>`: The name of the infrastructure definition used in a pipeline stage.
- `<+infra.infraIdentifier>`: The ID of the infrastructure definition used in a pipeline stage.
- `<+infra.tags>`: The . To reference a specific tag use `<+infra.tags.TAG_KEY>`.
- `<+infra.connectorRef>`: The ID of the Harness connector used in the Deploy stage's infrastructure definition.
- `<+infra.connector.name>`: The name of the Harness connector used in the infrastructure definition.
- `<+infra.namespace>`: The namespace used in the infrastructure definition.
- `<+infra.releaseName>`: The release name used in the infrastructure definition.

**INFRA\_KEY and INFRA\_KEY\_SHORT\_ID**

`<+INFRA_KEY>` references the infrastructure key, which is a unique string that identifies a deployment target infrastructure.

The infrastructure key is a combination of `serviceIdentifier`, `environmentIdentifier`, and a set of values unique to each infrastructure definition implementation \(Kubernetes cluster, etc.\) hashed using `SHA-1`. For example, for a Kubernetes Infrastructure, the infrastructure key is a hash of `serviceIdentifier-environmentIdentifier-connectorRef-namespace`. The format is `sha-1(service.id-env.id-[set of unique infra values])`.

`<+INFRA_KEY_SHORT_ID>` is a shortened form of `<+INFRA_KEY>`. The shortened form is obtained by removing all but the first six characters of the hash of the infrastructure key.

These expressions are literally `<+INFRA_KEY>` and `<+INFRA_KEY_SHORT_ID>`. These expressions use capital letters.

Infrastructure keys are typically used in the **Release Name** setting to add labels to release for tracking. For example, in the infrastructure definition of a deploy stage, the `<+INFRA_KEY>` is used in the **Release Name** to give the release a unique name, such as `release-<+INFRA_KEY>`.

When the deployment runs, Harness adds the release name as a label. For example, in a Kubernetes deployment, `release-<+INFRA_KEY` might resolve as `harness.io/release-name=release-2f9eadcc06e2c2225265ab3cbb1160bc5eacfd4f`.

With the `INFRA_KEY`, Harness can track the release for comparisons and rollback.

To resolve issues experienced with Kubernetes and Native Helm deployments when using the long form `release-<+INFRA_KEY>`, Harness now uses `<+INFRA_KEY_SHORT_ID>` in the default expression that Harness uses to generate a release name for the resources in Kubernetes and Native Helm deployments. This means that the **Release name** field, in the **Advanced** section of the **Cluster Details** in the infrastructure definition is now pre-populated with `release-<+INFRA_KEY_SHORT_ID>`.

**Deployment instance expressions**

The following instance expressions are supported in [Secure Shell \(SSH\) deployments](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-ng.md), [WinRM deployments](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial.md), and [Custom deployments using Deployment Templates](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/custom/custom-deployment-tutorial.md).

These deployments can be done on physical data centers, AWS, and Azure. The deployment target determines which expressions you can use.
- For Microsoft Azure, AWS, or any platform-agnostic Physical Data Center \(PDC\):
 - `<+instance.hostName>`: The host/container/pod name where the microservice/application is deployed.
 - `<+instance.host.instanceName>`: Same as `<+instance.hostName>`.
 - `<+instance.name>`: The name of the instance on which the service is deployed.
- For Microsoft Azure or AWS:
 - `<+instance.host.privateIp>`: The private IP of the host where the service is deployed.
 - `<+instance.host.publicIp>`: The public IP of the host where the service is deployed.

To use instance expressions in pipelines, you must use a repeat looping strategy and identify all the hosts for the stage as the target.

When you use an instance expression in your pipeline, such as in a **Shell Script** step, Harness applies the script to all target instances. You do not need to loop through instances in your script.

For examples, go to [Run a script on multiple target instances](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/run-a-script-on-multiple-target-instances.md).

**Instance attributes in deployment templates**

For Deployment Templates, you can use instance expressions to reference host properties defined in the **Instance Attributes** in the deployment template.

Instances collected by the mandatory **instancename** field can be referenced by the expressions `<+instance.hostName>`, `<+instance.host.instanceName>`, or `<+instance.name>`.

To reference the other properties added to **Instance Attributes**, use the expression syntax `<+instance.host.properties.PROPERTY_NAME>`. For example, if you added a property named `artifact`, you could reference it with the expression `<+instance.host.properties.artifact>`.

**Kubernetes deployment expressions**

**HARNESS\_KUBE\_CONFIG\_PATH**

While this does not follow the typical Harness expression syntax, `${HARNESS_KUBE_CONFIG_PATH}` is an expression referencing the path to a Harness-generated kubeconfig file containing the credentials you provided to Harness. The credentials can be used by kubectl commands by exporting their value to the KUBECONFIG environment variable.

Harness only generates this kubeconfig file when a delegate is outside of the target cluster and is making a remote connection. When you set up the Kubernetes cluster connector to connect to the cluster, you select the **Specify master URL and credentials** option. The master URL and credentials you supply in the connector are put in the kubeconfig file and used by the remote delegate to connect to the target cluster.

Consequently, you can only use `${HARNESS_KUBE_CONFIG_PATH}` when you are using a delegate outside the target cluster and a Kubernetes cluster connector with the **Specify master URL and credentials** option.

If you are running the script using an in-cluster delegate with the **Use the credentials of a specific Harness Delegate** credentials option, then there are no credentials to store in a kubeconfig file since the delegate is already an in-cluster process.

You can use the `${HARNESS_KUBE_CONFIG_PATH}` expression in a [Shell script](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md) step to set the environment variable at the beginning of your kubectl script, such as `export KUBECONFIG=${HARNESS_KUBE_CONFIG_PATH}`. It cannot be used in other scripts such as a Terraform script.

For example:

**kubernetes.release.revision**

You can use the expression `<+kubernetes.release.revision>` to get the deployment revision number.

This expression requires delegate version 23.04.79106 or later.

You can use this expression:
- In the `values.yaml` file, OpenShift Params, and Kustomize Patches.
- To reference the current Harness release number as part of your manifest.
- To reference versioned ConfigMaps and secrets in custom resources and fields unknown by Harness.

**Important:** Users must update their delegate to version to use this expression.

**Manifest expressions**

Harness has generic manifest expressions and manifest expressions for specific deployment types.

Manifest settings are referenced by the manifest ID, which is located at `service.serviceDefinition.spec.manifests.manifest.identifier` in the Harness Service YAML.

Use Service YAML to get manifest expression paths

Reviewing the Service YAML can help you determine the expressions you can use. For example, you can create the expression `<+manifests.mymanifest.valuesPaths>` using the manifest `identifier` and the `valuesPaths` in the following YAML:

Here are some generic manifest expressions:
- `<+manifest.MANIFEST_ID.commitId>`: The commit Id of the manifests used in a service. This is captured in the Deployment step .
- `<+manifests.MANIFEST_ID.identifier>`: Resolves to the manifest `identifier` in Harness. The `MANIFEST_ID` is the same as the resolved value of this expression; however, you could use this to use the manifest ID in a script, for example.
- `<+manifests.MANIFEST_ID.type>`: Resolves to the manifest `type`.
- `<+manifests.MANIFEST_ID.store>`: Resolves to where the manifest is stored. In the following example, the manifest is stored in the [Harness File Store](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/add-inline-manifests-using-file-store.md):

**Helm chart expressions**

For [Kubernetes Helm](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/helm/deploy-helm-charts.md) and [Native Helm](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/helm/native-helm-quickstart.md) deployments, you can use the following built-in expressions in your pipeline stage steps to reference chart details.

Expression

`<+manifests.MANIFEST_ID.helm.name>`

Helm chart name.

`<+manifests.MANIFEST_ID.helm.description>`

Helm chart description.

`<+manifests.MANIFEST_ID.helm.version>`

Helm Chart version.

`<+manifests.MANIFEST_ID.helm.apiVersion>`

Chart.yaml API version.

`<+manifests.MANIFEST_ID.helm.appVersion>`

The app version.

`<+manifests.MANIFEST_ID.helm.kubeVersion>`

Kubernetes version constraint.

`<+manifests.MANIFEST_ID.helm.metadata.url>`

Helm Chart repository URL.

`<+manifests.MANIFEST_ID.helm.metadata.basePath>`

Helm Chart base path, available only for OCI, GCS, and S3.

`<+manifests.MANIFEST_ID.helm.metadata.bucketName>`

Helm Chart bucket name, available only for GCS and S3.

`<+manifests.MANIFEST_ID.helm.metadata.commitId>`

Store commit Id, available only when manifest is stored in a Git repo and Harness is configured to use latest commit.

`<+manifests.MANIFEST_ID.helm.metadata.branch>`

Store branch name, available only when manifest is stored in a Git repo and Harness is configured to use a branch.

`<+manifests.MANIFEST_ID.spec.chartName>`

The chart name specified in the manifest configuration.

`<+manifests.MANIFEST_ID.spec.chartVersion>`

The chart version specified in the manifest configuration.

`<+manifests.MANIFEST_ID.spec.subChartPath>`

The sub-chart path specified in the manifest configuration.

`<+manifests.MANIFEST_ID.spec.store>`

The store configuration for the manifest \(for example, HTTP, Git, OCI\).

`<+manifests.MANIFEST_ID.spec.valuesPaths>`

The values file paths specified in the manifest configuration.

Select **Fetch Helm Chart Metadata** in the **Manifest Details** page's **Advanced** section to enable this functionality.



picture 0

The `MANIFEST_ID` is located in `service.serviceDefinition.spec.manifests.manifest.identifier` in the Harness service YAML. In the following example, it is `nginx`:

It can also be fetched using the expression `<+manifestConfig.primaryManifestId>`. This expression is supported in multiple Helm chart manifest configurations.

#### Using primary manifest ID in expressionsDirect link to heading(using-primary-manifest-id-in-expressions)

When you have multiple manifests configured in a service, you can reference the primary manifest dynamically using `<+manifestConfig.primaryManifestId>`. This is useful when you need to construct expressions without hardcoding the manifest identifier.

For example, instead of using a hardcoded manifest ID:

You can use the primary manifest ID dynamically:

This approach allows your expressions to work regardless of the specific manifest identifier used in the service configuration.

**Kubernetes manifest expressions**

For Kubernetes deployments, you can use expressions to reference manifest configuration details.

The `MANIFEST_ID` is located in `service.serviceDefinition.spec.manifests.manifest.identifier` in the Harness service YAML.

`<+manifests.MANIFEST_ID.identifier>`

Resolves to the manifest identifier in Harness.

`<+manifests.MANIFEST_ID.type>`

Resolves to the manifest type \(for example, K8sManifest\).

The store configuration for the manifest \(for example, Git, GitHub, Harness File Store\).

You can also use `<+manifestConfig.primaryManifestId>` to reference the primary manifest identifier dynamically:

This allows your expressions to work regardless of the specific manifest identifier used in the service configuration.

**Pipeline expressions**

The following expressions reference information about a pipeline run, such as the execution ID or start time. For expressions referencing custom pipeline variables, go to . For expressions referencing pipeline triggers, go to .
- `<+pipeline.identifier>`: The pipeline's [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) for the pipeline.
- `<+pipeline.name>`: The name of the current pipeline.
- `<+pipeline.tags>`: The [tags](../../../../harness-platform/new-experience/harness-platform-resources/tags/overview.md) for a pipeline. To reference a specific tag, use `<+pipeline.tags.TAG_NAME>`.
- `<+pipeline.executionId>`: Every pipeline run \(execution\) is given a universally unique identifier \(UUID\). The UUID can be referenced anywhere. The UUID forms the unique execution URL, for example:`https://app.harness.io/ng/#/account/:accountId/cd/orgs/default/projects/:projectId/pipelines/:pipelineId/executions/:executionId/pipeline`.
- `<+pipeline.resumedExecutionId>`: The execution ID of the root or original execution. This value is different from the `executionId` when it is a retry.
- `<+pipeline.sequenceId>`: The incremental sequential Id for the execution of a pipeline.
While the `<+pipeline.executionId>` is randomly generated for each execution, the `<+pipeline.sequenceId>` increments with each run of the pipeline. The first run of a pipeline receives a sequence Id of 1 and each subsequent execution is incremented by 1.
For CD pipelines, the Id is named execution. For CI pipelines, the Id is named builds.
![][img-1]
You can use `<+pipeline.sequenceId>` to tag a CI build when you push it to a repository, and then use `<+pipeline.sequenceId>` to pull the same build and tag in a subsequent stage. Go to [Build and test on a Kubernetes cluster build infrastructure tutorial](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/tutorial-ci-kubernetes-build-infra.md) and [Integrating CD with other Harness modules](../../../../continuous-delivery/troubleshooting-and-resources/resources/integrating-cd-other-modules.md) for examples of this pattern.
- `<+pipeline.branchSeqId>`: The incremental sequence ID scoped to the current branch and repository combination. Unlike `sequenceId` which increments globally, this counter increments independently for each unique pipeline \+ branch \+ repository combination. Returns `null` for tag builds or when branch context is unavailable. Requires the `CI_ENABLE_BRANCH_SEQUENCE_ID` feature flag. Go to [Branch build sequence ID](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/branch-build-sequence-id.md) to learn how this counter is scoped.
- `<+pipeline.executionUrl>`: The execution URL of the pipeline. This is the same URL you see in your browser when you are viewing the pipeline execution.
Harness has deprecated the version of this expression with an additional period, `<+pipeline.execution.Url>`.
- `<+pipeline.executionMode>`: This expression describes the pipeline's execution mode:
 - `NORMAL`: A normal execution. It could either have succeeded or failed.
 - `POST_EXECUTION_ROLLBACK`: A [post-deployment rollback](../../../../continuous-delivery/use-continuous-delivery/manage-deployments/rollback-deployments.md) execution.
 - `PIPELINE_ROLLBACK`: A rollback pipeline execution.
This expression is useful in conditional executions. For example, you can create a conditional execution to ensure that a step runs only when a post-deployment rollback happens.
- `<+pipeline.startTs>`: The start time of a pipeline execution in [Unix Epoch format](https://www.epoch101.com/).
- `<+pipeline.selectedStages>`: The list of stages selected for execution.
- `<+pipeline.delegateSelectors>`: The pipeline-level [delegate selectors](../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) selected via runtime input.
- `<+pipeline.storeType>`: If the pipeline is stored in Harness, the expression resolves to `inline`. If the pipeline is stored in a Git repository, the expression resolves to `remote`.
- `<+pipeline.repo>`: For remote pipelines, the expression resolves to the Git repository name. For inline pipelines, the expression resolves to `null`.
- `<+pipeline.branch>`: For remote pipelines, the expression resolves to the Git branch where the pipeline exists. For inline pipelines, the expression resolves to `null`.
- `<pipeline.orgIdentifier`>: The [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) of an organization in your Harness account. The referenced organization is the pipeline's organization.

**Input set expressions**

When a pipeline execution uses one or more input sets, Harness exposes metadata about those input sets as runtime expressions. You can use these expressions anywhere in your pipeline to reference input set details. For example, you can include an input set name in an Artifactory repository path or log which input sets were applied during a run.

Input set expressions use a zero-based array index. If multiple input sets are applied to an execution, use the index to reference each one: `<+inputSet.details[0].name>` for the first, `<+inputSet.details[1].name>` for the second, and so on.

`<+inputSet.details[0].identifier>`

The identifier of the input set.

`<+inputSet.details[0].name>`

The name of the input set.

`<+inputSet.details[0].description>`

The description of the input set.

`<+inputSet.details[0].inputSetType>`

The type of the input set: `INPUT_SET` or `OVERLAY_INPUT_SET`.

`<+inputSet.details[0].tags>`

The [tags](../../../../harness-platform/new-experience/harness-platform-resources/tags/overview.md) on the input set.

`<+inputSet.details[0].orgIdentifier>`

The identifier of the organization the input set belongs to.

`<+inputSet.details[0].projectIdentifier>`

The identifier of the project the input set belongs to.

`<+inputSet.details[0].pipelineIdentifier>`

The identifier of the pipeline the input set is associated with.

These expressions resolve at runtime only when the execution was triggered with one or more input sets. If the pipeline was run without any input sets, the `details` array is empty and these expressions resolve to `null`.

**Secrets expressions**

The primary way to reference secrets is with expressions like `<+secrets.getValue("SECRET_ID")>`.

For information about referencing secrets, go to the [Secrets documentation](../../../../harness-platform/new-experience/harness-platform-resources/secrets.md).

**Service expressions**

Services represent your microservices and other workloads. Each service contains a **Service Definition** that defines your deployment artifacts, manifests or specifications, configuration files, and service-specific variables.
- `<+service.name>`: The name of the service defined in the stage where you use this expression.
- `<+service.description>`: The description of the service.
- `<+service.tags>`: The [tags](../../../../harness-platform/new-experience/harness-platform-resources/tags/overview.md) on the service. To reference a specific tag use `<+service.tags.TAG_KEY>`.
- `<+service.identifier>`: The [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) of the service.
- `<+service.type>`: Resolves to stage service type, such as Kubernetes.
- `<+service.gitOpsEnabled>`: Resolves to a Boolean value to indicate whether the [GitOps option](../../../../continuous-delivery/use-gitops/get-started/harness-cd-git-ops-quickstart.md) is enabled \(`true`\) or not \(`false`\). When the feature flag `CDS_GITOPS_MERGE_K8S_SERVICES` is enabled, this expression is no longer relevant as the GitOps checkbox is removed and services use GitOps Repository Sources instead.

**Check expression isResolved isUnresolved null replacement**

Harness supports expressions to check if a value is resolved instead of relying on null checks.

The expression `<+expression.isResolved(<+pipeline.variables.var1>)>` verifies whether a variable resolves to a non-null value. Similarly, `<+expression.isUnresolved(<+pipeline.variables.var1>)>` can be used to check if a variable remains unresolved. It is recommended to use these expressions instead of `<+<+pipeline.variables.var1> != null>` for more reliable evaluation in pipelines.

These expressions only will evaluated variables, and does not evaluate secrets resolution.

**Custom service-level variables**

To reference custom v2 service-level variables, use the expression syntax `<+serviceVariables.VARIABLE_NAME>`.

To reference custom v1 service-level variables, use the expression syntax `<+serviceConfig.serviceDefinition.spec.variables.VARIABLE_NAME>`.

**OVERRIDE SERVICE VARIABLES**

To , use`<+serviceVariableOverrides.VARIABLE_NAME>`. This provides significant flexibility and control over your pipelines.

**Service artifacts expressions**

You can use artifact expressions if you have selected an artifact in the [service definition of a service you are deploying](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/services-overview.md). If you have not selected an artifact, or your artifact is configured as runtime input \(`<+input>`\), you must select an artifact at pipeline runtime.

Go to [CD artifact sources](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/artifact-sources.md) for artifact expression usage examples.

Example: Kubernetes artifacts expressions

Here are example values for common artifact expressions for a Kubernetes deployment of a Docker image on Docker Hub:

You can also have and .

For a detailed example, go to [Add container images as artifacts for Kubernetes deployments](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/cd-kubernetes-category/add-artifacts-for-kubernetes-deployments.md) and [Add a Kubernetes sidecar container](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/cd-kubernetes-category/add-a-kubernetes-sidecar-container.md)

**Primary artifact names and paths**

Use `<+artifacts.primary.image>` or `<+artifacts.primary.imagePath>` in your `values.yaml` file when you want to deploy an artifact you have added to the **Artifacts** section of a CD stage service definition.
- `<+artifacts.primary.image>`: The full location path to the Docker image, such as `docker.io/bitnami/nginx:1.22.0-debian-11-r0`.
 - For non-containerized artifacts, use instead.
 - To get the image name only, use `<+artifacts.primary.imagePath>`.
- `<+artifacts.primary.imagePath>`: The image name, such as `nginx`. To get the entire image location path use `<+artifacts.primary.image>`.
- `<+artifacts.primary.path>`: The full path to the non-containerized artifact. This expression is used in non-containerized deployments.
- `<+artifacts.primary.filePath>`: The file name of the non-containerized artifact. This expression is used in non-containerized deployments, such as a .zip file in AWS S3.

Go to [Harness Kubernetes services](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) and [Example Kubernetes Manifests using Go Templating](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/cd-k8s-ref/example-kubernetes-manifests-using-go-templating.md) for more usage examples.

**Primary artifact ID, tags, and labels**

Use these expressions to get artifact identifiers, tags, and labels.
- `<+artifacts.primary.identifier>`: The **Id** of the **Primary** artifact added in a Service's **Artifacts** section.
- `<+artifacts.primary.tag>`: The tags on the pushed, pulled, or deployed artifact, such as AMI tags. For example, if you deployed the Docker image `nginx:stable-perl`, the `<+artifacts.primary.tag>` is `stable-perl`. This expression has no relationship to .

**NOTE**

GAR\(Google Artifact Registry\) does not have a tag field but a rather a version which can be fetched using `<+artifacts.primary.version>`
- `<+<+artifacts.primary.label>.get("")>`: This expression uses the `get()` method to extract Docker labels from a Docker image artifact. Specify the label key in `get()`. For example `<+<+artifacts.primary.label>.get("maintainer")>` pulls the maintainer tag, such as `maintainer=dev@someproject.org`.

Example: Reference artifact labels

You can reference labels in Shell Script steps or elsewhere, for example:

When you run the pipeline, the expressions resolve to their respective label values in the execution logs.

**Primary artifact repo type and connector**
- `<+artifacts.primary.type>`: The type of repository used to add this artifact in the service's **Artifacts** section. For example, Docker Hub, ECR, or GCR.
- `<+artifacts.primary.connectorRef>`: The ID of the Harness connector used to connect to the artifact repository.

**Primary artifact metadata**
- `<+artifacts.primary.metadata.SHA>` or `<+artifacts.primary.metadata.SHAV2>`: Digest/SHA256 hash of the Docker image.
Since Docker image manifest API supports two schema versions, schemaVersion1 and schemaVersion2, there could be SHA values corresponding to each version. For the SHA value of schemaVersion1, use `<+artifacts.primary.metadata.SHA>`. For the SHA value of schemaVersion2, use `<+artifacts.primary.metadata.SHAV2>`.
- `<+artifact.metadata.fileName>` and `<+artifact.metadata.url>`: The artifact metadata file name and metadata file URL. Not applicable to all artifact types. If populated, you can find these values in the execution details for the **Service** step, under the **Output** tab. Go to [CD artifact sources](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/artifact-sources.md) for details on these fields.

**Artifacts with dockercfg or dockerconfigjson**
- `<+artifacts.primary.imagePullSecret>`: If your Kubernetes cluster does not have permission to access a private Docker registry, the `values.yaml` file or manifest file in the service definition's **Manifests** section must use the `dockercfg` parameter. Then, if you add the Docker image in the service definition's **Artifacts** section, you can reference it with `dockercfg: <+artifacts.primary.imagePullSecret>`.
- `<+artifacts.primary.dockerConfigJsonSecret>`: If your Kubernetes cluster does not have permission to access a private Docker registry, the `values.yaml` file or manifest file in the service definition's **Manifests** section must use the `dockerconfigjson` parameter. Then, if you add the Docker image in the service definition's **Artifacts** section, you can reference it with `dockerconfigjson: <+artifact.dockerConfigJsonSecret>`.

Go to [Pull an Image from a Private Registry for Kubernetes](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/cd-kubernetes-category/pull-an-image-from-a-private-registry-for-kubernetes.md) and [Harness Kubernetes services](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) for setup examples.

**Rollback artifacts**

You can use the syntax `<+rollbackArtifact.ARTIFACT_DEFINITION_ID>` to pull artifact rollback information. For example, use `<+rollbackArtifact.metadata.image>` to pull the metadata of the artifact image used in the last successful deployment.

Harness pulls rollback artifact information from the last successful deployment. If there is no previous successful deployment, then rollback artifact expressions resolve to `null`.

**Sidecar artifacts**

Sidecar artifact expressions include:
- `<+artifacts.sidecars.SIDECAR_IDENTIFIER.imagePath>`
- `<+artifacts.sidecars.SIDECAR_IDENTIFIER.image>`
- `<+artifacts.sidecars.SIDECAR_IDENTIFIER.type>`
- `<+artifacts.sidecars.SIDECAR_IDENTIFIER.tag>`
- `<+artifacts.sidecars.SIDECAR_IDENTIFIER.connectorRef>`

Replace `SIDECAR_IDENTIFIER` with the **Sidecar Identifier/ID** assigned when you added the artifact to Harness.

**Service config files expressions**

You can use these expressions to reference files added in a service's **Config Files** section.
- `<+configFile.getAsString("CONFIG_FILE_ID")>`: Get config file contents as plain text.
- `<+configFile.getAsBase64("CONFIG_FILE_ID")>`: Get config file contents with Base64-encoding.

Go to to configure these expressions.

**Stage expressions**

The following expressions reference information for a pipeline stage.
- `<+stage.name>`: The name of the stage. The resolved value depends on the context where you use the expression.
- `<+stage.description>`: The description of the stage.
- `<+stage.tags>`: The [tags](../../../../harness-platform/new-experience/harness-platform-resources/tags/overview.md) on the stage. To reference a specific tag, use `<+stage.tags.TAG_NAME>`. To reference tags from a stage outside the stage where you use the expression, use `<+pipeline.stages.STAGE_ID.tags.TAG_NAME>`.
- `<+stage.identifier>`: The [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md) of the stage.
- `<+stage.output.hosts>`: Lists all of the target hosts when deploying to multiple hosts.
When you are deploying to multiple hosts, such as with an SSH, WinRM, or deployment template stage, you can run the same step on all of the target hosts. To run the step on all hosts, use a repeat looping strategy and identify all the hosts for the stage as the target. Go to and [Secure Shell \(SSH\) deployments](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-ng.md) for more examples.
- `<+stage.executionUrl>`: The execution URL of the stage. This is the same URL you see in your browser when you are viewing the pipeline execution. To get the execution URL for a specific stage in a pipeline use `<+pipeline.stages.STAGE_ID.executionUrl>`
- `<+stage.delegateSelectors>`: The stage-level [delegate selectors](../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/select-delegates-with-selectors.md) selected via runtime input.

**Custom stage variables**

For information about custom stage variables, go to [Define variables](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md).

**Status expressions**

Pipeline, stage, and step status values are a Java enum. You can see the list of values in the **Status** filter on the Executions, Builds, or Deployments page:

You can use any status value in a JEXL condition. For example, `<+pipeline.stages.stage1.status> == "FAILED"`.
- `<+pipeline.stages.STAGE_ID.status>`: The status of a stage. You must use the expression after the target stage has executed.
- `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.status>`: The status of a step. You must use the expression after the target step has executed.

**Looping strategy statuses**

The statuses of the nodes \(stages/steps\) using a matrix/repeat looping strategy can be `RUNNING`, `FAILED`, or `SUCCESS`.

Harness provides the following expressions to retrieve the current status of the node \(stage/step\) using a looping strategy. The expressions are available in pipelines during execution and rollback.
- `<+strategy.currentStatus>`: The current status of the looping strategy for the node with maximum depth.
 - When this expression is used in a step, Harness will resolve it to the looping strategy current status of the first parent node \(stage/step\) of the step.
 - In cases where both the step and the stage have the looping strategy configured, the expression will resolve to the looping strategy status of the current step.
 - If the step \(or step group\) does not have the looping strategy configured, the expression will instead resolve to the looping strategy status of the current stage.
- `<+strategy.node.STRATEGY_NODE_IDENTIFIER.currentStatus>`: The current status of the looping strategy for the node with a specific stage/step identifier, `STRATEGY_NODE_IDENTIFIER`. For example, `echo <+strategy.node.cs1.currentStatus>`.
- `<+<+strategy.node>.get("STRATEGY_NODE_IDENTIFIER").currentStatus>`: The current status of the looping strategy for the node with a specific stage/step identifier, `STRATEGY_NODE_IDENTIFIER`. For example, `echo <+<+strategy.node>.get("ShellScript_1").currentStatus>`.

**Status, currentStatus, and liveStatus**

Pipeline and stage status expressions can reference the `status`, `currentStatus`, or `liveStatus`. These variables track different statuses, and they can resolve differently depending on the success or failure of specific steps or stages.

`status` refers to the running status of a single node. `currentStatus` and `liveStatus` provide the combined statuses of all running steps within a pipeline or stage. The difference between status types is based on how they handle step failures and if the status of steps running in a matrix or strategy is included in the overall status calculation.
- **Status**: `status` expressions \(such as `<+pipeline.stages.STAGE_ID.status>`\) refer to the current running status of a single node, such as a pipeline, stage, or step. It provides information about the state of that specific node without considering the status of any parent, child, or sibling nodes. It reports the direct status of the target node.
- **Current Status**: `currentStatus` expressions \(such as `<+pipeline.stages.STAGE_ID.currentStatus>`\) represent the combined status of all the running steps within a pipeline or stage, except steps generated from matrix/repeat looping strategies.
`currentStatus` uses the statuses of all non-matrix steps to determine the overall status. If *any* non-matrix step fails, regardless of the progress or status of other steps, the `currentStatus` of both the pipeline and the stage resolves as `Failed`. This means that the failure of one step can affect the status of the entire pipeline or stage.
`currentStatus` *ignores* steps generated from matrix/repeat looping strategies. This means that if a pipeline includes a step generated from a matrix, and the matrix step fails while all other steps succeed, then the `currentStatus` is `Success` because `currentStatus` ignores the matrix step.
- **Live Status**: Like `currentStatus`, `liveStatus` expressions \(such as `<+pipeline.stages.stage1.liveStatus>`\) also provide the combined status of all the running steps within a pipeline or stage; however, it also considers the status of steps generated from matrix/repeat looping strategies.
`liveStatus` considers the statuses of *all* steps to determine the overall status. If *any* step fails, the `liveStatus` of both the pipeline and the stage resolves as `Failed`, regardless of the individual status of running or completed steps.
`liveStatus` *includes* steps generated by matrix/repeat looping strategies. This means that if a pipeline includes a step generated from a matrix, and the matrix step fails while all other steps succeed, then the `liveStatus` is `Failed` because `liveStatus` includes the matrix step.

Example: Status determination

The following example describes an ongoing execution with three steps named `step1`, `step2`, and `step3` within a stage called `stage1`.

`step1` is executed using a matrix strategy, specifically with two values: `"john"` and `"doe"`.

Assume this pipeline is running and the stage, steps, and matrix instances of `step3` have the following statuses:
- `stage1`: Running
- `step1`: Success
- `step2`: Success
- `step3` \(matrix\): Running
 - `"john"`: Failed
 - `"doe"`: Success

In this example, the status values for `stage1` are as follows:
- The `status` of `stage1` is `Running`. This is taken directly from the execution status of `stage1`.
- The `currentStatus` of `stage1` is `Success`. This is determined from the statuses of all steps in the stage, excluding the matrix steps generated by `step3`.
- The `liveStatus` of `stage1` is `Failed`. This is determined by considering the statuses of all steps in the stage, including the matrix steps generated by `step3`.

**Step group expressions**

The following expressions are for step groups in pipeline stages.
- `<+stepGroup.variables>`: References a collection of variables within the step group.
- `<+stepGroup.getParentStepGroup>`: References a collection of variables from the parent of the step group.

**Step expressions**

The following expressions are for steps in pipeline stages.
- `<+step.name>`: The step name. The resolved value is relative to the context where you use the expression.
- `<+step.identifier>`: The step [identifier](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md).
- `<+step.executionUrl>`: The execution URL of the step. This is the same URL you see in your browser when you are viewing the pipeline execution. To get the execution URL for a specific step in a pipeline, use `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.executionUrl>`.
- `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.log.url>`: Resolves to a secure Log Service URL for downloading a step's execution logs. Send an HTTP POST to this URL with an `x-api-key` header containing a valid [Harness PAT](../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) to receive a time-bound link to a ZIP file of the step's logs. For an end-to-end example, go to .
- `<+steps.STEP_ID.retryCount>` or `<+execution.steps.STEP_ID.retryCount>`: When you set a failure strategy to **Retry Step**, you can specify the retry count for a step or all steps in the stage. The `retryCount` expressions resolve to the total number of times a step was retried.

**Strategy expressions**

You can use Harness expressions to retrieve the current execution status or identifiers for iterations of a matrix or repeat looping strategy.

**Trigger expressions**

The following expressions reference details about the trigger that started a pipeline execution.
- General Git trigger and payload expressions: Harness includes built-in expressions for referencing trigger details such as the `<+trigger.type>` or `<+trigger.event>`. For a complete list, go to the [Triggers Reference](../../../../harness-platform/use-harness-platform/triggers/triggers-reference.md).
- `<+trigger.artifact.build>`: Resolves to the artifact version \(such as a Docker Tag\) that initiated an [On New Artifact Trigger](../../../../harness-platform/new-experience/harness-platform-resources/triggers/trigger-on-a-new-artifact.md).
When you add a new artifact trigger, you select the artifact to listen on, and its **Tag** setting is automatically populated with `<+trigger.artifact.build>`.
The `<+trigger.artifact.build>` used for **Tag** makes sure that the new artifact version that executed the trigger is used for the deployment.
Adding a new tag to the artifact fires the trigger and executes the pipeline. Harness resolves `<+trigger.artifact.build>` to the tag that fired the trigger. This makes sure that the new tag is used when pulling the artifact and the new artifact version is deployed.
- `<+trigger.artifact.source.connectorRef>`: Resolves to the Harness connector Id for the connector used to monitor the artifact registry that fired the trigger.
- `<+trigger.artifact.source.imagePath>`: Resolves to the image path for the artifact that fired the trigger.
- `<+pipeline.triggeredBy.name>`: The name of the user or the trigger name if the pipeline is triggered using a webhook.
 - Go to [Trigger Pipelines using Git Events](../../../../harness-platform/use-harness-platform/triggers/triggering-pipelines.md) to configure webhook triggers.
 - If a user name is not present in the event payload, the `<+pipeline.triggeredBy.name>` expression will resolve as empty. For example, in the SaaS edition of Bitbucket, a user name is not present.
 - User names containing non-ASCII characters \(such as accented letters like é, á, or ñ\) can cause an `X-TRIGGERED-BY-NAME` header validation error. HTTP headers only support ASCII characters, and the triggered-by name is passed as an HTTP header internally. As a workaround, remove accented or non-ASCII characters from the user's display name in Harness. For more details, go to .
- `<+pipeline.triggeredBy.email>`: The email of the user who triggered the pipeline. This returns `null` if the pipeline is triggered using a webhook. Go to [Trigger How-tos](../../../../harness-platform/new-experience/harness-platform-resources/triggers.md) for related trigger configuration steps.
- `<+pipeline.triggerType>`: The type of trigger. Similar to `<+trigger.type>`.

Here are the possible `<+pipeline.triggerType>` and `<+trigger.type>` values.

**<\+pipeline.triggerType>**

**<\+trigger.type>**

**Description**

ARTIFACT

New artifact trigger. For example, new Docker Hub image tag

SCHEDULER\_CRON

Scheduled

Scheduled Cron trigger

MANUAL

`null`

Pipeline triggered using the RUN button in the user interface

WEBHOOK\_CUSTOM

Custom

Custom webhook trigger

WEBHOOK

SCM webhook trigger. For example, GitHub pull request

Triggers and RBAC

Harness RBAC is applied to triggers in Harness, but it is not applied to the repositories used by the triggers.

For example, you might have an [On New Artifact Trigger](../../../../harness-platform/new-experience/harness-platform-resources/triggers/trigger-on-a-new-artifact.md) that is started when a new artifact is added to the artifact repo. Or a [Webhook Trigger](../../../../harness-platform/use-harness-platform/triggers/triggering-pipelines.md) that is started when a PR is merged.

You can select who can create and use these triggers within Harness. However, you must use your repository's RBAC to control who can add the artifacts or initiate events that start the Harness trigger.

**Fetch Original Executions Details when Rollback occurs**

Below are the expressions to fetch the original execution details when a rollback occurs, ensuring that the system can accurately reference the execution context from which the rollback is initiated:-
- `<+pipeline.originalExecution.executionId>`
- `<+pipeline.originalExecution.startTs>`
- `+pipeline.originalExecution.endTs`
- `<+pipeline.originalExecution.status>`
- `<+pipeline.originalExecution.sequenceId>`
- `<+pipeline.originalExecution.storeType>`
- `+pipeline.originalExecution.branch>`
- `<+pipeline.originalExecution.repo>`
- `<+pipeline.originalExecution.triggeredBy>`
- `<+pipeline.originalExecution.executionMode>`
- `<+pipeline.originalExecution.tags>`
- `<+pipeline.originalExecution.triggerType>`
- `<+pipeline.originalExecution.name>`
- `<+pipeline.originalExecution.identifier>`

These expressions will not work when called during normal execution; they will only function correctly when invoked during a rollback execution of the original execution.

### Notification event type expressionDirect link to heading(notification-event-type-expression)

Below is the expression to fetch the notification event type:

`<+notification.eventType>`

This expression is only supported for Custom Notification Templates.

### Handle rollback scenarios with rollbackStepsDirect link to heading(handling-rollback-scenarios-with-rollbacksteps)

You can detect and handle rollback scenarios using various built-in expressions. One useful expression for stage-specific rollback handling is `rollbackSteps`, which helps determine if a stage is currently being rolled back, even when the pipeline itself may still be running in normal execution mode.

The rollbackSteps expression lists all steps being executed in rollback mode when the associated stage is being rolled back. It allows you to implement rollback-specific logic in your pipeline.

**Example Use Case**: If you want to apply custom failure handling or rollback logic for a stage in rollback mode, use the rollbackSteps expression in combination with the pipeline execution mode.

**Sample Expression for Rollback Detection**

Here are some sample expressions that demonstrate how to use `rollbackSteps` to detect different rollback scenarios:

**Detecting Stage Rollback**

`isStageRollback=<+<+rollbackSteps>!=null && <+pipeline.executionMode> == "NORMAL">`

This expression checks if the current stage is executing rollback steps while the pipeline is running in normal execution mode.

**Detecting Pipeline Rollback**

`isPipelineRollback=<+<+pipeline.executionMode> == "PIPELINE_ROLLBACK">`

This checks if the entire pipeline is in rollback mode.

**Detecting Post-Execution Rollback**

`isPostProdRollback=<+<+pipeline.executionMode> == "POST_EXECUTION_ROLLBACK">`

### Connector type variableDirect link to heading(connector-type-variable)

You can reference any connector’s attributes \(name, identifier, type, spec fields, etc.\) via JEXL in **account**, **organisation** and **project**-level scopes. When no scope is specified, the project scope is assumed.

**Scope Resolution**

Connector lookups follow a three-tier hierarchy \(**account**, **organization**, then **project**\), based on the prefix you provide:
- **Account scope**: Use the `account.` prefix to explicitly fetch an account-level connector. For example:
 - `<+connector.get("account.myConnector").type>`
 - `<+connector.get("account.artifactory").spec.passwordRef>`
- **Organization scope**: Use the `org.` prefix to target an org-level connector. For example:
 - `<+connector.get("org.myConnector").identifier>`
 - `<+connector.get("org.artifactory").type>`
- **Project level \(no prefix\)**: For project-level connectors, there is no need to specify any prefix. For example:
 - `<+connector.get("myConnector").name>`
 - `<+connector.get("artifactory").spec.passwordRef>`

### Date and time expressionsDirect link to heading(date-and-time-expressions)

You can now use built-in expressions to get the current system date and time during pipeline execution. These are helpful for tagging, logging, or generating time-based identifiers in your steps. These values are generated in UTC timezone.

You can use the following expressions:
- `<+currentTime()>` : Returns the current date and time with milliseconds.
Sample usage: `echo <+currentTime()>`
Output: `2025-06-26T11:55:00.790+0000`
- `<+currentDate()>` : Returns the current date in `YYYY-MM-DD` format.
Sample usage: `echo <+currentDate()>`
Output: `2025-06-26`

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,AAAAGGZ0eXBhdmlmAAAAAG1pZjFtaWFmAAAA0m1ldGEAAAAAAAAAIWhkbHIAAAAAAAAAAHBpY3QAAAAAAAAAAAAAAAAAAAAADnBpdG0AAAAAAAEAAAAeaWxvYwAAAABEAAABAAEAAAABAAAA8gAAG0AAAAAjaWluZgAAAAAAAQAAABVpbmZlAgAAAAABAABhdjAxAAAAAFZpcHJwAAAAOGlwY28AAAAUaXNwZQAAAAAAAAHKAAAA6QAAAAxhdjFDgT9AAAAAABBwaXhpAAAAAAMKCgoAAAAWaXBtYQAAAAAAAAABAAEDAYIDAAAbSG1kYXQSAAoJP+H5PQXgIaDaMrA2ZoUOL0s1Fn+wH+gIFAQ0AAAAAAAooooIIIqAAK8L2AJBjkL1s/QV00wmAQBrRLwq1lawSvvdipSL449pUKz2CCotzKuPCHtWuzugES2Bg6hGl3T1CqqGDVzemLcAaIcVUoLFArhKN4vW5eWQl36mn1SdbIateW4DFm7L0otKFOKMaJtTveGlr+iVfyG0xWohwAOA0f1Wg5WHFDuBLqgq+y6OSbeQ6sWrSYVt1aLyD5fM2wbnFmDKhLqm7Y3ti2k3VMjSRLiQCLYBhG00Vcj9thDYgMZZdV1lDUp0x1aM9T0HxlWHDZ74nDtP4WD8h3esYJ1HrtfpD1A9mmie5nd2QQOvl9CbHIe5iXrlslxwaqh2lSNa4upfNjf+QLAEv9u6lo44EfKNZeeN+NXAt8sWYMAET8or5s6Sc1Sa5ev2WudX0vBgNo/GgNyqdHfKSVcsP/hffGiEO3vq8tLkPdMYvw1fVRxRZzh2qWitRqKr5O9PXr4xlbNRGBIzLytvm4DUY0D+umwIb6b7Mzsgxb5z8/3B6rwxhEH/RTMzPFvkQfPmcdYChqJ/ZUq7tZtVLsFm4hA8FyzK+jsPbTGNhCr0ACWsHOaiAbMkNhbA19ZN1+pACXvz6bA1XPkIc99d2Prg6UVTVknti0F8aQEAKEoja/nCaboQ/SgRBpZIutUczdrOtheciHyhgq9wZxgPdruxzferCewSF2QB4cHKAZjURCEv+NuIfJ1q7ycbP9Bm5zFP/iigssRNNu8a24I5D+SD5DQ7v4UUQwwKv2isXFDjb2Sh0u7YL9OxOReehTuoK7fACz7dbHVtlT8XPQg4ywGUFBxjVJ5pm+2CUDCo27nCM878d9+Hxq77cUTA0UfUBiIvw1wM5v3c2MBlMrkSF5Hd+xcazUqsI1iPUZnrJubVfxisueVwbWrRJEnpw7ltr5jwC1t2Ouq1wivmNLMHDw8S1nWod8fUwMLlZnI8bts3tjDhcMq/XvV/x26ykD3BK1EHhO+RsUtn/D0u32/ZPFWNR15rN4NX9BDQ+DsbWIVpCgTbjNaAPGD0ZtgwIG1/SJeezHOtVZ5BfO7/91PNOGJQqO7FtWQGn/cP2h1hflpcTxiBQOuY+m6pqNWauLSJnJE2sVvFSrHfWzMQCPhJAmZGVPSPmhYl0dq7/5tvIJ9JLuaXe+3ebq9IbXFWncunQ9YGzd4StcCFHPufffTQ5lt73OjURWEjUbB+Lo7xnicdzmHc9G0ifPXm2mBE/EK/XWOaMIj9+QO4v3a96V2McNlPhHOT2SX7hYFy8zVHHHoj4LaMvmXHzsO13ZSmDqpEk8DB2b9xveQjf0JpDZQZWkCTaQiHdR5hShOWyKYwfbMLsWSONH4D7k2x4PEQXPAMA6e1NskvrlBmjNDlHvCAgSh0W8VBfswFoZoWdyYjUH6FaixplVsIsRB8LUFDR/kACNoEDh+aW2/fNB0ZAFRb0EYppxrWeUwuqNWpKrgvkO5ylcDlmBtAOjf4vVIECDcv9Kcnzg1B9EuyJbrmGO3/yvVAd15HtgTgHT3jUiCEGx2KaNR0BeFXyaq2kyrIuOx5eupesq+MOVZ74G4BFY2iYeozDGj1/3HJ8A71FHgyPDrqK8S37cMbA/ArwaF2cFX/DUo82P/56+3O8RVQEKsBcinAAPrMCSArFKNdJXaHPgCzSnl7BVVSnYJvz8rT56JuUIXHWZEeGD9AeHQuCWSOxm1J8igSlB8vQLibi7StIkE5Wxnmv/LwyJkZ7m7L2fhBcZaOyrPWpYB2FWExA0tlmiwPZSRQDMTgU9j+/avQzV+fzreweBiYBvl9/M4g5INEgWitdzArpbotk13THofsYKdHqi6U75SyG8d7A3ay2z0wFt00ansTTkG2l3rwA/nZl0hSZto4PvMMAkEqQ7W+3ZI4fmDYhWEiD0C5yf3QP2ezQiiSVdSjYqJM+1HohF/R0v+FckRI8IYad+DQOH3cqrB54sg+t8bVHSl05uNLzcf+9BtTDbXZj4bJsZCpiijAw8VRP41JGmuQZo3R9a0UlC2kk2Nqd+NRwPovC/Bu3fJHIYTReXOZUzI8sTqQ3xr3dgaaBTJ0OHYl8V0X1ISMTJsl0Czp0TsC+VNzKOlZfhnmAx7IKHgnX0cMYgDGmdljF31t6MNNvO5m76WS7Ac45sG00IDqr3QiN6VWBFx5AQjV9ulnvthO4kJf+gEex0DuNdpphC6oRUHWPQOzW4zHcKntPB4R3MgC4sWaiV0VbNOry4T9yOjtcm9SMnWTHVm3ZgojsQC1iU8zsF6YXtYCcpmiPGTGH5CMaI5hXGv/LJJCIG7Z5EnFTbuSBAFDlIpQ9K6i1eHo8925Sp3SrJaufKjucCgNIboJEmnG9lN1ufkoxRoL4cSGFwTfW2MONpvXFDEqiI1/VkXfy/uQvcXYHUCP4ndVJKg6zG/XJQuXnRpXtDmkhmCQ0KX9k/FzoH6B7Dx/IdWhcOCegZYVd5+OL75h2d449qUjW3eLdqAebK/v73NxxikdMCL6u8wkI3k4rT2LXRNPjlA+gJJdHCJVSHmpvB8Zd008MYDzglMyHQFvBNYFLMZqi2YymRzQkku6lujAnJ26EKwSXACKJ3C5r7X4RYD+BFHbAQs2oTcZ6ulsNzMOvRi0CwPNuKXhNveEDnhXGfPUAe6/Ef7YJsHF1+WTXWR/3vjiISGrt0ahDNtgs52/quUwICmnD5ieIr3CdI3SWfFsUUObUiFQKhwSBPvQq+BnluXxq2mYE8XB0SmDWYy9R0Y0wsidxDYfJ1BUtYymyKYoJFcrXG7GO8K8+BVBA6InPWIkIB2BElbOyyjENvptVF4fEZP5RrfZ5tO3o8c98gEfi1Q02sh7GFEamRQnaPaDTmIF3TSu81XNBNEId71pEeaFTfT2AMLnw7Vl2o0Y0B7b4FDnm8woa7JQSeUiyHwaJPU+B87KZIW7lv3HzDqu3MlsB79MQ7rswKOlOQF8XJ2QjDuPr9p+QT0jwy0EwOjx1hXJrv3kQE8/Gs+OblgW8Er3454dlLO1WEu1yEgAneCo+A6lO2JU6kWnk3XJ1DhnzgYDWy4oVRYLYWkPjgx4kjfebPVRON/dKQxJQeUvDJTrCxR5a4yNL8cmU0QjnxUEiviM/J0p252+sm0rh/GD46ZhdFm4ghFF6v7LL/hpLAmgMOm6Pcf3Gc24WW5cCnizQihJNBJzVf3I6ropk7dfzg6zX+AaSV72UhwmRoh2J5O3U1uVCvLFq0U9/jjhyZOu0wvgb4f5WHxCXv1UOcs+lWKa9/EV7iiHljIre5KnwhnfHIOgUpDmUPepzZloGIc6+QlKCgRoPSDxvZcVjRsrHZy2QlzdoCtdhV4w2NrUqCLZSQJkvu17oV97i8sBqYzl0Kr6OyLKMvRM1noNlaP6PdMv4ZDZAV/aEmfH4MzCPwfQqtjzfH4iDj2g/IH8Fj7nONAXyDnSm8ivBPJwlFlpwXxUiUFvkyLNAVdXhwbS79oZr9+b2oOGT9dQVmtCSyZsq0HQp6sQpRfc+t1M72a4x4g0ufXzAxJgQao0kGYe2y2Nxvjvw5s0u1fNFsPQrGg9Q25eNoSwXGZWrtvAMsfttlNWZ/p2vMXAlM03wtVYlWQBtJr/8G4hAQzgkVDW4p3DcyHQoGqyHJ4M3exJI6OusSFrk7rbrkhRD65rGQqI3RayxGL+VIbaXssf+p6ddaLpyxNNvrGj+ktxJQ5UDIkllijv/NmSDcYGhLA6OiIdod3BRxj4659vtwJBpOIOmqOscFnA0TvVU9Z5XRtCec5DrV70ZH25dMPVUOxKU+SrhWd5zYrhom9jl9lBzltDKWFj4/3Z+Y3Q4L/78pCEnumCc6LO1F1nYawmnqQ1vbeoLoNo1ico6f7XFP/qffo8LsUr3p1ARbJmB91tchhzbKUIY2Zm/gEAOaAZPhYV0Yg1eLPvLREe1JdchoI/2Xq5096VxNfn+SfWiwpfdl1yQV88QPh/wAzClerbGIbdSuV+N9FF3D4bdwuZyuQFk2cE4agEN89ORv3BXyfIf7H5F6uKS5qDhRAeFMrCxLZqeLDkr464AahxZ4Dmu6wJOtSr1T+5RXhO1tO+mgTrnjRDSNTai+7jC62vj54cS8LTB36wRpO7igIya+j56QFMxiJYeJa+FA2U1beE45ND5EChJmiVWrGtrwxHXQ/h5mu5JExzWUG4q6YJlssAn9F4Cq6oa0kLVaqTRloYtvFPOYnpqvwFYeBg1KcmggJm9u6wDA7qNqFk9Btff3VAGBfmcHSb3RNvVdgLr4HCqOzTtvKfc9Zxa6R3jH5ey6BaEFCvdicOIRMk7fC4fDTdhIzLZU+OkHAKt830Jgi38l75lnN6pS2b3QXG+RUS9GaNI46i2Nuo5b7qozSJL8xAAls0UYbp3OO/F2Y7whHhMudl9UYXnU5X92GuTYwLFcYxmohWlPF2yXyp60OOO497K2T+EWcdmnnslt5URZIc5PBATe9do1CQ8v1sKN0vLVXlFnQyxPs4DyCTISyv8CT7iTWMtp3jkBZ15VOXQpxYzkl4UX0fG5VaoKvB5mgcCcBR37hzW+cRRMHcUVGIBMis1nv0PPXcZfR1fvNyqF9uLXh+RhZfYa4Ccl/xaSSYW2dlXwyIHUtK39yB8GKTTsNXdAkTsaQAbrLMieGguh2nNt2ZB18XSxjra6RpEiM5mXYqHIZIDG5FjHnZdeR2IOB9Wcw0XOWDaQdWQAC01AbpEfej4loWy2FRxZFbPN0g6DB4xtIdrua/WbWEAIARzLwvZWrNjxZqWoKrXVER8iRIFJhJaTo3Bn7jMuxwgqZ2PbYMiZJWZv6wi/JWgw/o3bMLCI+3buqKRv/Pm7l1NUbTFLKKcu+qjIqIzMthRrtAibCUYlT8GufNpKBcuPSZOX/mUuyU57W0qKpUjFZWd+VzcVNSEYGWINUD1PULnh7Bpb6qupMuSDrrqGU3NqDOKZ1jd5IkWUQJ1Cpvy2SUkX7HSJNUZbkJwiWlI7l0AYEuV+L5L6dzkG0cBRg1Ct8vj1gzLC7WjitCz2ZZauNrwdJtoWLAxSUHKDy0BeH3UQvNPwhlRfnaAVGa7llmG+BVYGsOwxM+V5nj2P507wnVhN6xtoVy7NoJgWCtczl7Y0LvK2NiwYevmBTjzFHpf/woQ8hg5SxlhDNSETwsZXDLKzdVowJZ7KMmZPubQwFOpfvZbiGoQs7xAlgT/BFJrLsfT6bVelSvpdyfSbYXF/ppz3Er4N1Y/6eIFTkHF+lxtDS5T93PufoEwgFz67bKPEwstYr5/RokJ1uNdN4/vw5TTe/bOGWVRs48e3S7atsG6FLPg4v7aBwLkB6XIAZWm7fh97amItE1fHtpI0vT2MrjldiQAtEgB5iz+BBFV3VN65BR+jvkYgrsNbniNA2Q90KSIZWNDQlbE/jAfHF3rwpSltltuNhBg9G2PZqPoRlQHzmv5XWnElqKKB/7miW5YPn8ZLdld78mKQiey/mlq6Hj54IhLBp1lgBrCRLcRA+UdXXwWQjpzBM60rWPdZEj9ezURNJPvXk4u8n0ikFiffy1RlVQWwVoll8PM2eRCoW2qyTstaKGV0gQ1T3qprbGm9NkomOPbuleOI+nD44bwHh+wNZ36Zz68XFzwr6It1nWuMtn3yN2HdK0hFTSBBMP4szyf7rXjty8gjTN3vq7Kdf2lWuAE3wi/dmxHHnJX74p1thqkXXIkgaChKVkxHFZuD7MUMKgjuQK+vLAc9fMPdY7xP70F3xwU8VdWotoDLF+4Ql4jKl/yJ3dLkCv3CtO/UqQmAT63yYvJkG9B1JDTHZo2Jgo81JzujIfRNg+n1t+hlQxBrqCtrtXUqxrH2xQ2ebJhUzUzlWlXFr1QY+9Om9VAuxSOHGn57+oxrUTFTZBOzStCxKWu1P2QqRYwDYSQZoGyQPtqpTKaxI+qq56LrPtigdkfjv1A45Fs9kfiVKv/IesE0zE9JpJGliB9jvZxQ+OWUG/1j5vJG8ghMPuWDkEzOnaz6fxuLUq5C8Qh3hhYWNM0FPfzS2BadWUYBirVQ0RHILeoSKVbnE6dBfh9bAQD3DgaCpNXicbIHKS3710sceyIOpSVbRDniyO5Bf3FtZwd031QsEidCYUW/9uuhK944QbwZGwSv9Flx88YRa8joP3GiwXDcs669Zr5Y4O22JX4LnWaQ/9fq5icHW/J1ZoZezHGtGgBrNFII+VQuvsaaw5uqn3pc4V8OIZQ4Z81kuPAnWtUzKQpUnJqPWNF8mls5qJd5GbQyLK6UXdak/PHAemXNbqDBMt/dg7c1EETVDJgqkshAQVcxcowmdVc7KxH45TJ4HuYoo8aa/WTWvBkpZDNEP+T+8sCL6PxNcKIFT+ozkWwLTIHhu2iz1pM+HENCZhd9OutMYl20Nzw70gWrPs5YZxcxu4SfaTm7bpc4AstzHjlO2Jcntb/2kV63A/eb0V3BXRoKLiK6WIABhXezHzmjhsobFTeaAXtwwv+QoIlVwsG1YQzsYc50CAg+1LcxRyoDX5VEOVUdQFNeBq/hTxlAF/PCdvMVqW5CCOmJZEZmMNK/2dnOBxcieS/vXtwkgNu17JuJwqlHwRo66oT6+vP4OVEq/QpXPe/YJm9Gnmk83OnPh+LDZh5pJmYgp/0sS/fjBuk9lLMeA36LvDcTo7CvQOztLc9HHUWnIzJkfQu0jtkCZhuGFV338Mxjmcu0ZJJ+LFi9hJyx2KGoNrphEVkxsAJgUS6Kkjz/KIQGMmBDniLXD5IkZKF5z1Dl197XlujhBeJbjzpJVaW7hBg6WuN/ZzjDwSj/2YwZCqlK+rb/Sw7YI91KhhhTioI7vBgL/ybxXggmqhKkgv99mEJIcdVLLYfO09cUZI+6Apb6R3VTt3hfXOvq8zD+WH0MgRzvEAMOh/Zk7j9d05wulgHKAZS8xO1AwAVd9Bq0Xr2vq8qQBhHIz9mJn4wDEw0E0n69Siwc1WQxAWczY2MoQc5Kmz1ZW2N/A6MEEu+NF9WI8ORaKpIJ/2LWEvkiE+n69dFiI+wC6rGEMa3wL+ZJQBLhrHnF1SkxiPq82oSVmO2W5kO60cRsg7dQHyG8jl7uNQzc9hW9NuOB5PNnf0DnxaPFjTNr07VqBT3p6KnRV64aMQKDmvO/itc0qq4toR95CKvX6fXhLypM5b9l8r8GSPqGaEC0NUpQ6CjqGBsAL4l4YERSqiSGv+1rlQUrZ6DhpcAh2TXbmqABAI/DuTkx/3T4sIRxHmCdyqbhwypSqJUO1FMzwBcnQhoRqJqoAXsjNfbufn5phVU71vWpVgHr8/rca449pzVD5sPoGLlfZz4vp09lSwI2T38ItHGnr+RrXib/3xtpdQ/RchVMn+o023P91a2OhFM9skyEZdoqg/2g8S+AsefWMEYzSltGVR72p0GuTdbaTk1no3VrkxDs+EJ8sTqaV9nVowjWK3vCqaCmMUnnMobd/Yak2RvVKbIlM5kLkUwMhAgsUQJ/NoCTL+F7Hkl+gW9KLoY3IXjdZUgcWi2J4h6gEKuRpHDvqeTgdKqtfYT/zLYGl0EY76GaPrenxMeiJ8Q5S+KwEORGeBAlLNcBOBE6ZzoFOsGSZ3XRmz8FJ1VnZp1+BMcnpIR0L6IW05EqdW8K6wArad13bVa3Y2XHD1idVuIaQq8zoONLvxl1rJKSQNEorkEiSUcpoIKpKLPxnQBjUhKgzghbkWMVJRL2dVrNPRqDw1tVlr7S8jAE592y4STO8XZhG67iStJqub11ibUhoRPxHEG1V4OhisI6YGleJCZipkEPf8wYR5RO2/+4tagEA3VD6eXi2mRwvwA47oACGO7DaHATWCj/8iNyRlrcLR1D1m35uNRifCvprAEX0A9Gzcjzof+4wEy5wSyZdyRyno6zNzgeAn78DY6QDiqOpT3CHbPZFvv1u9lW7vgH+1IONQjO3cn6A0ucBulItojVho1H0QulEGFiFDOqmnav0UZ9lhfwuTh10DnxeYNWW78cwgqfyvPgzPtVqK7xrwCXm5cDjcBehA73R+1lXq3DPhlgeQVfVOYBTMPHvFUJ4luoxxkossiES7e60Lm4wDPpGq78z4UC/hjPQmM9OnNShQ6oHMhIe25ZFhi2Rps1Azw0xvzZ+HBDOp+wtXqAqEtGGowLJgRP6zJ3pKmGlcgLnnSDbMvB2h4KOABIg55jUnPJPrjBdtQkMGXBgjLLxWZnn8xxLeR55GNkzwXGHRIcdcZV/9riNd90W+48irb0rsJHw3qZSlgpXiQZHHxtqHSWo45jcg+1TAI8TvsY3xzxtcXzh3OXRtlcnX1IM3orYev2mmAGRUTFaWE5wSlOyZS4I8f9NJB8QZtJ6CTxyACcyMFD+h35D6csP+j9uFAH4fI/2OYRpw4IJu8EIZwKmPInMX2GLHvIXa6Xc2wd3Gea3lW+Db+ab3RHvLE6bixF5SpCqvaSRFRMG14vJHEIX+t5c/dRoqYtwLLont5/JC9NvQk7OdrAPHGHpOh3dtdjrfDB0bPz5Fn9W7M7t/7wJ+ILvH+0snhQVZebaGl751buCzHYB+13sc5D7zfQjSTOffWuCS7sSPBBJHeR/qY/DI64J6YoqNBvfvxhJoKmTMQfnihjNFGAwAp/JF020i9w4uYu/ZQxr8QyUDC0aJzddj/X0hoT4Jq+0mjnhwRwzm2g/bu6UqYbn5JLDOcCIdoHI1HVN8ogQAQkGBHSeponDfsv8G+TNZvJBxD7Nf9hkCTstS4Tzvny+9yVvXpXcaEbGbF5vwnmYKzuEbEbw1l+kjfj/YvCknq9b2uf9icQSMIe/YTEBjblKD3+AQ95mp0KdZJ7eIElpe5uw+ZOK9z/9bD4vC/dixWoBtpVVKdtxt7g1jbO3YJCd4iSizl34dpIFNgm4SXaVUb8pWjpE3bMhw0NItNflpUht+Dk6pjC6yqmYMKwvwh/r20aq7uryv4vhboxiw06sT6+T3QVTWDeMWys9nVZKxGl2epGdbon6E4KUpoPBOUjaReZpeNLr7yVDHD9vNkSWLtYWd8Hm5fH9NvLC2Pz1SQ+ryxYwUcP8SwcBn2C6GSajppSwbthmfdIo+Wzy8ho+ouzAwdlENwo6kGPOZwAl3hVEgtRQLn82sADlVWHbBKz6++j3WMJY/nLoHO51KHvSahMoP9JIHMSUNFAYKMZtBhCY4+gB+4PX2+JVRJJBXRb6+Hmp2n8qELioUdBoCSa7GH4rOZ1mtjebX9IH3gBTGq4GCPykRDayaFYbv+sEm
