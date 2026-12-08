---
title: "Set the hosts and volumes MinIO uses at startup"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/minio/use-self-managed-minio-object-storage.md
depth: 5
in_degree: 3
out_degree: 2
images_b64: 1
---
# Set the hosts and volumes MinIO uses at startup
# The command uses MinIO expansion notation {x...y} to denote a
# sequential series.
#
# The following example covers four MinIO hosts
# with 4 drives each at the specified hostname and drive locations.
# The command includes the port that each MinIO server listens on
# (default 9000)

MINIO_VOLUMES="http://minio{1...4}.internal:9000/mnt/disks/disk1"

# Set all MinIO server options
#
# The following explicitly sets the MinIO Console listen address to
# port 9001 on all network interfaces. The default behavior is dynamic port selection.

MINIO_OPTS="--console-address :9001"

# Set the root username. This user has unrestricted permissions to
# perform S3 and administrative API operations on any resource in the deployment.
#
# Defer to your organizations requirements for superadmin user name.

MINIO_ROOT_USER=minioadmin

# Set the root password
#
# Use a long, random, unique string that meets your organizations
# requirements for passwords.

MINIO_ROOT_PASSWORD=Te$tp@ssw0rD#@

# Set to the URL of the load balancer for the MinIO deployment
# This value *must* match across all MinIO servers. If you do
# not have a load balancer, set this value to any *one* of the
# MinIO hosts in the deployment as a temporary measure.
MINIO_SERVER_URL="http://<external-ip-of-nginx-vm>"
MINIO_BROWSER=on
MINIO_BROWSER_REDIRECT_URL="http://<external-ip-of-nginx-vm>/minio/ui"
```
```
sudo systemctl start minio.service
```
```
sudo systemctl status minio.service
```
```
data:
root-user: <MINIO_USERNAME>
root-password: <MINIO_PASSWORD>
```
```
platform:
log-service:
s3:
endpoint: "http://<NGINX_VM_EXTERNAL_IP>"
logServiceS3AccessKeyID:
name: minio
key: root-user
logServiceS3SecretAccessKey:
name: minio
key: root-password
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Self-Managed Enterprise Edition enables you to configure self-managed object storage with MinIO. MinIO is an object storage server designed for large-scale private cloud infrastructure. It aggregates persistent volumes into scalable distributed object storage using Amazon S3 REST APIs.

You can install MinIO on your preferred VMs and provide the endpoint in your Harness Helm charts. This topic describes how to set up 4 MinIO servers.

**IMPORTANT NOTICE: RETENTION POLICY SUPPORT FOR MINIO BUCKETS**

Retention policies for MinIO buckets are now supported and can be configured through bootstrap overrides to automatically delete older pipeline logs, helping manage storage costs and prevent disk space issues.

This feature is **disabled by default** and must be explicitly enabled. By default, enabling it will delete logs older than 1 year. You can customize the retention period as needed. Changes may take up to 24 hours to apply due to MinIO’s internal scheduling. Always ensure you have appropriate backups to avoid accidental data loss.

#### Enable default 1-Year deletion policyDirect link to heading(enable-default-1-year-deletion-policy)

To enable with the default 1-year expiration, no need to specify the duration:

```
database:
minio:
provisioning:
enabled: true
```
#### Customize the retention periodDirect link to heading(customize-the-retention-period)

To extend the retention period \(e.g., 2 years\), update the override as follows:

```
database:
minio:
provisioning:
enabled: true
buckets:
    - name: "logs"
lifecycle:
      - id: LogServiceRetentionPolicy
expiry:
days: 720 # 2 years
```
### Before you beginDirect link to heading(before-you-begin)

Review the hardware requirements below for both MinIO and Nginx before you provision VMs.

### MinIO prerequisitesDirect link to heading(minio-prerequisites)

