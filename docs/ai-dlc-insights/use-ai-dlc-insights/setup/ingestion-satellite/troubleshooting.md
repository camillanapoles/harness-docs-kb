---
title: "troubleshooting"
path: /ai-dlc-insights/use-ai-dlc-insights/setup/ingestion-satellite/troubleshooting.md
depth: 4
in_degree: 1
out_degree: 2
images_b64: 0
---
### Debugging stepsDirect link to heading(debugging-steps)

When troubleshooting issues with Satellite, following the best practices can help simplify the process and ensure effective resolution of problems. This section outlines the steps to debug Satellite related issues, including tips for identifying and resolving common issues.

#### Step 1: Verify configuration filesDirect link to heading(step-1-verify-configuration-files)

First, verify your configuration files are correct and up-to-date.

Provide the absolute path to the YAML file.

Redeploy to verify the added changes.

You can confirm this by SSH-ing into the container or pod and checking the configuration file contents.

```bash
docker exec -ti <container-id> -- bashcat config.yaml
```
```bash
kubectl exec -ti <pod-id> bash
```
Verify the content in the file and match it to what you expect.

```
cat config.yaml
```
#### Step 2: Check indentation and special characters in YAML filesDirect link to heading(step-2-check-indentation-and-special-characters-in-yaml-files)

YAML files require precise formatting. Common issues to check:
- Proper indentation \(use spaces, not tabs\)
- Correct special character escaping
- Quote handling

Examples of correct vs incorrect escaping:
- `USER\NAME` \(correct\)
- `USER\\NAME` \(incorrect\)

Pro Tip: Use a YAML linter to catch formatting issues early.

#### Step 3: Disable SSL validation \(Optional\)Direct link to heading(step-3-disable-ssl-validation-optional)

If you encounter issues related to SSL certificates, consider disabling SSL validation temporarily. Add `allow_unsafe_ssl: true` under the jira section in the root section of the YAML file.

#### Step 4: Monitor logsDirect link to heading(step-4-monitor-logs)

Logs are crucial for understanding Satellite's behavior. Check the logs of relevant containers or pods to identify any error messages or warnings.

#### Step 5: Inspect containers and podsDirect link to heading(step-5-inspect-containers-and-pods)

Inspect containers and pods to gather detailed information about their state, performance, and network configurations.

### Frequently asked questionsDirect link to heading(frequently-asked-questions)

#### Do I need to set up a ClusterRole and ClusterRoleBinding for the Satellite in Kubernetes?Direct link to heading(do-i-need-to-set-up-a-clusterrole-and-clusterrolebinding-for-the-satellite-in-kubernetes)

No. These are not required unless you plan to utilize Kubernetes capabilities within your runbooks. If you do not need Kubernetes integration, you can omit them.

#### Why is the Satellite configuration stored as a ConfigMap instead of a Secret?Direct link to heading(why-is-the-satellite-configuration-stored-as-a-configmap-instead-of-a-secret)

While the documentation provides an example with a ConfigMap for ease of use and visualization, it is not a strict recommendation. Storing sensitive information, like credentials, in a Secret is a valid and more secure option. You can choose the storage method that best suits your security requirements.

#### Can I specify a specific tag when running the Satellite image instead of using the latest tag?Direct link to heading(can-i-specify-a-specific-tag-when-running-the-satellite-image-instead-of-using-the-latest-tag)

