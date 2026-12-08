---
title: "- mountPath: /kubeconfigfiles"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/manual-installation-of-project-aurora-for-spinnaker-no-helm.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
- '*'
---
apiVersion: v1
kind: ServiceAccount
metadata:
namespace: aurora
name: spin-sa
---
kind: ClusterRoleBinding
apiVersion: rbac.authorization.k8s.io/v1
metadata:
name: spin-cluster-role-binding
subjects:
 - kind: ServiceAccount
name: spin-sa
namespace: aurora
roleRef:
apiGroup: rbac.authorization.k8s.io
kind: ClusterRole
name: spin-cluster-role
```
```
apiVersion: v1
kind: ConfigMap
metadata:
name: armory-agent-config
namespace: aurora
data:
armory-agent.yaml: |
hub:
connection:
grpc: agents.cloud.armory.io:443
auth:
armory:
clientId: ${CLIENT_ID_FOR_AGENT_FROM_ABOVE}
secret: ${CLIENT_SECRET_FOR_AGENT_FROM_ABOVE}
tokenIssuerUrl: https://auth.cloud.armory.io/oauth/token
audience: https://api.cloud.armory.io
verify: true
kubernetes:
accounts: []
```
```
apiVersion: apps/v1
kind: Deployment
metadata:
labels:
app: spin
app.kubernetes.io/name: armory-agent
app.kubernetes.io/part-of: spinnaker
cluster: spin-armory-agent
name: spin-armory-agent
spec:
replicas: 1
selector:
matchLabels:
app: spin
cluster: spin-armory-agent
template:
metadata:
labels:
app: spin
app.kubernetes.io/name: armory-agent
app.kubernetes.io/part-of: spinnaker
cluster: spin-armory-agent
spec:
serviceAccount: spin-sa
containers:
   - image: armory/agent-kubernetes:0.1.3
imagePullPolicy: IfNotPresent
name: armory-agent
env:
    - name: ARMORY_HUB
value: "true"
ports:
     - name: health
containerPort: 8082
protocol: TCP
     - name: metrics
containerPort: 8008
protocol: TCP
readinessProbe:
httpGet:
port: health
path: /health
failureThreshold: 3
periodSeconds: 10
successThreshold: 1
timeoutSeconds: 1
terminationMessagePath: /dev/termination-log
terminationMessagePolicy: File
volumeMounts:
    - mountPath: /opt/spinnaker/config
name: volume-armory-agent-config
# - mountPath: /kubeconfigfiles
# name: volume-armory-agent-kubeconfigs
restartPolicy: Always
volumes:
   - name: volume-armory-agent-config
configMap:
name: armory-agent-config
# - name: volume-armory-agent-kubeconfigs
# secret:
# defaultMode: 420
# secretName: kubeconfigs-secret
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### IntroductionDirect link to heading(introduction)

**If Helm cannot be used in the environment**, it is possible to install the dependencies for Project Aurora for Spinnaker™ manually. This document walks through installing the Remote Network Agent \(RNA\) and the Argo Rollouts Controller, which are both required for Project Aurora. If the target deployment cluster already has Argo Rollouts installed, that section of the installation can be skipped.

### PrerequisitesDirect link to heading(prerequisites)

#### Before BeginningDirect link to heading(before-beginning)

Complete all steps in [Get Started with Project Aurora for Spinnaker™](https://docs.armory.io/docs/installation/aurora-install/) up to the section titled [Enable Aurora in target Kubernetes clusters](https://docs.armory.io/docs/installation/aurora-install/#enable-aurora-in-target-kubernetes-clusters).

#### Only proceed with this document if Helm cannot be used to complete the section Enable Aurora in target Kubernetes clusters.Direct link to heading(only-proceed-with-this-document-if-helm-cannot-be-used-to-complete-the-section-enable-aurora-in-targ)

### InstructionsDirect link to heading(instructions)

### Create a namespaceDirect link to heading(create-a-namespace)

In the target cluster where apps will be deployed, create a namespace for the Remote Network Agent: `kubectl create ns aurora` The examples on this page assume a namespace called `aurora` for the Remote Network Agent installation. Replace the namespace in the examples if using a different namespace.

### Install Argo RolloutsDirect link to heading(install-argo-rollouts)

Project Aurora for Spinnaker™ requires that Argo Rollouts Controller 1.x or later is installed in each target Kubernetes cluster along with the Armory Agent. For information about how to install Argo Rollouts, see [Controller Install](https://argoproj.github.io/argo-rollouts/installation/#controller-installation)[ation](https://argoproj.github.io/argo-rollouts/installation/#controller-installation) in the Argo documentation.

### Configure permissionsDirect link to heading(configure-permissions)

Create a `ClusterRole`, `ServiceAccount`, and `ClusterRoleBinding` for the Remote Network Agent by applying the following manifest to the `aurora` namespace:

### Configure the Remote Network AgentDirect link to heading(configure-the-remote-network-agent)

For information about adding accounts, see the `kubernetes.accounts[]` options in the [Agent Configuration documentation](https://docs.armory.io/docs/armory-agent/agent-options/#configuration-options).

### Deploy the Remote Network AgentDirect link to heading(deploy-the-remote-network-agent)

Apply the following Remote Network Agent deployment manifest to the namespace created on the target cluster for the Agent \(`aurora` for the examples on this page\):

### Next stepsDirect link to heading(next-steps)

After completing the above steps, return to [Get Started with Project Aurora for Spinnaker™](https://docs.armory.io/docs/installation/aurora-install/) and continue from [Verify the Agent Deployment](https://docs.armory.io/docs/installation/aurora-install/#verify-the-agent-deployment).

| [Previous Long Force Cache Refresh \(Kubernetes\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/long-force-cache-refresh-kubernetes.md) | [Next Maximum Call Stack Size Exceeded Error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/maximum-call-stack-size-exceeded-error.md) |

Last updated 1 month ago

Was this helpful?
```
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
name: spin-cluster-role
rules:
- apiGroups:
 - ""
resources:
 - pods
 - pods/log
 - ingresses/status
 - endpoints
verbs:
 - get
 - list
 - update
 - patch
 - delete
- apiGroups:
 - ""
resources:
 - services
 - services/finalizers
 - events
 - configmaps
 - secrets
 - namespaces
 - ingresses
 - jobs
verbs:
 - create
 - get
 - list
 - update
 - watch
 - patch
 - delete
- apiGroups:
 - batch
resources:
 - jobs
verbs:
 - create
 - get
 - list
 - update
 - watch
 - patch
- apiGroups:
 - apps
 - extensions
resources:
 - deployments
 - deployments/finalizers
 - deployments/scale
 - daemonsets
 - replicasets
 - replicasets/finalizers
 - replicasets/scale
 - statefulsets
 - statefulsets/finalizers
 - statefulsets/scale
verbs:
 - create
 - get
 - list
 - update
 - watch
 - patch
 - delete
- apiGroups:
 - monitoring.coreos.com
resources:
 - servicemonitors
verbs:
 - get
 - create
- apiGroups:
 - spinnaker.armory.io
resources:
 - '*'
 - spinnakerservices
verbs:
 - create
 - get
 - list
 - update
 - watch
 - patch
- apiGroups:
 - admissionregistration.k8s.io
resources:
 - validatingwebhookconfigurations
verbs: