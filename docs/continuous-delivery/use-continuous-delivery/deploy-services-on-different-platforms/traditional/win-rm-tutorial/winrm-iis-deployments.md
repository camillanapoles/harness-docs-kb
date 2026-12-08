---
title: "winrm-iis-deployments"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-iis-deployments.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- The IIS artifact types that Harness supports
- How to create a WinRM service for an IIS application package
- How to prepare the Windows host and define the infrastructure
- How to select the execution strategy and artifact type
- How to use and customize the IIS command script templates

## Before you beginDirect link to heading(before-you-begin)
- Install IIS and enable WinRM on the target Windows host. The section shows the commands.
- Package your IIS application as a `.zip` file in a supported artifact source.
- Review [WinRM services](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-services.md) and [WinRM infrastructure](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-infrastructure.md) for the general walkthroughs.

## IIS artifact typesDirect link to heading(iis-artifact-types)

The **Artifact Type** dropdown in the execution strategy screen offers four options. Three are IIS-specific, and the fourth is a generic option:
- **IIS Application**: Deploys an application under an existing IIS Website. This is the most common option for deploying ASP.NET web apps to an existing Default Web Site or custom site. Harness creates or updates the application pool and maps the application to the specified physical path.
- **IIS Virtual Directory**: Deploys content to a virtual directory within an IIS Website. Use this to serve static content or a sub-application from a specific URL path without creating a separate application pool.
- **IIS Website**: Deploys a standalone IIS Website with its own bindings and application pool. Choose this to set up a new site from scratch instead of adding to an existing one.
- **Other**: A generic deployment type with no IIS-specific automation. Use this to deploy non-IIS artifacts or to take full control of the deployment scripts.

## Create the WinRM serviceDirect link to heading(create-the-winrm-service)

Before you set up the execution strategy, set up a WinRM service with your IIS deployment artifact. Go to [WinRM services](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-services.md) for the general service walkthrough.

To create the WinRM service:
1. In the pipeline stage, under **Service**, select **New Service**.
2. Enter a name for the service \(for example, **winrm-service**\).
3. For **Deployment Type**, select **WinRM**.
4. Under **Artifacts**, click **\+ Add Artifact Source** to set up the connector and artifact details for your IIS app package \(`.zip` file\). You can use Harness Artifact Registry \(Generic format\), Artifactory, S3, Nexus, Jenkins, or a Custom artifact source.
5. Under **Config Files**, optionally add config files, such as `web.config`, to deploy with the artifact. If your `web.config` is already inside the artifact `.zip`, skip this step.
6. Under **Variables**, define the service-level variables that your deployment scripts need.
7. Click **Save**.

**Quick test artifact**

To test the pipeline without building a full app, create a minimal static HTML site. Create an `index.html` file with a simple heading. Add a `web.config` file that sets `index.html` as the default document. Zip both files and upload the `.zip` to your artifact registry, for example Harness Artifact Registry with **Generic** format. IIS serves this as a working website.

Service YAML example

This YAML shows a WinRM service definition using Harness Artifact Registry with a Generic format artifact. Replace the values with your own registry and artifact details.

Field

Description

`serviceDefinition.type`

Must be `WinRm` for WinRM deployments.

`sources[].type`

`Har` for Harness Artifact Registry. Other supported values: `ArtifactoryRegistry`, `AmazonS3`, `Nexus3Registry`, `Jenkins`, `CustomArtifact`.

`registryRef`

Reference to your Harness Artifact Registry.

`type`

Repository format within the registry. Use `generic` for `.zip` artifacts.

`artifact`

The artifact name as uploaded to the registry.

`version`

The artifact version string.

`fileName`

The file name of the artifact in the registry.

`primaryArtifactRef`

Set to `<+input>` to select the artifact source at pipeline runtime.

## Configure the infrastructureDirect link to heading(configure-the-infrastructure)

Set up the environment and infrastructure definition to target your Windows hosts. Go to [WinRM infrastructure](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-infrastructure.md) for a detailed walkthrough of each infrastructure type: Physical Data Center \(PDC\), Azure, and AWS.

Before you set up the infrastructure in Harness, make sure the target Windows host has IIS installed and WinRM enabled. Run the commands below on the host as Administrator.

This WinRM setup enables unencrypted traffic and Basic authentication, which transmit credentials in plaintext. Use this setup for testing and development only. For production environments, configure WinRM over HTTPS \(port 5986\) with SSL enabled and avoid `AllowUnencrypted` and Basic auth.

If the host is an AWS EC2 instance, add an inbound rule to the security group. The rule must allow TCP port **5985** from the IP address or subnet of the delegate.

For the PDC infrastructure type, select **Specify hosts**. Enter the public IP of your Windows Server. If the delegate is in the same network, you can enter the private IP instead. For **Specify Credentials**, create a new WinRM credential with these settings:

Value

**Auth Scheme**

NTLM

**Domain**

The machine name of the Windows host \(for local accounts\) or your Active Directory domain

**Username**

`Administrator` \(or a user with admin privileges\)

**Password**

Create a secret with the host's admin password

**Use SSL**

