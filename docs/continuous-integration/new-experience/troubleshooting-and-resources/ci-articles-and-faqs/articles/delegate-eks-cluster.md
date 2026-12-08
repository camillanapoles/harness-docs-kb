---
title: "delegate-eks-cluster"
path: /continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/delegate-eks-cluster.md
depth: 5
in_degree: 4
out_degree: 3
images_b64: 0
---
## ConditionsDirect link to heading(conditions)
- Module: Harness CI
- Environment:
 - Infrastructure: Kubernetes
 - OS: Linux
- Delegate location: EKS cluster
- AWS connector configuration: Uses IRSA

## ProblemDirect link to heading(problem)

The pipeline can pull images from private ECR repositories, but when you try to push an application image with the **Build and Push to ECR** step, you get the following error:

```bash
+ /kaniko/executor --dockerfile=/harness/docker/Dockerfile --context=dir:///harness/ \
--destination=<aws-account-id>.dkr.ecr.sa-east-1.amazonaws.com/hermod:latest --snapshotMode=redo \
--digest-file=/kaniko/digest-file
error checking push permissions -- make sure you entered the correct tag name, \
and that you are authenticated correctly, and try again: \
checking push permission for "<aws-account-id>.dkr.ecr.sa-east-1.amazonaws.com/hermod:latest": \
Post "https://<aws-account-id>.dkr.ecr.sa-east-1.amazonaws.com/v2/hermod/blobs/uploads/": EOF
exit status 1
```
## SolutionDirect link to heading(solution)
1. Configure the . For example:
2. Before your **Build and Push to ECR** step, add a [Run step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) that runs the following command:

| [Previous CI step logs don't load in real time](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/ci-step-logs-real-time-load.md) | [Next Gradle build and daemon issues](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/ci-articles-and-faqs/articles/gradle-daemon.md) |

Last updated 1 month ago

Was this helpful?
```
infrastructure:
 type: KubernetesDirect
 spec:
  connectorRef: test-connector
  namespace: harness-delegate-ng
  serviceAccountName: **harness-delegate-sa**
  automountServiceAccountToken: true
  nodeSelector: {}
  os: Linux
```
```bash
aws ecr get-login-password --region <aws_region> | docker login --username AWS --password-stdin <aws_account_id>.dkr.ecr.<aws_region>.amazonaws.com
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.