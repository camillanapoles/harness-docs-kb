---
title: "get-started"
path: /feature-management-experimentation/new-to-fme/get-started.md
depth: 2
in_degree: 2
out_degree: 17
images_b64: 0
---
## Architecture and data flowDirect link to heading(architecture-and-data-flow)

Before we dive into the product, let us spend a moment looking at the architecture and data flow. The management console is where the user interacts with the Split platform. There is also an API that allows you to automate many of the actions a user might take.

Behind the UI are the feature flagging functionality and analytics engine, which combine to capture and evaluate user impressions, and correlate those to business value.

In addition, the platform is built with security and high availability in mind, along with third-party integrations to better leverage Split within your environment.

![](/~gitbook/image?url=https%3A%2F%2F1473625385-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FrT2RGHAjtBTaObzchfpb%252Fuploads%252Fgit-blob-8ddb5adbb72a78c14bf34b03663ffc7888e633ab%252Fsplit-diagram-1.png%3Falt%3Dmedia%26token%3Df3e977ea-713a-4092-a640-db59dc22f16f&width=768&dpr=3&quality=100&sign=c03747d9a2cacda22a4e2ee7035406b9&sv=3)

Let us look at the data flow in a little more detail. Split provides implementation options to meet your requirements. By far, the most common is to install the Split SDK in your application, whether using JavaScript, IOS or Android on the front end or any of the most common back end platforms.

When feature flags are created, the rollout plans are sent to the SDK, where they are cached, and automatically kept up to date as changes are made.

Because Split is a self-contained decisioning engine installed in your application, any data you use to target, even if personal data, is kept private and never sent to Split, or anywhere outside of your environment.

In addition, because evaluations are executed in memory, Split is lightning fast, eliminating the potential negative impact on the performance of your application.

![](/~gitbook/image?url=https%3A%2F%2F1473625385-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FrT2RGHAjtBTaObzchfpb%252Fuploads%252Fgit-blob-964ad234010cd44d1c50e59a1e0b7e326d996196%252Fsplit-diagram-2.png%3Falt%3Dmedia%26token%3D69a71a93-7dfd-4115-be6e-4fdcbd336906&width=768&dpr=3&quality=100&sign=9ce634b6ae29355e21884915bed6a120&sv=3)

When the evaluation is made whether or not to expose a feature to the user, the impressions are returned to Split along with the information necessary to track who has seen what.

We can also correlate impression data with any events you track that occur in your application to, perhaps, understand how a feature impacts page load time, or if it is having the desired business impact.

## Feature flag objectsDirect link to heading(feature-flag-objects)

Before taking a quick tour of the application let us review a few key terms. The environment dashboard, which is central dashboard for navigating within the application, is where we will start when we look at the platform.

There are 3 primary objects in the platform: a **feature flag** is the main object, encompassing the definition of the feature flag, the rollout plan and where ongoing changes are managed.

The second object is called a **segment**, which is a list of IDs used for targeting. For example, you might put a set of users into a beta list and then you can target all the beta users by just using that segment. You can expand that list with additional segments, essentially testing in production. Entitlements are another common use of segments.

Finally, **metrics** represent how you combine impressions from feature flags with events from your application, allowing you to measure the efficacy and impact of features.

Environments usually reflect your software development lifecycle, such as dev, QA, staging, and production. We can filter feature flags in a variety of ways, such as traffic received, active compared to killed and last updated. We can filter by traffic type, which we will cover in the video on creating a feature flag, and tags, such as backend or university.

Let us take a look at the UI for feature flags. We can narrow the left nav bar, which gives us the option to pin the list of feature flags. As you can see, it is an intuitive, forms-based interface.

We can choose this feature flag, which is rolling out a new feature for doing course registrations. At the moment, there are two treatments, either you get the new feature, or you do not, in this case based on a random 50/50 flag targeting setup of all users. Otherwise, the feature is dark.

![](/~gitbook/image?url=https%3A%2F%2F1473625385-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FrT2RGHAjtBTaObzchfpb%252Fuploads%252Fgit-blob-74ed894fa87a60dd38f82194aa9904326f05ac87%252Fexample.png%3Falt%3Dmedia%26token%3D21d01bdd-10b0-4f47-8df2-d3a5990fa672&width=768&dpr=3&quality=100&sign=23e6332b88539da19792ee2e21a99e39&sv=3)

Segments allow us to create groups of users or accounts. For example, as we just saw, a list of beta schools. I might also create a list for entitlements, such as an early access group, or QA teams for pre-production testing.

Metrics allow you to take events, such as a user completing an action, in this case approving a grade, or a page load time, or a registration, and associating those events with an impression: was the user exposed to the feature.

