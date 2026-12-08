---
title: "winrm-deployment"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-deployment.md
depth: 5
in_degree: 4
out_degree: 10
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to select the Basic execution strategy for a WinRM deployment
- How the Shell Script step and the Command step differ
- How to run the pipeline and review the deployment
- How to rerun only failed hosts
- Which expressions reference hosts in steps

## Before you beginDirect link to heading(before-you-begin)
- Add a WinRM service. Go to [WinRM services](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-services.md).
- Define the target hosts. Go to [WinRM infrastructure](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-infrastructure.md).

## Use a Basic deployment for WinRM executionDirect link to heading(use-a-basic-deployment-for-winrm-execution)

In **Execution Strategies**, you select a deployment strategy and run your pipeline.

To use the Basic deployment strategy:
1. In **Execution Strategies**, select **Basic**.
2. For **Package type**, select **todolist.zip** and keep the defaults for the other selections.
3. Click **Use Strategy**. Harness adds the **Deploy** step for execution.
4. In the **Deploy** step that Harness adds to your pipeline, click **Deploy**.

## Shell Script step and Command stepDirect link to heading(shell-script-step-and-command-step)

Harness offers two step types for running commands in a WinRM deployment stage. They target hosts differently.
- **Shell Script step**: A Utilities step that is not specific to any deployment type. In **Execution Target**, you choose **On Delegate** or **Target Host**. If you select **Target Host** for a PowerShell script, you must also select a **WinRM Credential** for the session. Go to for the full **Execution Target** settings.
- **Command step**: A deployment step for SSH, WinRM, and deployment template stages. For SSH and WinRM stages, Harness adds a Command step automatically when you select an execution strategy. Harness sets the looping strategy of this step to **Repeat**, so the step runs on every host in `<+stage.output.hosts>`. The step spec uses `onDelegate: false`, so the step runs on the resolved target hosts instead of the delegate.

Go to [Command step](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/download-and-copy-artifacts-using-the-command-step.md) to configure command types and looping strategy, including single-host and multi-host examples using `repeat: items: <+stage.output.hosts>`.

## Run the pipeline to deploy and reviewDirect link to heading(run-the-pipeline-to-deploy-and-review)

After you select the execution strategy, you can run the pipeline.

To run the pipeline:
1. Click **Run** to run the pipeline.
2. In **Run Pipeline**, for **Artifact Path**, click the down-drop arrow. Harness displays a list of available artifact packages.
3. Select the artifact file. For a generic deployment, select **todolist.zip**. For an Internet Information Services \(IIS\) deployment, select your IIS application `.zip` file.
4. Click **Run Pipeline**. Harness runs the pipeline, and the **Console View** shows the tasks that each step runs.

For IIS deployments, the Deploy step runs the IIS PowerShell template. The template downloads the artifact, creates or updates the application pool, and extracts the files to the destination directory. It then configures the IIS Application, Virtual Directory, or Website, depending on the artifact type you selected. To verify the deployment, open the IIS site URL in a browser on the target host.

You have completed the steps for running a pipeline using WinRM.

## Selective rerun and skipping hosts with the same artifactDirect link to heading(selective-rerun-and-skipping-hosts-with-the-same-artifact)

You can do a **selective rerun** for traditional deployments. Selective rerun gives you the following:
- **Efficient reruns**: Redeploy only on failed hosts instead of all hosts.
- **Expressions for failed hosts**: Retrieve failed hosts dynamically for debugging and retry logic.

Go to [Selective rerun and skipping hosts with the same artifact](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-ng/ssh-selective-rerun.md) to configure selective reruns.

## Reference hosts in steps using expressionsDirect link to heading(reference-hosts-in-steps-using-expressions)

Use the following [instance expressions](../../../../../harness-platform/use-harness-platform/variables-and-expressions/harness-variables.md) to reference your hosts:

**Microsoft Azure or Physical Data Center \(PDC\)**
- `<+instance.hostName>`
- `<+instance.host.hostName>`
- `<+instance.name>`

**Microsoft Azure and AWS**
- `<+instance.host.privateIp>`
- `<+instance.host.publicIp>`
- **For AWS with WinRM deployments**: Hostname-based expressions like `<+instance.hostName>` and `<+instance.host.hostName>` are **not supported**. Use `<+instance.host.privateIp>` or `<+instance.host.publicIp>` instead.
- **For Azure with WinRM deployments**: Hostname-based expressions work if the hostname is available from the VM metadata.
- `instance.name` has the same value as `instance.hostName`. Both are available for backward compatibility.

## Next stepsDirect link to heading(next-steps)
- [IIS deployments with WinRM](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-iis-deployments.md): Deploy IIS applications, virtual directories, and websites.
- [WinRM session reuse](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-session-reuse.md): Reuse sessions across command steps to reduce connection time.
- [SSH and WinRM troubleshooting](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/ssh-winrm-troubleshooting.md): Resolve common deployment errors.
- [WinRM deployment best practices for endpoint detection and response \(EDR\) and antivirus](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/winrm-edr-antivirus-best-practices.md): Tune endpoint protection without disabling it.

| [Previous Dynamic provisioning for WinRM](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-dynamic-provisioning.md) | [Next IIS deployments with WinRM](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/traditional/win-rm-tutorial/winrm-iis-deployments.md) |

Last updated 20 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Execution** tab of a WinRM stage defines how Harness deploys your artifact to the Windows hosts. This topic explains how to select an execution strategy and which steps run your commands. It also shows how to run the pipeline and how to reference hosts in your steps.