Unchecked for HTTP \(port 5985\), checked for HTTPS \(port 5986\)

**WinRM Port**

`5985` \(HTTP\) or `5986` \(HTTPS\)

Click **Save and Continue**. On the verification screen, enter the host IP and click **Test Connection**. After verification, click **Preview Hosts** to confirm that the host resolves correctly.

Infrastructure definition YAML example

This YAML shows a PDC infrastructure definition for an IIS WinRM deployment. Replace the values with your own host IP and credential reference.

`deploymentType`

Must be `WinRm`.

Infrastructure type. `Pdc` for Physical Data Center.

`credentialsRef`

Reference to the WinRM credential secret you created.

`hosts`

List of target host IPs or hostnames.

`hostFilter.type`

Set to `All` to deploy to all specified hosts.

`allowSimultaneousDeployments`

Set to `true` if you want multiple pipelines to deploy to this infrastructure concurrently.

## Select the execution strategy and artifact typeDirect link to heading(select-the-execution-strategy-and-artifact-type)

Use the execution strategy screen to set the IIS-specific deployment behavior.
1. In **Execution Strategies**, select **Rolling**, **Canary**, or **Basic** depending on your rollout needs.
2. In the **Artifact Type** dropdown, select the IIS deployment type that matches your use case \(**IIS Application**, **IIS Virtual Directory**, **IIS Website**, or **Other**\).
3. For **Instances**, set the instance count or percentage. With Rolling deployments, this sets how many hosts Harness updates at the same time.
4. Click **Use Strategy**. Harness adds the **Deploy** step to your execution with the appropriate IIS PowerShell command template.

## IIS command script templatesDirect link to heading(iis-command-script-templates)

When you select an IIS artifact type, Harness fills the Deploy step with a built-in PowerShell command template. For example, **IIS Application** loads the **Default IIS Application PowerShell** template \(referenced as `account.Default_IIS_Application_PowerShell`\). This template downloads the artifact, configures the IIS application pool, and deploys the application to the target directory.

To view and customize the template variables, click the **Deploy** step and select the **Inputs** tab. The table below describes each input variable:

Variable

Default Value

`ReleaseNo`

Version identifier for the release. Used to organize deployment directories.

`0.1`

`AppPoolName`

Name of the IIS Application Pool. Harness creates the pool if it does not exist, or updates it if it does.

`DefaultAppPool`

`AppPoolDotNetVersion`

The .NET CLR version assigned to the application pool \(for example, `v4.0` or `v2.0`\). Set to an empty string for "No Managed Code".

`v4.0`

`DownloadDirectory`

Local path on the target host where the artifact is downloaded before extraction.

`$env:TEMP`

`AppPhysicalDirectory`

Base path for the application's physical directory on the target host.

`$env:SYSTEMDRIVE`

`DestinationDirectory`

Final directory where the application files are deployed. Supports Harness expressions for dynamic paths.

`%USERPROFILE%\<+service.name>\<+env.name>`

You can replace any of these values with fixed strings or [Harness expressions](../../../../../harness-platform/use-harness-platform/variables-and-expressions/harness-variables.md). After you make changes, click **Apply Changes** to save the updated configuration.

Use Harness expressions such as `<+service.name>` and `<+env.name>` in directory paths. They keep deployments organized across services and environments without hardcoded values.

Pipeline YAML example \(Rolling IIS Application\)

This YAML shows a complete pipeline for a Rolling IIS Application deployment with WinRM. It includes both the deploy and rollback step groups. Replace the values with your own project, service, environment, and infrastructure references.

Note the following in this pipeline YAML:
- `templateRef: account.Default_IIS_Application_PowerShell`: References the built-in IIS Application template at the account level. Harness provides this template out of the box.
- **Rolling strategy**: The outer step group repeats over `<+stage.output.hosts>` with `maxConcurrency: 1` and `partitionSize: 1`, so it deploys to one host at a time.
- **Rollback steps**: These mirror the deploy steps, so a failed deployment rolls back with the same IIS template.
- **Environment variables**: These map to the IIS command script template inputs in the preceding table.

## IIS Virtual Directory and IIS Website templatesDirect link to heading(iis-virtual-directory-and-iis-website-templates)

The **IIS Virtual Directory** and **IIS Website** artifact types follow the same pattern as IIS Application. Each uses a PowerShell template for its own IIS resource type.

**IIS Virtual Directory** creates or updates a virtual directory under an existing IIS Website. Its template variables are similar to IIS Application. They cover the virtual directory path and physical path mapping instead of application pool settings.

**IIS Website** provisions a complete IIS Website with its own site bindings \(protocol, port, hostname\) and a dedicated application pool. Its template variables add fields for the site bindings, next to the standard directory and application pool parameters.

Select the artifact type that matches your deployment target. Then review the template inputs to confirm that they match your IIS configuration.

## Next stepsDirect link to heading(next-steps)
- : Run the deployment and verify the result.
- [WinRM session reuse](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-session-reuse.md): Reuse sessions across command steps to reduce connection time.
- [SSH and WinRM troubleshooting](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-winrm-troubleshooting.md): Resolve common deployment errors.

