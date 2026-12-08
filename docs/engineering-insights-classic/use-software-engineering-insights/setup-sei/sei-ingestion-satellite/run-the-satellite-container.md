---
title: "list containers"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/run-the-satellite-container.md
depth: 4
in_degree: 13
out_degree: 2
images_b64: 0
---
# list containers
docker container ls
stop or restart container with ID
docker container stop <ID>
docker container restart <ID>
delete container by ID
docker rm <ID>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use Ingestion Satellites to integrate with on-premise tools and set up **Custom** integrations.

The recommended memory for one container is 4GB to 6GB.
1. Requirements:
  - A running Kubernetes cluster.
  - `kubectl` command-line tool configured to communicate with your cluster.
  - Access to the `levelops/ingestion-satellite` Docker image.
2. Use the following template to prepare the Kubernetes deployment.
  ```
  apiVersion: rbac.authorization.k8s.io/v1
  kind: ClusterRoleBinding
  metadata:
   name: levelops-satellite
  subjects:
   - kind: ServiceAccount
    name: levelops-satellite
    namespace: default
    apiGroup: ""
  roleRef:
   kind: ClusterRole
   name: edit
   apiGroup: rbac.authorization.k8s.io
  ---
  apiVersion: v1
  kind: ServiceAccount
  metadata:
   name: levelops-satellite
   namespace: default ## It is recommended to change this.
   labels:
    app: levelops
  ---
  apiVersion: apps/v1
  kind: Deployment
  metadata:
   name: levelops-satellite
   namespace: default ## It is recommended to change this.
  spec:
   selector:
    matchLabels:
     app: levelops-satellite
   template:
    metadata:
     labels:
      app: levelops-satellite
    spec:
     serviceAccountName: levelops-satellite
     containers:
      - name: levelops-satellite
       image: levelops/ingestion-satellite
       imagePullPolicy: Always
       resources:
        limits:
         memory: "5Gi"
         cpu: "1000m"
       volumeMounts:
        - name: config-volume
         mountPath: /levelops/config.yml
         subPath: config.yml
     volumes:
     - name: config-volume
      configMap:
       name: levelops-satellite-config
  ---
  apiVersion: v1
  kind: ConfigMap
  metadata:
   name: levelops-satellite-config
   namespace: default ## It is recommended to change this.
  data: ## This section comes from satellite.yml. If you copy and paste this section, you must fix the indentation.
   config.yml: |
    satellite:
     tenant: <TENANT>
     api_key: <API_KEY>
     url: <URL>
    integrations:
     - id: '<ID>'
  ```
3. Apply the deployment to your cluster.
  ```
  kubectl apply --namespace=your-name-space -f satellite.yml
  ```
4. Make sure the satellite is running correctly. You should see heartbeats being sent.
  ```
  kubectl get pods --namespace=your-name-space ## Use this to find the pod.
  kubectl logs <satellite pod> -f --namespace=your-name-space
  ```
5. Because the template configured the deployment with `imagePullPolicy: Always`, you get the latest updates when the pod is restarted.
  ```
  kubectl rollout restart deployment levelops-satellite
  ```
  To force a pod restart and get the latest updates, use the following command:
  ```
  kubectl rollout restart deployment levelops-satellite
  ```bash
  This ensures that your Satellite container stays up to date with the latest changes. Make sure to monitor the logs regularly to ensure the proper functioning of the container.
1. Download and install Docker Desktop.
  - [Docker Desktop for Linux \(Ubuntu\)](https://docs.docker.com/install/linux/docker-ce/ubuntu/)
  - [Docker Desktop for macOS](https://download.docker.com/mac/stable/Docker.dmg)
  - [Docker Desktop for Microsoft Windows](https://download.docker.com/win/stable/Docker%20Desktop%20Installer.exe)
  On Linux, add your user to the Docker group so that you can run Docker commands without `root` or `sudo`.
  You need to log out and log back in for the change to take effect.
2. Pull the latest version of the Ingestion Satellite container.
  If you are not able to execute the `docker pull` command, you can manually [download the Ingestion Satellite image](https://hub.docker.com/r/levelops/ingestion-satellite) from Docker Hub and install it.
3. Run the Satellite container in the foreground.

Option: Encrypt satellite.yml

To avoid storing data at rest in the clear, you can encrypt `satellite.yml`. The Satellite can read AES-256 encrypted config files. You must provide an environment variable with the encryption password.
1. Use the following command to encrypt the configuration file. Edit the input path \(`/absolute/path/to/input/satellite.yml`\) and output path \(`/path/to/output/satellite.yml.enc`\) according to your environment.
2. There is no prompt, but you must enter your password in the terminal, and then press enter. When entering your password, it appears in plain text, but it is not stored.
3. Run the `docker run` command with an encryption password environment variable.

If you need to make changes later on, you can use the following command to decrypt the configuration file. As before you must edit the input path and output path according to your environment. You will also need to enter your password and press Enter.

Troubleshooting: Satellite cannot find satellite.yml

Errors mentioning `${levelops.api_key}` indicate that the Satellite cannot find the config file. This can happen with older versions of Docker that can experience issues when mounting single files. To resolve this issue:
1. Rename `satellite.yml` to `config.yml`, and then move the file into an empty folder.
2. On Linux, check that your user \(not `root`\) owns both the folder and file, and that permissions are not too restrictive \(as with `chmod 755`\).
3. Run the `docker run` command with the parent folder instead of the specific config file.

**For newer versions of Docker, make sure that you are using the full paths and not relative paths.** For newer versions of Docker, it is essential to use full paths rather than relative paths when specifying file locations. Here is an example docker run command:
1. If everything is working, run the container in the background by adding `-d --restart unless-stopped`.
2. Optionally, add `--name sei` to give the container a name. Use a unique name per container if you are running more than one.
  **MANAGE BACKGROUND CONTAINERS**
  These commands are helpful for managing background containers.

| [Previous Overview](../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/satellite-overview.md) | [Next Manage Satellite](../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/manage-satellite.md) |

Last updated 6 days ago

Was this helpful?

```
sudo usermod -aG docker $(whoami)
```
```
docker pull levelops/ingestion-satellite
```
```bash
docker run \

-v /absolute/path/to/satellite.yml:/levelops/config.yml \

levelops/ingestion-satellite
```
```bash
docker run -i --rm -v /absolute/path/to/input/satellite.yml:/levelops/input \

--entrypoint /bin/bash levelops/ingestion-satellite \

-c 'java -cp /levelops/satellite-agent.jar -Dloader.main=io.levelops.ingestion.agent.Encrypt org.springframework.boot.loader.PropertiesLauncher input' \

> /path/to/output/satellite.yml.enc
```
```bash
export ENCRYPTION_PASSWORD="<YOUR_PASSWORD>"; docker run -d --restart unless-stopped \

-v /absolute/path/to/satellite.yml.enc:/levelops/config.yml \

--env ENCRYPTION_PASSWORD \

```
docker run -i --rm -v /absolute/path/to/input/satellite.yml.enc:/levelops/input \

 -c 'java -cp /levelops/satellite-agent.jar -Dloader.main=io.levelops.ingestion.agent.Decrypt org.springframework.boot.loader.PropertiesLauncher input' \

 > /path/to/output/satellite.yml
```bash
-v /absolute/path/to/parent/folder:/levelops/config \

-e CONFIG_FILE=/levelops/config/config.yml \

```
docker run \
-v /absolute/path/to/parent/folder:/levelops/config \
-e CONFIG_FILE=/levelops/config/config.yml \
levelops/ingestion-satellite
```
```bash
docker run -d --restart unless-stopped \

```