The goal is to determine if we are getting the desired outcome for specific features. Did registrations increase, or page load times decrease?

## Compare FME metrics with other toolsDirect link to heading(comparing-fme-metrics-with-other-tools)

Most companies have a variety of tools to count and track user visits and interactions on their web and mobile applications. While it can be helpful to compare the numbers between, say, Harness FME and Google Analytics, it is not unusual or unexpected that the numbers are different.

There can be a number of reasons for this:
- **Sampling**: Tools such as Google Analytics sample data in common configurations, sending a representative subset of the data instead of the entire data set. This results in a potentially dramatic difference in what you see when comparing numbers. Google Analytics will warn you if the data is being sampled. You can configure the precision/speed ratio or reduce the timeframe over which data is sampled to avoid it all together.
- **Filtering**: Many tools allow you to set filtering criteria to include or exclude specific traffic, perhaps blocking internal traffic, spam, bots, excluding time ranges or IP addresses, etc. Make sure to use the same filtering logic across all tools, or at least account for the differences.
- **Time Zones and Time Windows**: Some analytics tools use the user's location while others may default to UTC or some other time zone. This affects the day boundary for reports. Also, the start time of an experiment may not coincide neatly with the output from another tool. Make sure you are looking at the same window of time when comparing data.

Because different attribution logic is used by various tools, it is not uncommon for values of a similar metric to vary by 10-15%. It is important to understand how things like omni-channel conversions are handled. For example, a user may get an impression/treatment on one device, perhaps an ad on a phone, and then convert \(or perform some other tracked action\) from a browser.

When experimenting, Harness FME will from results under certain circumstances. For example, a user that switches targeting rules more than once within the same version of an experiment. This is not a usual circumstance and the number of users excluded for these reasons may be small, but there are cases where the design of a test could cause many users to be excluded because of changing targeting rules more than once.

Go to [Attribution and exclusion](../../feature-management-experimentation/use-fme/release-monitoring/attribution-and-exclusion.md) for details about Harness FME's attribution logic and how it is handled when users change treatments and/or rules within a version.

Implementation on the browser or mobile device can impact the collection of data. This is exacerbated by the relative lack of control over user interaction. Abruptly closing a browser window or a mobile app can impede data from being captured.

Also, content blockers are becoming more common as users seek to avoid ads and more attention is placed on privacy concerns. These blockers can impact a wide range of client-side trackers, not just ads. Depending on what is blocked, they could cause the results computed by various analytic tools to differ.

**Server-side feature flags**

One way to mitigate the issues posed by the lack of control on the client side, and create greater consistency in the user experience, is to move feature flags to a back end service for evaluation. Go to for details.

Moving feature flags to the back-end may exacerbate the difference in counts if content blockers come into play since client-side content blocking does not impact server-side flags.

When using the JavaScript or mobile SDKs, configuration options \(like in the \) can be tuned to ensure you will capture the greatest possible number of impressions and/or events. In particular, the `RefreshRate` can have a significant impact when lowered.

**Why are my impression counts different or missing?**

If you notice that the number of visitors, impressions, or events in Harness FME differs from other tools, or some impressions are missing, here are some common causes and how to address them:
- : Ensure your application waits for the Harness FME SDK to initialize before sending traffic, to avoid losing impression data.
- : Check your implementation for any issues that may prevent impressions from being recorded correctly.
- : On slow network connections, the SDK may not send impressions in a timely manner. Consider strategies to mitigate network latency.
- : Receiving only control treatments can indicate targeting or configuration problems affecting impression counts.

Harness FME has robust data pipelines and attribution logic. If you do find a mismatch in numbers that is greater than the expected variance between tools, we are happy to work with you to troubleshoot the discrepancy. Contact [Harness Support](../../feature-management-experimentation/troubleshooting-and-resources/fme-support.md).

## Get started with Harness FMEDirect link to heading(get-started-with-harness-fme)

If you are new to Harness, review the [Harness platform onboarding guide](../../harness-platform/new-to-harness-platform/get-started.md) and [Harness platform key concepts](../../harness-platform/new-to-harness-platform/overview.md).

### Create an account or join an accountDirect link to heading(create-an-account-or-join-an-account)