| [Previous WinRM deployment](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-deployment.md) | [Next WinRM session reuse](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-session-reuse.md) |

Last updated 20 hours ago

Was this helpful?
```
service:
 name: winrm-service
 identifier: winrmservice
 serviceDefinition:
  type: WinRm
  spec:
   artifacts:
    primary:
     primaryArtifactRef: <+input>
     sources:
      - identifier: winrm
       type: Har
       spec:
        registryRef: YOUR_REGISTRY
        type: generic
        spec:
         artifact: iis-hello-app
         version: "1.0"
         fileName: iis-hello-app.zip
 gitOpsEnabled: false
```
```bash
Install-WindowsFeature -name Web-Server -IncludeManagementTools
Install-WindowsFeature -name Web-Asp-Net45
winrm quickconfig -q
winrm set winrm/config/service '@{AllowUnencrypted="true"}'
winrm set winrm/config/service/auth '@{Basic="true"}'
winrm set winrm/config/winrs '@{MaxMemoryPerShellMB="1024"}'
```
```
infrastructureDefinition:
 name: winrm
 identifier: winrm
 orgIdentifier: default
 projectIdentifier: YOUR_PROJECT
 environmentRef: YOUR_ENVIRONMENT
 deploymentType: WinRm
 type: Pdc
 spec:
  credentialsRef: YOUR_WINRM_CREDENTIAL
  hostFilter:
   type: All
   spec: {}
  hosts:
   - YOUR_HOST_IP
 allowSimultaneousDeployments: false
```
```php
pipeline:
 name: iis-winrm
 identifier: iiswinrm
 projectIdentifier: YOUR_PROJECT
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: deploy-iis
    identifier: deploy_iis
    description: ""
    type: Deployment
    spec:
     deploymentType: WinRm
     service:
      serviceRef: YOUR_SERVICE
      serviceInputs:
       serviceDefinition:
        type: WinRm
        spec:
         artifacts:
          primary:
           primaryArtifactRef: <+input>
           sources: <+input>
     environment:
      environmentRef: YOUR_ENVIRONMENT
      deployToAll: false
      infrastructureDefinitions:
       - identifier: YOUR_INFRASTRUCTURE
     execution:
      steps:
       - stepGroup:
         name: Phase
         identifier: Phase
         strategy:
          repeat:
           items: <+stage.output.hosts>
           maxConcurrency: 1
           partitionSize: 1
           unit: Count
         steps:
          - stepGroup:
            name: Phase Group
            identifier: phase_group
            strategy:
             repeat:
              items: <+repeat.partition>
            steps:
             - step:
               name: Deploy
               identifier: Deploy
               timeout: 10m
               template:
                templateRef: account.Default_IIS_Application_PowerShell
                templateInputs:
                 type: Command
                 spec:
                  environmentVariables:
                   - name: ReleaseNo
                    type: String
                    value: "0.1"
                   - name: AppPoolName
                    type: String
                    value: DefaultAppPool
                   - name: AppPoolDotNetVersion
                    type: String
                    value: v4.0
                   - name: DownloadDirectory
                    type: String
                    value: $env:TEMP
                   - name: AppPhysicalDirectory
                    type: String
                    value: $env:SYSTEMDRIVE
                   - name: DestinationDirectory
                    type: String
                    value: "%USERPROFILE%\\<+service.name>\\<+env.name>"
      rollbackSteps:
       - stepGroup:
         name: Phase
         identifier: Phase
         strategy:
          repeat:
           items: <+stage.output.hosts>
           maxConcurrency: 1
           partitionSize: 1
           unit: Count
         steps:
          - stepGroup:
            name: Phase Group Rollback
            identifier: phase_group
            strategy:
             repeat:
              items: <+repeat.partition>
            steps:
             - step:
               name: Rollback
               identifier: Deploy
               timeout: 10m
               template:
                templateRef: account.Default_IIS_Application_PowerShell
                templateInputs:
                 type: Command
                 spec:
                  environmentVariables:
                   - name: ReleaseNo
                    type: String
                    value: "0.1"
                   - name: AppPoolName
                    type: String
                    value: DefaultAppPool
                   - name: AppPoolDotNetVersion
                    type: String
                    value: v4.0
                   - name: DownloadDirectory
                    type: String
                    value: $env:TEMP
                   - name: AppPhysicalDirectory
                    type: String
                    value: $env:SYSTEMDRIVE
                   - name: DestinationDirectory
                    type: String
                    value: "%USERPROFILE%\\<+service.name>\\<+env.name>"
    tags: {}
    failureStrategies:
     - onFailure:
       errors:
        - AllErrors
       action:
        type: StageRollback
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness has built-in support for deploying to Microsoft Internet Information Services \(IIS\) through WinRM. The IIS artifact types add host preparation and IIS-specific PowerShell templates to the generic [WinRM deployment](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-deployment.md) flow. When you configure an execution strategy, the **Artifact Type** dropdown lets you select an IIS deployment type. Each type has a pre-built PowerShell command template. The template manages the application pool, sets up directories, and deploys the artifact on the target Windows host.