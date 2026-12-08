---
title: "using-pipelines-as-code-to-enable-aws-auto-scaling-group-metrics"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/using-pipelines-as-code-to-enable-aws-auto-scaling-group-metrics.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

In the UI, we can enable AWS Auto Scaling Group \(ASG\) Metrics by clicking on individual clusters within an Application, scrolling down in the slide out to the Advanced Settings sub menu and opening the "Edit Advanced Settings" dialog. When clicking inside the "Enabled Metrics" field, we are presented with a number of metrics that correlate to the metrics in the AWS ASG Monitoring console:

Details on what the metrics report can be found in the [AWS EC2 Auto Scaling Metrics Documentation.](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-cloudwatch-monitoring.md#available-cloudwatch-metrics) This process needs to be done for every ASG created as part of an Application so is not scalable where ASG's are being recreated frequently and the metrics are required for operational reasons. This can, however, be achieved by enabling the metrics in a dinghyfile.

### PrerequisitesDirect link to heading(prerequisites)
- Dinghy setup per the [Using Dinghy documentation](https://docs.armory.io/continuous-deployment/spinnaker-user-guides/using-dinghy/)\* Application clusters being defined and deployed as part of a pipeline

### InstructionsDirect link to heading(instructions)

Under the cluster definition, locate or insert the `enabledMetrics` key:

```
   "stages": [
    {
     "clusters": [
      {

       },
       "cloudProvider": "aws",
       "cooldown": 10,
       "copySourceCustomBlockDeviceMappings": false,
       "delayBeforeDisableSec": 0,
       "delayBeforeScaleDownSec": "0",
       "ebsOptimized": true,
       "enabledMetrics": [],
```      ​
* Insert the metrics required as a ***comma separated list*** into the ```enabledMetrics``` field. The metric names to insert here are mirrored in the UI i.e. ```GroupMaxSize```, ```GroupMinSize``` etc.
```
| [Previous Using Openshift with Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/using-openshift-with-spinnaker.md) | [Next Using S3 as a Backend for Front50 \(Settings, Suggestions, and Considerations\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/using-s3-as-a-backend-for-front50-settings-suggestions-and-considerations.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.