Yes, you can run the Satellite image with a specific tag to lock down the version. New versions of the Satellite can be found [here](https://hub.docker.com/r/levelops/ingestion-satellite).

#### How can I add certificate authorities to the Satellite image? Can I use an internal image as a base?Direct link to heading(how-can-i-add-certificate-authorities-to-the-satellite-image-can-i-use-an-internal-image-as-a-base)

To add certificate authorities to a Satellite image and enable it to use an internal image as a base, you can follow the steps below:
1. Copy the truststore from the container to a temporary location:
1. Verify that the truststore is readable by listing existing certificates:
1. Change the keystore permissions to allow modification:
1. Add a certificate \(PEM\) to the truststore:
1. Change the keystore permissions back to read-only:
1. Mount the `cacerts` binary \(truststore\) as a volume in the container with the suggested path `/opt/cacerts`.
2. Add the `JVM_OPTS` environment variable to the container with the following settings:
1. Create a Kubernetes secret containing the truststore binary:

Note: For Kubernetes make sure you securely mount the truststore as a volume in your deployment pods allowing for successful HTTPS communication through proxies.
1. In your deployment file \(`spec.template.spec` section\) define a volume to mount the secret:
1. Mount the truststore volume to a specified path in the container:
1. Add the `JVM_OPTS` environment variable with the specified settings to the container:

Now you can ensure that your Satellite image includes the necessary root certificates.

#### Why do I need to provide a valid SSL certificate when using HTTPS with a proxy and Satellite?Direct link to heading(why-do-i-need-to-provide-a-valid-ssl-certificate-when-using-https-with-a-proxy-and-satellite)

HTTPS ensures secure communication between your proxy server and Satellite. To build this secure connection, a valid SSL certificate is required. This certificate helps verify the identity of the proxy and encrypts the data exchanged.

#### How can I configure SSL certificates when building my own image for the proxy?Direct link to heading(how-can-i-configure-ssl-certificates-when-building-my-own-image-for-the-proxy)

You can configure SSL certificates for your proxy image using the following Dockerfile instructions:

#### Can I manually copy my SSL certificate to the proxy container if I prefer not to build my own image?Direct link to heading(can-i-manually-copy-my-ssl-certificate-to-the-proxy-container-if-i-prefer-not-to-build-my-own-image)

Yes. Follow these steps to manually copy your SSL certificate to the proxy container:
1. Get the truststore from the container:
1. List existing certificates in the truststore:
1. Change the truststore permissions:
1. Add your SSL certificate to the truststore:
1. Restore the original truststore permissions:
1. Put the modified truststore back into the container:

Make sure to replace the following placeholders:
- `<container-name>`: Replace this with the name or ID of your proxy container.
- `<my-crt-file-location>`: Replace this with the file path to your SSL certificate file.
- `<my-alias>`: Replace this with an alias for your SSL certificate in the truststore.

#### Can I configure a single satellite container to support multiple integrations? If so, what should the YAML configuration file look like?Direct link to heading(can-i-configure-a-single-satellite-container-to-support-multiple-integrations-if-so-what-should-the)

Yes, a single satellite container can support multiple integrations. You can define each integration within the same YAML file, and the satellite will handle data ingestion for each specified service. Below is a YAML example that demonstrates how to configure multiple integration in this scenario Jira and BitBucket in a single satellite container.

#### Can a single satellite support multiple instances for an integration, e.g. a production and non-production instance? \(Scenario \1\)Direct link to heading(can-a-single-satellite-support-multiple-instances-for-an-integration-eg-a-production-and-non-product)

Yes, a single satellite can support multiple instances, including production \(prod\) and non-production \(non-prod\) environments. However, it is important to allocate sufficient CPU and memory to the satellite’s Docker container to accommodate the additional jobs that multiple integrations may require.

Each satellite has a fixed number of threads, so adding more integrations may not significantly impact the overall resources but requires monitoring to ensure sufficient performance.

#### Can a single VM host multiple satellites, each connecting to different instances? \(Scenario \2\)Direct link to heading(can-a-single-vm-host-multiple-satellites-each-connecting-to-different-instances-scenario-2)

Yes. It is possible to run multiple satellites on a single VM, and each satellite can connect to a different instance. The satellite is distributed as a Docker container, and multiple containers can coexist on the same VM. This allows you to manage multiple integrations with different Gitlab instances from a single virtual machine.

#### Would VM sizing recommendations differ between single vs. multiple satellites?Direct link to heading(would-vm-sizing-recommendations-differ-between-single-vs-multiple-satellites)

For , fewer resources may be required compared to , as only one satellite process runs in Scenario \#1. This results in lower overhead.

However, for both scenarios, resource allocation should be based on observed workload. Monitoring CPU and memory usage is essential to ensure the infrastructure can handle the size of data ingested as part of the integration.

| [Previous Ingestion Satellite](../../../../ai-dlc-insights/use-ai-dlc-insights/setup/ingestion-satellite/index.md) | [Next Integrations](../../../../ai-dlc-insights/use-ai-dlc-insights/setup/integrations.md) |

Last updated 6 days ago

Was this helpful?
```
jira:
 allow_unsafe_ssl: true
at the root of the yaml file:
jira:
 allow_unsafe_ssl: true
 satellite::
  url: ...
 integrations:
  - id: 1
   type: jira
   ...
```
```bash
docker logs -f <container-name>
```
```bash
kubectl logs -f <pod-name> # Continuously stream logs for a Kubernetes pod
kubectl logs -f <pod-name> -c <container-name> # Stream logs for a specific container in a pod
```
```
docker inspect <container-name>
```
```bash
kubectl describe pod <pod-name> # Get detailed information on a Kubernetes pod
kubectl get pod <pod-name> -o yaml # Full configuration and state of a Kubernetes pod
```
```
docker cp <container-name>:/etc/pki/ca-trust/extracted/java/cacerts /tmp/cacerts
```
```bash
keytool -list -keystore /tmp/cacerts -storepass changeit
```
```
chmod +w /tmp/cacerts
```
```bash
keytool -importcert -file <my-crt-file-location> -noprompt -alias <my-alias> -keystore /tmp/cacerts -storepass changeit
```
```bash
JVM_OPTS="-XX:MinRAMPercentage=20.0 -XX:MaxRAMPercentage=90.0 -Djavax.net.ssl.trustStore=/opt/cacerts -Djavax.net.ssl.trustStorePassword=changeit"
```
```bash
kubectl create secret generic satellite-truststore --from-file=/tmp/cacerts
```
```
   volumes:
    - name: satellite-truststore-volume
     secret:
      secretName: satellite-truststore
```
```
   containers:
    - name: levelops-satellite
     volumeMounts:
      - name: satellite-truststore-volume
       mountPath: /opt/cacerts
```
```bash
   env:
    - name: JVM_OPTS
     value: "-XX:MinRAMPercentage=20.0 -XX:MaxRAMPercentage=90.0 -Djavax.net.ssl.trustStore=/opt/cacerts -Djavax.net.ssl.trustStorePassword=changeit"
```
```bash
COPY --from=base /etc/pki/ca-trust/extracted/java/cacerts /opt/cacerts
RUN chmod +w /opt/cacerts
RUN keytool -importcert -file /opt/proxy_cert.pem -noprompt -alias proxy_ca -keystore /opt/cacerts -storepass changeit
RUN chmod -w /opt/cacerts
```
```
docker cp /tmp/cacerts <container-name>:/etc/pki/ca-trust/extracted/java/cacerts
```
```
satellite:
 tenant: <ACCOUNT_ID>
 api_key: <SEI_API_KEY>
 url: "https://app.harness.io/gratis/sei/api"
 # Note that this URL is relative to the Environment of your Harness Account.

integrations:
 # BitBucket Integration
 - id: '<INTEGRATION_ID>'
  application: bitbucket_server
  url: 'https://bitbucket.org/<TEAMNAME_or_USERNAME>/<REPO_NAME>/src'
  username: <BITBUCKET_USERNAME>
  api_key: <BITBUCKET_API_KEY>
  metadata:
   fetch_prs: true
   fetch_pr_reviews: true
   fetch_commits: true
   fetch_commit_files: true
   repos: <REPOSITORIES>
  satellite: true

 # Jira Integration
 - id: '<INTEGRATION_ID>'
  url: '<ATLASSIAN_ORGANIZATION_URL>'
  username: <ATLASSIAN_USERNAME>
  application: jira
  api_key: <ATLASSIAN_PASSWORD>
  metadata:
   timezone: '<TIMEZONE>'
   sensitive_fields:
    - description
    - userDetails

jira:
 allow_unsafe_ssl: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page provides tips and solutions for common ingestion satellite issues. Follow these steps to identify and resolve problems efficiently.