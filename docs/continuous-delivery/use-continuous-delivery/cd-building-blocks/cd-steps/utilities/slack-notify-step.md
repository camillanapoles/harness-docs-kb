---
title: "slack-notify-step"
path: /continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/slack-notify-step.md
depth: 5
in_degree: 1
out_degree: 4
images_b64: 1
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to add the Slack Notify step inside a container-based step group in a CD or custom stage
- How to configure the step to send messages to a Slack channel or thread using a Slack secret key
- How to send custom text messages or Slack Block Kit payloads from a pipeline execution

## Before you beginDirect link to heading(before-you-begin)

Before you begin, make sure you have the following:
- A Kubernetes cluster for the container-based step group that contains the Slack Notify step.
- A Slack secret key that you can create or select in the step.

## Step-by-step guideDirect link to heading(step-by-step-guide)

The step-by-step guide is available in the following tabs:

**Setting up a Slack Notify step**

Follow these steps to set up a Slack Notify step:
1. **Create Pipeline**
  - Select **Create Pipeline** and enter your pipeline name.
2. **Add Stage**
  - Select **Add Stage**. You can select any stage as this step is available across stages.
3. **Navigate to Execution Tab**
  - Within the stage, go to the **Execution** tab.
4. **Add a Step Group**
  - Add a step group.
  - Enable **Container Based Execution** by setting it to `true`.
  - Select a **Kubernetes Cluster**.
  - Save the step group.
5. **Add Slack Notify Step**
  - Within the step group, add a step.
  - Select **Slack Notify** under **Miscellaneous**.
6. **Configure Slack Notify Step**
  - Select the **Channel** checkbox or the **Email** checkbox.
  - For sending notifications to a channel, provide the channel details where you want your message to be published.
  - For sending notifications to an email address, provide the email details where you want your message to be published.
  - Optionally, send a custom text message or a Slack block.
  - Under **Slack Secret Key**, create or select your Slack secret key.
  - Optionally, specify the thread in which you want the notification to be received.
7. **Save and Run**
  - Save your pipeline configuration and run the pipeline.

The Slack Notify step **can be added in any stage**, but it is **only available within a step group**.

## Supported recipients and messagesDirect link to heading(supported-recipients-and-messages)

The Slack Notify step supports the following recipient and message types.

### Types of recipients supportedDirect link to heading(types-of-recipients-supported)

The following types of recipients are supported:
- **Email**: The email address associated with the Slack account. This can be used to send notifications to a specific recipient.
- **Channel**: The channel where the notification is to be sent. Provide the **channel-id** of the channel.

### Types of messages supportedDirect link to heading(types-of-messages-supported)

The following types of messages are supported:
- **Message**: A plain text format. This can be a fixed value, runtime input, or an expression.
- **Block**: You can send Slack Block notifications. Ensure that the block is enclosed in an array. For more information on Slack Blocks, go to the [Slack documentation](https://docs.slack.dev/reference/block-kit/blocks/#header).

Sample block message

This block sends the notification "This is a Header block" in heading 1 format to the recipient.

## Send notifications to a specific thread in a channelDirect link to heading(sending-notifications-to-a-specific-thread-in-a-channel)

To send notifications to a specific **thread**, provide the `thread_ts` details under Thread. For more information on how to get `thread_ts` details, see the [Slack documentation](https://docs.slack.dev/reference/methods/conversations.replies/).

**YAML example**

The following example shows the Slack Notify step in a stage.

Sample YAML describing the Slack Notify step

Upon a successful pipeline run, the message configured in the Slack Notify step is sent to the designated Slack channel or recipient.

![][img-1]

Execution

## Slack Notify step sampleDirect link to heading(slack-notify-step-sample)

Go to the [Harness Community Repository](https://github.com/harness-community/harnesscd-example-apps/tree/master/cd-features/slack-notify-step) for an example of how to use the Slack Notify step in Harness.

This repository provides a ready-to-use sample application and the necessary configuration files to help you get started quickly.

## Next stepsDirect link to heading(next-steps)
- [Notify users of pipeline events](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/notify-users-of-pipeline-events.md)
- [CD best practices](../../../../../continuous-delivery/troubleshooting-and-resources/cd-best-practices.md)

| [Previous Email step](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/email-step.md) | [Next Wait step](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/wait-step.md) |

Last updated 4 days ago

Was this helpful?
```
[{
  "type": "header",
  "text": {
    "type": "plain_text",
    "text": "This is a Header block"
    }
}]
```
```
stages:
  - stage:
    name: slack-step
    identifier: slack-step
    description: ""
    type: Custom
    spec:
     execution:
      steps:
       - stepGroup:
         name: container
         identifier: container
         steps:
          - step:
            type: SlackNotify
            name: SlackNotify_1
            identifier: SlackNotify_1
            spec:
             channel: CHANNEL_ID
             messageContent: <+input>
             token: SLACK_TOKEN
             threadTs: THREAD_ID
         stepGroupInfra:
          type: KubernetesDirect
          spec:
           connectorRef: KUBERNETES_DELEGATE
           namespace: NAMESPACE
      rollbackSteps: []
     serviceDependencies: []
    tags: {}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes the settings for the Slack Notify step available in Continuous Delivery \(CD\) and custom stages.

The Slack Notify step lets you send notifications to a Slack channel or Slack thread during a pipeline execution.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
