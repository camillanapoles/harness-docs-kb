---
title: "840 sec = 14 min <a href=\"#840-sec-14-min\" id=\"840-sec-14-min\"></a>"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/reducing-aws-eks-get-token-calls-made-by-kubectl.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
# 840 sec = 14 min <a href="#840-sec-14-min" id="840-sec-14-min"></a>
maxFileAge=840

if [[ -f /tmp/$awsCluster.token ]]; then
# file age in seconds = current_time - file_modification_time.
fileage=$(($(date +%s) - $(stat -c '%Y' "/tmp/$awsCluster.token")))
if [[ $fileage > $maxFileAge ]]; then
#echo "Getting token again ..."
TOKEN=$(aws eks get-token --cluster-name $awsCluster --region $region)
echo $TOKEN > /tmp/$awsCluster.token
else
TOKEN=$( /tmp/$awsCluster.token
fi
echo -n $TOKEN
```bash
#### Create configMap in Spinnaker Namespace for Script aws-get-token.shDirect link to heading(create-configmap-in-spinnaker-namespace-for-script-aws-get-tokensh)

Run the following command: `kubectl -n $SPINNAKER_NAMESPACE create configmap aws-get-token --from-file aws-get-token.sh`

#### Alter kubeconfig FileDirect link to heading(alter-kubeconfig-file)

Alter `kubeconfig` file to make use of the `aws-get-token.sh` script created above. The kubeconfig file should look something like the following. Take note of the args and the command portion of this file.

#### Configure Spinnaker to Mount the ScriptDirect link to heading(configure-spinnaker-to-mount-the-script)

Configure Spinnaker to mount the script `aws-get-token.sh` as a `configMap`.

#### Using HalyardDirect link to heading(using-halyard)

In the `service-settings/clouddriver.yml` file add the following content:

#### Using OperatorDirect link to heading(using-operator)

Create a YAML file with the following content. Make sure to change \`\`\`\`\`\` to match your CRD version

### Configure initContainer for ClouddriverDirect link to heading(configure-initcontainer-for-clouddriver)

Configure an `initContainer` for Clouddriver which will copy the script `aws-get-token.sh` from the read-only location to `/home/spinnaker/bin` and make it executable.

#### HalyardDirect link to heading(halyard)

In the `~/.hal/config` file find the `initContainers` section and add the following:

#### OperatorDirect link to heading(operator)

### Redeploy SpinnakerDirect link to heading(redeploy-spinnaker)

Redeploy Spinnaker with the changed configuration and new kubeconfig file

| [Previous Reduce kubeconfig Size](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/reduce-kubeconfig-size.md) | [Next Remove Ability to Manually Trigger Pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/remove-ability-to-manually-trigger-pipelines.md) |

Last updated 1 month ago

Was this helpful?
```
apiVersion: v1
clusters:
- cluster:
certificate-authority-data: LS0txxxx=
server: https://B39xxxxx.yl4.${region}.eks.amazonaws.com
name: arn:aws:eks:${region}:xxxxx:cluster/${awsCluster}
contexts:
- context:
cluster: arn:aws:eks:${region}:xxxxx:cluster/${awsCluster}
user: arn:aws:eks:${region}:xxxxx:cluster/${awsCluster}
name: arn:aws:eks:${region}:xxxxx:cluster/${awsCluster}
current-context: arn:aws:eks:${region}:xxxxx:cluster/${awsCluster}
kind: Config
preferences: {}
users:
- name: arn:aws:eks:${region}:xxxxx:cluster/${awsCluster}
user:
exec:
apiVersion: client.authentication.k8s.io/v1alpha1
args:
   - ${awsCluster}
   - ${region}
command: /home/spinnaker/bin/aws-get-token.sh
```
```
kubernetes:
securityContext:
runAsUser: 1000
runAsGroup: 1000
fsGroup: 1000
volumes:
 - id: aws-bin-dir
type: emptyDir
mountPath: /home/spinnaker/bin
 - id: aws-get-token
type: configMap
mountPath: /aws-scripts-ro
```
```
apiVersion:
kind: SpinnakerService
metadata:
name: spinnaker
spec:
spinnakerConfig:
service-settings:
clouddriver:
kubernetes:
securityContext:
runAsUser: 1000
runAsGroup: 1000
fsGroup: 1000
volumes:
     - id: aws-bin-dir
type: emptyDir
mountPath: /home/spinnaker/bin
     - id: aws-get-token
type: configMap
mountPath: /aws-scripts-ro
```
```bash
initContainers:
spin-clouddriver:
   - name: init-clouddriver
image: busybox:latest
command:
    - sh
    - -c
    - cp /aws-scripts-ro/aws-get-token.sh /home/spinnaker/bin && chown -R 1000:1000 /home/spinnaker/bin/* && chmod 755 /home/spinnaker/bin/aws-get-token.sh
volumeMounts:
    - mountPath: /home/spinnaker/bin
name: aws-bin-dir
    - mountPath: /aws-scripts-ro
name: aws-get-token
```
```bash
apiVersion:
kind: SpinnakerService
metadata:
name: spinnaker
spec:
spinnakerConfig:
config:
deploymentEnvironment:
initContainers:
spin-clouddriver:
     - name: init-clouddriver
image: busybox:latest
command:
      - sh
      - -c
      - cp /aws-scripts-ro/aws-get-token.sh /home/spinnaker/bin && chown -R 1000:1000 /home/spinnaker/bin/* && chmod 755 /home/spinnaker/bin/aws-get-token.sh
volumeMounts:
      - mountPath: /home/spinnaker/bin
name: aws-bin-dir
      - mountPath: /aws-scripts-ro
name: aws-get-token
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### IntroductionDirect link to heading(introduction)

This should be applied when there is a need to optimize the latency of `kubectl` calls to AWS EKS.

### PrerequisitesDirect link to heading(prerequisites)

AWS EKS deployment targetKubeconfig file configured to run `aws eks get-token`

### InstructionsDirect link to heading(instructions)

#### Create scriptDirect link to heading(create-script)

Create a script named `aws-get-token.sh` with the following content

```
#!/bin/bash -e
awsCluster=$1
region=$2