We assume you have created an account already, but if not, [sign up](https://app.harness.io/auth/#/signup?module=fme&utm_source=developer_hub&utm_medium=cta&utm_campaign=fme). If your team has an account, an admin can invite you from the users page in admin settings.

### Understand accounts and projectsDirect link to heading(understand-accounts-and-projects)

When you sign up you are sent a link to create an account. We utilize your company name as the account name. This can be changed later in your account's admin settings.

Within this account, you can create multiple projects. Your company should have one account in Harness FME but can have multiple projects within that account. When you first create your account, you will have one project named Default. This project has two environments and one traffic type underneath it. You can rename and edit these environments and traffic types as well as add more.

Each [project](../../feature-management-experimentation/management-and-administration/projects.md) has its own set of environments, SDK API keys, feature flags, segments, metrics, and event types.

### Understand environments, traffic types, and API keysDirect link to heading(understand-environments-traffic-types-and-api-keys)

Environments allow you to manage your feature flags throughout your development lifecycle, from local development to staging and production. When you first create your account, your project is provided with two environments. These two environments are named staging and production, and can be re-named. Go to [Environments](../../feature-management-experimentation/management-and-administration/environments.md) for details about environments.

Each environment is automatically set up with its own API keys. Use these API keys to connect the Harness FME SDK to a specific environment. If you are setting Harness FME up with a server side SDK, be sure to use the server API key type. If you are setting Harness FME up in the browser or on a mobile client, be sure to use the browser API key type. If you are interested in using Harness FME’s public API, create an admin API key type. Go to [API keys](../../feature-management-experimentation/management-and-administration/api-keys.md) for details about API keys.

Use traffic types to identify the customer traffic you are splitting. A traffic type is a particular identifier type for any hierarchy of your customer base. Traffic types in Harness FME are customizable and can be any key you choose to send to Harness FME, i.e. a user ID, team ID, IP address, browser ID, etc. Essentially, any internal database key you are using to track what "customer" means to you. When you first create your account, your project has one traffic type \(user\) but you can create additional like guest or anonymous. Go to [Traffic types](../../feature-management-experimentation/management-and-administration/traffic-types.md) for details about traffic types.

### Feature flag testingDirect link to heading(feature-flag-testing)

Feature flags can be integrated into a variety of testing strategies across the software development lifecycle. In quality assurance and engineering workflows, they support unit, smoke, regression, sanity, and end-to-end testing, along with lifecycle testing, usability testing \(moderated, unmoderated, think-aloud, remote\), A/B testing, benchmark testing, and accessibility checks.
- [**Smoke testing**](https://www.harness.io/blog/differences-between-smoke-testing-and-sanity-testing): A quick validation that critical functionality works before deeper testing begins.
- [**Regression testing**](https://www.harness.io/blog/comparing-smoke-tests-to-regression-tests): Ensures recent changes have not broken existing functionality.
- [**Sanity testing**](https://www.harness.io/blog/differences-between-smoke-testing-and-sanity-testing): A fast check that recent fixes or updates did not disrupt core features.

Teams can also use localhost mode to validate flag behavior in isolation or as part of CI pipelines, and apply flags in both shift-left and shift-right practices. For guidance on incorporating feature flags into these workflows, go to [Creating Unit Tests for Code Using FME SDKs](../../feature-management-experimentation/management-and-administration/api-best-practices/unit-tests.md) and [Using Test Automation in QA](../../feature-management-experimentation/management-and-administration/api-best-practices/test-automation.md).

## SetupDirect link to heading(setup)

To get started with Harness FME:
1. [Install the SDK and set up your account](../../feature-management-experimentation/new-to-fme/get-started/install-the-sdk.md): Learn how to install FME SDKs to control feature flags in your application, and manage your Harness FME account and users.
2. [Create a feature flag and target users](../../feature-management-experimentation/new-to-fme/get-started/create-a-feature-flag.md): Understand how to target your customers using Harness FME feature flags.
3. [Send event data](../../feature-management-experimentation/new-to-fme/get-started/send-event-data.md): Send event data to track usage and behavior in Harness FME.
4. [Create a metric, monitor, and measure impact](../../feature-management-experimentation/new-to-fme/get-started/create-a-metric.md): Measure impact and make data-driven decisions with experimentation.

### Allow Harness FME traffic through your networkDirect link to heading(allow-harness-fme-traffic-through-your-network)

If you use a proxy or firewall and need to allow communication between your internal systems and Harness FME's cloud platform, add the following hostnames to your allowlist. Use the US hostnames unless your account is provisioned in the EU region; in which case, use the EU hostnames instead.

SDK traffic uses [Fastly IPs](https://api.fastly.com/public-ip-list) for both regions.

Not sure which region your account uses? Contact [Harness Support](../../feature-management-experimentation/troubleshooting-and-resources/fme-support.md) to confirm before you configure firewall rules or SDK host overrides.

Service

US hostname

EU hostname

SDK traffic

`sdk.split.io`

`sdk.eu.split.io`

REST API

`api.split.io`

`api.eu.split.io`

Impressions, events, and SDK metrics

`events.split.io`

`events.eu.split.io`

WebSocket streaming authentication

`auth.split.io`

`auth.eu.split.io`

WebSocket streaming

`streaming.split.io`

`streaming.eu.split.io`

CDN

`cdn.split.io`

Telemetry

`telemetry.split.io`

`telemetry.eu.split.io`

**Outbound connections**

If you have on-premise systems that need to integrate with Harness FME, such as a webhook service, you may need IP addresses for outbound connections. Go to [our-ips.split.io](https://our-ips.split.io/) to find those addresses.

You will see entries marked "Active" \(primary region\) and "Passive" \(secondary region\), and traffic types labeled "Inbound" or "Outbound."

![](/~gitbook/image?url=https%3A%2F%2F1473625385-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FrT2RGHAjtBTaObzchfpb%252Fuploads%252Fgit-blob-d93867e0c07147614da6bbd7c4aa534e9a974bb8%252Fips.png%3Falt%3Dmedia&width=300&dpr=3&quality=100&sign=75535d6dbfe5ee8a09bcb7327b93a797&sv=3)

This list may change in the event of a failover. Subscribe to Harness FME's [Status Page](https://status.harness.io/) for updates.

### Configure SDKs for the EU regionDirect link to heading(configure-sdks-for-the-eu-region)

Harness FME SDKs connect to the US hostnames by default. If your account is provisioned in the EU region, override the applicable base URL parameters in your SDK configuration using the EU hostnames from the table above.

Each SDK exposes a different subset of these parameters, covering the SDK, events, authentication, streaming, and telemetry services. The example below shows the override syntax for each SDK; go to that SDK's own configuration reference to confirm the complete list of parameters it exposes before you rely on this for EU data residency.

Go to the [SDKs and infrastructure](../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components.md) to find the full configuration reference for each SDK.

### Email invitesDirect link to heading(email-invites)

Harness FME uses a third-party provider, SendGrid, to send user invitations. If your spam blocker prevents these from being delivered, allow the following IP address: `159.183.44.127`.

For an interactive onboarding experience including further use cases and features like **feature management**, **release monitoring**, and **cloud experimentation**, go to the [**Harness Feature Management & Experimentation self-paced training**](https://university-registration.harness.io/page/fme).

## Further readingDirect link to heading(further-reading)

Additional documentation, blog links, and articles:
- [Testing Redesigned Data Pipelines with Harness FME](https://www.harness.io/blog/testing-pipelines-split)
- [Understanding Different Types of Usability Testing](https://www.harness.io/blog/types-of-usability-testing)
- [Differences Between Smoke Testing and Sanity Testing](https://www.harness.io/blog/differences-between-smoke-testing-and-sanity-testing#feature-flags-and-their-role-in-testing)

## Next stepsDirect link to heading(next-steps)
- Go to [Create a Feature Flag and Target Users](../../feature-management-experimentation/new-to-fme/get-started/create-a-feature-flag.md) to create your first flag.
- Go to [Install the FME SDK](../../feature-management-experimentation/new-to-fme/get-started/install-the-sdk.md) to add the SDK to your application.

| [Previous Key Concepts](../../feature-management-experimentation/new-to-fme/key-concepts.md) | [Next Create a Feature Flag and Target Users](../../feature-management-experimentation/new-to-fme/get-started/create-a-feature-flag.md) |

Last updated 1 month ago

Was this helpful?
```
core: { ... },
urls: {
  sdk: 'https://sdk.eu.split.io/api',
  events: 'https://events.eu.split.io/api',
  auth: 'https://auth.eu.split.io/api',
},
```
```
final ServiceEndpoints serviceEndpoints = ServiceEndpoints.builder()
  .apiEndpoint("https://sdk.eu.split.io/api")
  .eventsEndpoint("https://events.eu.split.io/api")
  .sseAuthServiceEndpoint("https://auth.eu.split.io/api")
  .streamingServiceEndpoint("https://streaming.eu.split.io")
  .telemetryServiceEndpoint("https://telemetry.eu.split.io/api")
  .build();

SplitClientConfig config = SplitClientConfig.builder()
  .serviceEndpoints(serviceEndpoints)
  .build();
```
```javascript
let endpoints: ServiceEndpoints = ServiceEndpoints.builder()
  .set(sdkEndpoint: "https://sdk.eu.split.io/api")
  .set(eventsEndpoint: "https://events.eu.split.io/api")
  .set(authServiceEndpoint: "https://auth.eu.split.io/api")
  .set(telemetryServiceEndpoint: "https://telemetry.eu.split.io/api")
  .build()

let config = SplitClientConfig()
config.serviceEndpoints = endpoints
```
```
SplitClientConfig config = SplitClientConfig.builder()
  .endpoint("https://sdk.eu.split.io", "https://events.eu.split.io")
  .authServiceurl("https_//auth.eu.split.io/api/v2/auth".io)
  .telemetryurl("https_//telemetry.eu.split.io/api/v1".io)
  .build();
```
```
options = {
  base_uri: "https://sdk.eu.split.io/api",
  events_uri: "https://events.eu.split.io/api",
  auth_service_url: "https://auth.eu.split.io/api",
  telemetry_service_url: "https://telemetry.eu.split.io/api",
  streaming_service_url: "https://streaming.eu.split.io"
}
```
```
factory = get_factory(
  API_KEY,
  sdk_api_base_url="https://sdk.eu.split.io/api",
  events_api_base_url="https://events.eu.split.io/api",
  telemetry_api_base_url="https://telemetry.eu.split.io/api"
)
```
```
cfg := conf.Default()
cfg.Advanced.AuthServiceURL = "https://auth.eu.split.io/api"
cfg.Advanced.SdkURL = "https://sdk.eu.split.io/api"
cfg.Advanced.EventsURL = "https://events.eu.split.io/api"
cfg.Advanced.TelemetryServiceURL = "https://telemetry.eu.split.io/api"
```
```
var config = new ConfigurationOptions
{
  Endpoint = "https://sdk.eu.split.io",
  EventsEndpoint = "https://events.eu.split.io",
  AuthServiceURL = "https://auth.eu.split.io/api/v2/auth",
  StreamingServiceURL = "https://streaming.eu.split.io/sse",
  TelemetryServiceURL = "https://telemetry.eu.split.io/api/v1"
};
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In June 2024, [Harness acquired Split](https://www.harness.io/blog/harness-to-acquire-split), now called Harness Feature Management & Experimentation \(FME\). FME combines capabilities for feature delivery and control with built-in tools for measurement and learning, connecting data to every feature release and supporting modern practices such as continuous and progressive delivery.

![](/~gitbook/image?url=https%3A%2F%2F1473625385-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FrT2RGHAjtBTaObzchfpb%252Fuploads%252Fgit-blob-81b169877a6afe1785f8c0cf307532b59905a7e6%252Foverview.png%3Falt%3Dmedia%26token%3D976a9232-3b1f-44c6-969f-1910aa8ecb02&width=768&dpr=3&quality=100&sign=c67844052ec61a0ae68329bb852e703a&sv=3)

**Architected for performance, security, and resilience**

Harness FME is built on a global feature flag and data processing architecture that serves over 50 billion feature flags to more than 2 billion end users daily.
- **Performance:** A streaming architecture pushes changes to SDKs in milliseconds.
- **Security:** SDKs evaluate feature flags locally, so customer data is never sent over the internet.
- **Resilience:** The SaaS app, data platform, and API span multiple data centers, while SDKs cache data locally to handle network interruptions.

The stateless architecture scales to millions of users without performance degradation. FME SDKs reside in your frontend, backend, and mobile apps, making feature flags and targeting decisions locally without sending private user data outside your environment.

### Maturity curveDirect link to heading(maturity-curve)

FME is a product decision platform that helps engineering and product teams deliver software quickly and safely. It provides a unified feature flags and experimentation solution for making data-driven decisions. As teams mature, they can iterate faster, refine functionality, and reduce time to value.

![](/~gitbook/image?url=https%3A%2F%2F1473625385-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FrT2RGHAjtBTaObzchfpb%252Fuploads%252Fgit-blob-0ca63881863f386db5adaccfef4657236d41da80%252Fmaturity-curve.png%3Falt%3Dmedia%26token%3D0d37fc4c-211d-474b-b07a-9fdac7c9ac5e&width=768&dpr=3&quality=100&sign=c8ab3f15e873bed1353f74f1d4ecb228&sv=3)

Feature flags form the basis of the platform, reducing risk in continuous delivery and streamlining development. They allow you to assess application stability before exposing features to users and include safeguards like instant kill switches.

Functional and performance issues are critical concerns for any application. Engineering metrics such as API response time and page load time can be impacted by each feature. FME correlates these KPIs with feature changes, while granular targeting supports phased rollouts.

Releasing faster is only valuable if you are delivering impact. [Experimentation](../../feature-management-experimentation/use-fme/experimentation.md) connects development teams directly to user outcomes. FME’s analytics engine measures how feature changes affect business results.