Make sure to meet the MinIO prerequisites before you set up self-managed object storage. Go to [Object Storage for Linux](https://min.io/docs/minio/linux/operations/install-deploy-manage/deploy-minio-multi-node-multi-drive.md#prerequisites) in the MinIO documentation for details.

### MinIO hardware requirementsDirect link to heading(minio-hardware-requirements)

Harness recommends the following minimum hardware for each MinIO node:
- 4 VMs
- 4 cores per VM
- 8 GB memory per VM
- 100 GB disk per VM \(SSD preferred\)
- 1GB/s minimum network bandwidth
- Ubuntu 20.04 LTS operating system

### Nginx hardware requirementsDirect link to heading(nginx-hardware-requirements)

Harness recommends the following minimum hardware for the Nginx load balancer VM:
- 1 VM
- 4 cores per VM
- 8 GB memory per VM
- 1GB/s minimum network bandwidth
- Ubuntu 20.04 LTS operating system

Example passwords used in this tutorial are for instructional purposes only. Replace the examples with your own secure passwords. Harness recommends following your organization's standards for password security, including the use of strong passwords. Strong passwords are:
- At least 12 characters long. Longer passwords are more secure.
- Any combination of uppercase letters, lowercase letters, numbers, and symbols.
- Not a word in the dictionary of any language or the name of a person, place, character, or organization.
- Unique for each account.

### Create an Nginx LoadBalancer VMDirect link to heading(create-an-nginx-loadbalancer-vm)

To set up MinIO, you must first create a VM for the Nginx LoadBalancer with the above hardware requirements.

To create a new VM instance for the Nginx load balancer, do the following:
1. Select the machine type based on the hardware requirements for Nginx.
2. Change the boot disk to Ubuntu 20.04 LTS.
3. Reserve an internal static IP address.
4. Reserve an external static IP address.

### Create the MinIO server VMsDirect link to heading(create-the-minio-server-vms)

Next, you must create 4 VMs with the MinIO hardware requirements.

To create the MinIO server VMs, do the following:
1. Create a new VM instance with the following configuration.
2. Select the machine type based on the hardware requirements.
3. Change the boot disk to Ubuntu 20.04 LTS.
4. Reserve an internal static IP address.
5. Attach an additional disk to the VM.

### Set up the Nginx load balancerDirect link to heading(set-up-the-nginx-load-balancer)

Next, set up the Nginx load balancer.

To set up the Nginx load balancer, do the following:
1. SSH into the Nginx VM, and install Nginx. For installation instructions, go to [Linux packages](https://nginx.org/en/linux_packages.md#Debian) in the Nginx documentation.
2. Add the sequential hostnames for your MinIO server instances to your `/etc/hosts` file \(internal IPs should be MinIO instances\).
3. Add the following to the `/etc/nginx/sites-enabled/minio.conf` file.
4. Run the following to start Nginix.

### Set up MinIO serversDirect link to heading(set-up-minio-servers)

Now you are ready to set up your MinIO servers.

To configure your MinIO servers, do the following:
1. SSH into one of your MinIO VMs.
2. Create a `minio-user` user and group.
3. Attach the disk device name to the VM using `sudo lsblk`. For example:
  ![][img-1]
4. Run the following to format the disk.
5. Run the following to mount the disk.
6. Change the disk permissions and user.
7. Add hostnames in sequential order in your `/etc/hosts` file.
8. Download and install MinIO.
9. Add the following to your `/etc/default/minio` file.
10. Start the MinIO service.
1. Check the MinIO status.
1. Repeat the process for your other three VMs.

### Test MinIO connectivityDirect link to heading(test-minio-connectivity)

To test your MinIO connectivity, do the following:
1. Go to `http://<NGINX_VM_EXTERNAL_IP>`, and sign in using the username and password in your `/etc/default/minio` file.
2. Create a bucket and upload a test file.
3. SSH into one of your MinIO VMs.
4. Check the contents in the `/mnt/disks/disk1/` disk.

### Configure your Harness environment and Helm chartDirect link to heading(configure-your-harness-environment-and-helm-chart)

Now you are ready to configure your Harness Self-Managed Enterprise Edition environment and Helm chart.

To configure your Harness environment and Helm chart, do the following:
1. Create a secret in the namespace where Harness is installed with the following data.
2. Set the following overrides for your installed MinIO with Harness.

### TroubleshootingDirect link to heading(troubleshooting)

If MinIO connectivity tests fail, confirm the Nginx load balancer's upstream server list matches your MinIO VM hostnames and that `/etc/hosts` entries are consistent across all nodes.

| [Previous Configure AWS S3 to Store Pipeline Logs in Harness](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/minio/configure-aws-s3-for-pipeline-logs.md) | [Next TimescaleDB](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/timescaledb.md) |

Last updated 1 month ago

Was this helpful?
```
10.123.0.23 minio1.internal
10.123.0.24 minio2.internal
10.123.0.25 minio3.internal
10.123.0.36 minio4.internal
```
```php
upstream minio_s3 {
least_conn;
server minio1.internal:9000;
server minio2.internal:9000;
server minio3.internal:9000;
server minio4.internal:9000;
}

upstream minio_console {
least_conn;
server minio1.internal:9001;
server minio2.internal:9001;
server minio3.internal:9001;
server minio4.internal:9001;
}

server {
listen 80;
listen [::]:80;
server_name <external-ip-of-VM>;

# Allow special characters in headers
ignore_invalid_headers off;
# Allow any size file to be uploaded.
# Set to a value such as 1000m; to restrict file size to a specific value
client_max_body_size 0;
# Disable buffering
proxy_buffering off;
proxy_request_buffering off;

location / {
proxy_set_header Host $http_host;
proxy_set_header X-Real-IP $remote_addr;
proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
proxy_set_header X-Forwarded-Proto $scheme;

proxy_connect_timeout 300;
# Default is HTTP/1, keepalive is only enabled in HTTP/1.1
proxy_http_version 1.1;
proxy_set_header Connection "";
chunked_transfer_encoding off;

proxy_pass http://minio_s3; # This uses the upstream directive definition to load balance
}

location /minio/ui/ {
rewrite ^/minio/ui/(.*) /$1 break;
proxy_set_header Host $http_host;
proxy_set_header X-Real-IP $remote_addr;
proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
proxy_set_header X-Forwarded-Proto $scheme;
proxy_set_header X-NginX-Proxy true;

# This is necessary to pass the correct IP to be hashed
real_ip_header X-Real-IP;

proxy_connect_timeout 300;

# To support websockets in MinIO versions released after January 2023
proxy_http_version 1.1;
proxy_set_header Upgrade $http_upgrade;
proxy_set_header Connection "upgrade";

chunked_transfer_encoding off;

proxy_pass http://minio_console; # This uses the upstream directive definition to load balance
}
}
```
```bash
nginx sudo nginx -s reload
```
```bash
sudo groupadd -r minio-user
sudo useradd -M -r -g minio-user minio-user
```
```bash
sudo mkfs.ext4 -m 0 -E lazy_itable_init=0,lazy_journal_init=0,discard /dev/sdb
```
```bash
sudo mkdir -p /mnt/disks/disk1
sudo mount -o discard,defaults /dev/sdb /mnt/disks/disk1
```
```bash
sudo chmod a+w /mnt/disks/disk1/
sudo chown -R minio-user:minio-user /mnt/disks/disk1/
```
```
10.128.0.23 minio1.internal
10.128.0.24 minio2.internal
10.128.0.25 minio3.internal
10.128.0.36 minio4.internal
```
```bash
wget https://dl.min.io/server/minio/release/linux-amd64/archive/minio_20230831153116.0.0_amd64.deb -O minio.deb

sudo dpkg -i minio.deb
```
```

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
