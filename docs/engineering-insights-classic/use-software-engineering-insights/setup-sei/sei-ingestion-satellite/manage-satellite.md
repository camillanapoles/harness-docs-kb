---
title: "Pull latest version <a href=\"#pull-latest-version\" id=\"pull-latest-version\"></a>"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/manage-satellite.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
# Pull latest version <a href="#pull-latest-version" id="pull-latest-version"></a>
docker pull levelops/ingestion-satellite

# List containers and find the current satellite ID <a href="#list-containers-and-find-the-current-satellite-id" id="list-containers-and-find-the-current-satellite-id"></a>
docker container ls

# Stop and remove the old container. Replace <ID> accordingly. <a href="#stop-and-remove-the-old-container-replace-lessidgreater-accordingly" id="stop-and-remove-the-old-container-replace-lessidgreater-accordingly"></a>
docker container stop <ID>
docker rm <ID>>

# Run the container again. It uses the latest version. Replace the local path accordingly. <a href="#run-the-container-again-it-uses-the-latest-version-replace-the-local-path-accordingly" id="run-the-container-again-it-uses-the-latest-version-replace-the-local-path-accordingly"></a>
docker run -v /local/path/to/satellite.yml:/levelops/config.yml -d levelops/ingestion-satellite
```
If you are not able to execute the `docker pull` command, you can manually [download the Ingestion Satellite image](https://hub.docker.com/r/levelops/ingestion-satellite) from Docker Hub and install it.

```
# Find the name of the satellite deployment. <a href="#find-the-name-of-the-satellite-deployment" id="find-the-name-of-the-satellite-deployment"></a>
kubectl get deployments

# Restart the satellite deployment. <a href="#restart-the-satellite-deployment" id="restart-the-satellite-deployment"></a>
kubectl rollout restart deployment <deployment-name>
```
If you did not change the default values in the template, the `deployment-name` is `levelops-satellite`, and you can use the following `restart` command:

```
kubectl rollout restart deployment levelops-satellite
```
Keeping the Ingestion Satellite up-to-date ensures that you benefit from the latest features, improvements, and security patches.

| [Previous Run the Satellite container](../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/run-the-satellite-container.md) | [Next Troubleshooting guide](../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/sei-ingestion-satellite/satellite-troubleshooting-and-faqs.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page outlines the steps to update and manage the versions of the Ingestion Satellite using Docker and Kubernetes.

### Update the SatelliteDirect link to heading(update-the-satellite)

Use these commands if you need to update the Ingestion Satellite version.

```