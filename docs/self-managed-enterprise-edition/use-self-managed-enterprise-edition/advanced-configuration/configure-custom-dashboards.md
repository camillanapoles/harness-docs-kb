---
title: "configure-custom-dashboards"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/configure-custom-dashboards.md
depth: 3
in_degree: 1
out_degree: 2
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Obtain a Looker license key and decide on your `lookerPubDomain` CNAME before you configure custom dashboards.

#### PrerequisitesDirect link to heading(prerequisites)

To proceed with a custom dashboard, you may need a Looker license key. Reach out to [Harness support](mailto:support@harness.io) for assistance

Dashboards application uses [Looker](https://cloud.google.com/looker), a third-party tool that needs its own domain name to work properly.

To set it up:
1. Create a DNS CNAME entry for Looker.
2. Configure this domain name in the parameter lookerPubDomain. This usually follows the format of `looker.<company-domain>`, example- looker.companydomain.com
3. Point the Looker CNAME to the existing A record for your installation.

#### ConfigurationDirect link to heading(configuration)

To enable dashboards the following is the minimum configuration required.

Looker is required for custom dashboards but is not enabled by default. To enable this feature, you can find `lookerPubDomain` in your DNS settings and the Looker license key from [Harness support team](mailto:support@harness.io)

```
 global:
  # required if SMP is installed in airgapped mode
  airgap: true
  ngcustomdashboard:
   enabled: true
 ng-custom-dashboards:
  config:
   lookerPubDomain: `looker.<company-domain>`
 looker:
  secrets:
   lookerLicenseKey: XXXXXXXXXXXXXXXXXXXX
   # required if SMP is installed in airgapped mode
   lookerLicenseFile: |
    XXXXXXXXXXXXXXXXXXXXXXXXXX
    XXXXXXXXXXXXXXXXXXXXXXXXXX
```
**For Non-Air Gap Packages**

Harness will provide an access token to pull the Looker image from Docker Hub, along with a Looker license key and Docker Hub credentials to update your `override.yaml` file. You must replace your Looker license after deployment.

Create a new secret and replace \[YOUR-SECRET-NAME\] in the YAML:

Go to the [Kubernetes documentation](https://kubernetes.io/docs/tasks/configure-pod-container/pull-image-private-registry/#create-a-secret-by-providing-credentials-on-the-command-line) for details on pulling images from a private registry.

**For Air Gap Packages**

Harness no longer includes the Looker image in air gap bundles. You can still request onboarding for custom dashboards. Upon request, Harness will generate an access token for pulling the Looker image from Docker Hub. Following this, Harness will provide you with the Looker license key and Docker Hub credentials.

Harness has updated the `harness-airgap-images.sh` script in the Helm chart repository to support pushing the Looker image to a private registry. The script will prompt:
- Whether you want to install custom dashboards \(`ng-dashboard`\).
- Your Docker Hub credentials and image details.

To get DOCKERHUB\_USERNAME and DOCKERHUB\_PASSWORD, contact [Harness Support](mailto:support@harness.io). When asked for RELEASE\_VERSION, enter the desired Helm chart version \(e.g., 0.17.0\). The script will then push the Looker image to your private repository.

#### Looker ingress/Istio configurationDirect link to heading(looker-ingressistio-configuration)

Looker requires a dedicated domain name, which makes its Ingress/Istio configuration slightly different from other Harness charts.

Key considerations:
- The examples provided include only the additional configuration required for this chart. Ensure to merge them with existing `values.yaml` overrides.
- Pay close attention when merging the global sections to prevent conflicts.
- All examples assume TLS is enabled. To ensure `looker.<company-domain>` functions correctly, update TLS certificates to include this domain.
- Alternatively, try to generate a separate certificate and reference it in the configuration.

**Ingress**

#### Istio configuration optionsDirect link to heading(istio-configuration-options)

There are three ways to configure Istio for Looker:
1. The Istio gateway is created and managed by you.
2. The Istio gateway is automatically created by Harness at a global level.
3. The Istio gateway is created specifically for this chart.

**Using a Customer-Managed Istio Gateway**

If you are managing your own Istio gateway, you will need to update your gateway configuration to route traffic for `looker.<company-domain>`.

#### Istio - Gateway created by HarnessDirect link to heading(istio-gateway-created-by-harness)

If you are using the Istio gateway managed by Harness, you only need to add the Looker domain to the list of hosts in your existing `global.istio` configuration.

**Example Configuration:**

#### Istio - Gateway created by this chartDirect link to heading(istio-gateway-created-by-this-chart)

If you prefer to configure the Istio gateway within this chart, you can define the settings in your `values.yaml` override.

By selecting the appropriate method, you can ensure seamless integration of Looker with your existing Istio setup.

#### Global configurationDirect link to heading(global-configuration)

**Key**

**Type**

**Default**

**Description**

`global.airgap`

string

`"false"`

Indicates if the deployment is in an air-gapped environment with no internet access.

#### Looker configurationDirect link to heading(looker-configuration)

`looker.secrets.lookerLicenseKey`

`""`

**Required.** Defines looker license key.

`looker.secrets.lookerLicenseFile`

`""`

Defines looker license file \(**Required if** harness is installed in air-gapped environment\)

`looker.affinity`

object

`{}`

Defines node/pod affinity rules for scheduling.

`looker.clickhouseSecrets.password.key`

`"admin-password"`

Secret key used to retrieve the ClickHouse admin password.

`looker.clickhouseSecrets.password.name`

`"clickhouse"`

Name of the Kubernetes secret storing the ClickHouse password.

`looker.config.clickhouseConnectionName`

`"smp-clickhouse"`

Connection name for ClickHouse used by Looker.

`looker.config.clickhouseDatabase`

`"ccm"`

Name of the ClickHouse database used for CCM.

`looker.config.clickhouseHost`

Hostname of the ClickHouse database instance.

`looker.config.clickhousePort`

`"8123"`

HTTP port for ClickHouse queries.

`looker.config.clickhouseUser`

Username for authenticating with ClickHouse.

`looker.config.email`

`"harnessSupport@harness.io"`

**Required.** Replace default value with the email address for Looker admin user within your org. This is critical for events like password reset.

`looker.config.firstName`

`"Harness"`

First name for the initial Looker admin user.

`looker.config.lastName`

`"Support"`

Last name for the initial Looker admin user.

`looker.config.projectName`

Name of the Looker project being created.

`looker.config.timescaleDatabase`

Name of the TimescaleDB database used by Looker.

`looker.ingress.hosts`

list

`[]`

**Required if ingress is enabled.** Specifies the DNS domain for Looker.

`looker.persistentVolume.storage.database`

`"20Gi"`

Disk size allocated for Looker's internal database storage.

`looker.persistentVolume.storage.models`

`"2Gi"`

Disk size allocated for Looker model files.

#### NG custom dashboard configurationDirect link to heading(ng-custom-dashboard-configuration)

`ng-custom-dashboards.config.lookerApiVersion`

`"4.0"`

Looker API version for compatibility with SDK.

`ng-custom-dashboards.config.lookerHost`

`"hrns-looker-api"`

Internal hostname for Looker API.

`ng-custom-dashboards.config.lookerPort`

`"19999"`

Port number used by Looker API.

`ng-custom-dashboards.config.lookerPubDomain`

`""`

**Required.** Public domain where Looker is accessible.

`ng-custom-dashboards.config.lookerTimeout`

`"120"`

Timeout \(in seconds\) for Looker API requests.

`ng-custom-dashboards.config.redisHost`

`"harness-redis-master"`

Redis instance hostname.

`ng-custom-dashboards.config.redisPort`

`"6379"`

Redis service port.

`ng-custom-dashboards.config.redisSentinel`

`"true"`

Indicates if Redis Sentinel mode is enabled.

`ng-custom-dashboards.config.redisSentinelMasterName`

`"harness-redis"`

Name of the master node in Redis Sentinel mode.

### TroubleshootingDirect link to heading(troubleshooting)

If the Looker image fails to pull, confirm your Docker Hub credentials and `imagePullSecrets` are correctly configured. If dashboards do not load, verify the `lookerPubDomain` CNAME resolves correctly and that TLS certificates cover that domain.

| [Previous Migrate NGINX Ingress to Envoy Gateway](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/migrate-nginx-ingress-to-envoy-gateway.md) | [Next Upgrade PostgreSQL 14 to 16](../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/upgrade-postgresql-14-to-16.md) |

Last updated 1 month ago

Was this helpful?
```
 looker:
  # -- replace looker license at runtime (after deployment)
  image:
   imagePullSecrets: [YOUR-SECRET-NAME]
```
```
```yaml
global:
ngcustomdashboard:
enabled: true

ng-custom-dashboards:
config:
lookerPubDomain: 'looker.<company-domain>'

looker:
ingress:
hosts:
    - 'looker.<company-domain>'
tls:
secretName: 'looker-tls'

secrets:
lookerLicenseKey: XXXXXXXXXXXXXXXXXXXX
```
```
```
```yaml
global:
istio:
virtualService:
gateways:
      - istio-namespace/gateway-name
looker:
istio:
gateway:
create: false
virtualService:
enabled: true
hosts:
      - looker.<company-domain>
```
```
```
global:
 istio:
  gateway:
   create: true
  hosts:
   - looker.<company-domain>
looker:
 istio:
  gateway:
   create: false
  virtualService:
   enabled: true
   hosts:
    - looker.<company-domain>
```
```
looker:
 istio:
  gateway:
   create: true
   port: 443
   protocol: HTTPS
  hosts:
   - looker.<company-domain>
  tls:
   mode: SIMPLE
   credentialName: 'looker-tls'
  virtualService:
   enabled: true
   hosts:
    - looker.<company-domain>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.