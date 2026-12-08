---
title: "key-concepts"
path: /feature-management-experimentation/new-to-fme/key-concepts.md
depth: 2
in_degree: 1
out_degree: 16
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Get Started](../../feature-management-experimentation/new-to-fme/get-started.md) to review the setup path for Harness FME.
- Go to [Create a Feature Flag and Target Users](../../feature-management-experimentation/new-to-fme/get-started/create-a-feature-flag.md) to create your first flag.

| [Previous Start FME in Harness](../../feature-management-experimentation/new-to-fme/split-and-harness.md) | [Next Get Started](../../feature-management-experimentation/new-to-fme/get-started.md) |

Last updated 11 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### What is a feature flag?Direct link to heading(what-is-a-feature-flag)

A feature flag wraps or gates a section of your code, allowing it to be selectively turned on or off remotely with precision, down to the level of an individual user, at any time, without a new code deployment.

Feature flags are the core of feature management: manage flag scheduling, flag sets, and flag lifecycles, and turn on features to specific users or segments. You can tailor access to beta testers and early adopters based on individual IDs, attributes, dependencies, or percentages. Gradually increase the rollout percentage to limit the blast radius of your releases.

In [this book](https://www.harness.io/resources/feature-flags-best-practices), Split CTO Pato Echague and Pete Hodgson explain how to implement feature-flagged software successfully, and offer some tips to developers on how to configure and manage a growing set of feature flags within your product, maintain them over time, manage infrastructure migrations, and more.

#### Decouple your deploy from your feature releaseDirect link to heading(decouple-your-deploy-from-your-feature-release)

Feature flags allow you to decouple your deploy from your release, so your work in progress and new features are deployed in a turned-off state to any environment, which includes production, without impacting your users.

#### Control your release with targeting rulesDirect link to heading(control-your-release-with-targeting-rules)

Once your code is deployed, you can instantly turn on or off features for any individual user, group of users, or percentage of users, by creating or updating targeting rules. This approach facilitates faster software delivery practices with greater safety, including:
- Trunk-based development to reduce time lost merging code branches
- Testing in production to allow dev, QA, and stakeholder review without impacting your users
- Early access or beta testing for a subset of your users in production
- Canary releases and monitored rollouts to limit the blast radius of release incidents
- Instant kill switches to shut off exposure to a feature without rollback or redeploy
- Infrastructure migration without downtime or risk of data loss
- Experimentation and A/B testing to make bigger bets with less risk

### The role of data in Harness FMEDirect link to heading(the-role-of-data-in-harness-fme)

FME provides visibility into your controlled releases by comparing data about feature flag evaluations with data about what happened after those evaluations. The data points that feed those comparisons are impressions and events. The results of those comparisons are called metrics.

This visibility is what powers [Release Monitoring](../../feature-management-experimentation/use-fme/release-monitoring.md): FME detects the impact of each feature on system performance and user behavior, starting with the earliest stage of a gradual rollout. With detection and triage done at the flag level, you can ship more often and with greater confidence.

#### ImpressionsDirect link to heading(impressions)

An impression is a record of a targeting decision made. It is created automatically each time a feature flag is evaluated and contains details about the user or unique key for which the evaluation was performed, the targeting decision, the targeting rule that drove that decision, and a time stamp. Go to the [Impressions](../../feature-management-experimentation/use-fme/feature-management/monitoring-and-analysis/impressions.md) guide for details.

#### EventsDirect link to heading(events)

An event is a record of user or system behavior. Events can be as simple as a page visited, a button clicked, or response time observed, and as complex as a transaction record with a detailed list of properties. An event does not refer to a feature flag. The association between flag evaluations and events is computed for you. An event, associated with a user \(or other unique keys\), arriving after a flag decision for that same unique key, is attributed to that evaluation by FME’s attribution engine.

To be ingested by FME, an event must contain the same user or unique key for which a feature flag evaluation was performed and a time stamp. Events are sent to FME from within your application, either from an existing customer data platform or error subsystem, or with a bulk upload using [Split Admin API](https://docs.split.io/). Numerous events in integrations streamline event ingest for you.

#### MetricsDirect link to heading(metrics)

FME calculates metrics by attributing events to impressions and applying metric definitions to them. A metric definition can be as simple as a count of events per user or as complex as an average of values pulled from an event’s property after filtering those same events by another property.

For example, from a stream of room\_reservation events, calculate the average number of room nights booked for platinum members by examining the room\_nights property after filtering the room\_reservation events to those where the property club\_membership = platinum.

To promote one version of the truth, metrics are defined in a central location, not on a flag-by-flag basis, and all metrics are calculated for all flags. FME lets you elevate any metric your account created to be a key metric for a given feature flag. Then all the remaining metrics are sorted by impact and displayed immediately below the key metrics. This design, unique to FME, avoids blind spots caused by only looking for what you expect to find which automatically surfaces unexpected impacts. Go to the [Metrics](../../feature-management-experimentation/use-fme/release-monitoring/metrics/index.md) guide for details.

#### AlertsDirect link to heading(alerts)

Alerts notify metric stakeholders and the team rolling out a particular feature when a metric threshold has exceeded a rollout or experiment that uses a percentage rollout rule.

Alerts, like the metrics they are based on, are centrally defined once, and then applied to every rollout or experiment automatically. This is another design unique to FME. Our goal is to make learning and safety at speed the default experience, for every rollout. Once you define thresholds for metrics, any future rollout or experiment that exceeds them will fire an alert. When that happens, notifications are sent out, and an alert box is presented on the Targeting and Alerts tabs for the feature flag in question. Go to the guide for details.

### Use FME in your applicationDirect link to heading(using-fme-in-your-application)

Targeting decisions are made locally, in memory, from within your own application code. There is never a reason to send private user data to Harness. The following explains how this is accomplished.

The same evaluations that drive targeting and Release Monitoring also power Cloud Experimentation and Warehouse Native Experimentation. FME turns the impressions and events generated by every evaluation into customizable, centralized, self-serve A/B tests, giving your team actionable data to make rapid, trusted, data-driven decisions.

#### FME SDKsDirect link to heading(fme-sdks)

To use Harness FME, include and initialize one of FME SDKs in your application. Once the SDK is initialized, targeting rules are retrieved from a nearby content delivery network \(CDN\) node, cached inside your code, and updated in real-time in milliseconds using a streaming architecture.

As needed, your application makes a just-in-time call to the FME SDK in local memory, passing the feature flag name, the userId or unique key, and optionally, a map of user or session attributes. The response is returned instantly, with no need for a network call. After the evaluation is performed, the SDK asynchronously returns an impression record to Harness.

Go to [SDKs and Customer-Deployed Components](../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components.md) for details.

#### Split EvaluatorDirect link to heading(split-evaluator)

As an alternative to using FME SDKs, you can make REST API calls to a Split Evaluator hosted inside your own infrastructure. Like the SDK, this method never requires you to send private user data to the Harness network. The evaluator makes it possible to operate from within languages that do not yet have a published FME SDK and should only be used in that case. Go to the [Split Evaluator](../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/customer-deployed-components/split-evaluator.md) guide for details.

### FME's structureDirect link to heading(fmes-structure)

Harness FME is architected to support teams and organizations of any size, from a single developer to multiple value-stream enterprises. Take a moment to familiarize yourself with the concepts of your Harness account, project, environment, and objects, e.g., users, user groups, tags, traffic types, feature flags, segments, and metrics.

![](/~gitbook/image?url=https%3A%2F%2F1473625385-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FrT2RGHAjtBTaObzchfpb%252Fuploads%252Fgit-blob-f0939b295661f86af5e389d78c23e0c340ffc781%252FScreenshot%25202026-08-04%2520at%252016.56.44.png%3Falt%3Dmedia&width=768&dpr=3&quality=100&sign=75a7ba56a4e7941d8524a5589effccd8&sv=3)

**NOTE: SPLIT LEGACY SETTINGS LOCATIONS**

Post migration to app.harness.io, Split legacy Project permissions, Change permissions and Data export permissions \(marked in purple above\) will move out of their current locations and into Harness RBAC management. The first to move will be Project permissions in "part one" of the migration. Environment-level change and data export permissions will move in "part two" of the migration.

New Admin API Key creation and management will move to Harness Service Accounts. Existing Split legacy Admin API Keys will continue to operate until revoked in the Split legacy location.

#### AccountDirect link to heading(account)

Your company has one Harness account. Your account is the highest level container. Harness FME support may ask you for your account ID to speed troubleshooting. You will find your account ID in the URL for every page you visit in Harness.

#### UsersDirect link to heading(users)

A Harness user is someone with access to the Harness user interface. Administrators can invite new users to Harness. All paid plans include SSO for user authentication and can support either invites or just in time provisioning.

#### User groupsDirect link to heading(user-groups)

A group is a convenient way to manage a collection of users in your account. You can use groups to grant administrative controls and grant environment, feature flag, or segment-level controls. Go to the [Manage user groups](../../feature-management-experimentation/management-and-administration/groups.md) guide for details.

#### ProjectsDirect link to heading(projects)

Projects provide separation or partitioning of work to reduce clutter or to enforce security. All accounts have at least one project. Use multiple projects only when you want to deliberately separate the work of different teams, product lines, or areas of work from each other. By design, objects within FME are not meant to be shared or moved across projects. Go to the [Projects](../../feature-management-experimentation/management-and-administration/projects.md) guide for details.

#### EnvironmentDirect link to heading(environment)

Within each project, you may have multiple environments, such as development, staging, and production. Go to the [Environments](../../feature-management-experimentation/management-and-administration/environments.md) guide for details.

#### Feature flagsDirect link to heading(feature-flags)

Feature flags are created at the project level where you specify the feature flag name, traffic type, owners, and description. Targeting rules are then created and managed at the environment level as part of the feature flag definition. Go to the [Feature flag management](../../feature-management-experimentation/use-fme/feature-management/setup/create-a-feature-flag.md) guide for details.

#### Targeting ruleDirect link to heading(targeting-rule)

Targeting rules for each feature flag are created at the environment level. For example, this supports one set of rules in your staging environment and another in production. Rules may be based on user or device attributes, membership in a segment, a percentage of a randomly distributed population, a list of individually specified user or unique key targets, or any combination of the above.

#### SegmentDirect link to heading(segment)

A segment is a list of users or unique keys for targeting purposes. Segments are created at the environment level. Go to the [Segments](../../feature-management-experimentation/use-fme/feature-management/targeting/segments.md) guide for details.

#### Traffic typeDirect link to heading(traffic-type)

Targeting decisions are made on a per-user or per unique key basis, but what are the available types of unique keys you intend to target? These are your traffic types, and you can define up to ten unique key types at the project level.

For feature flags that make decisions or observe metrics at the userId level, the traffic type should be user. If decisions and observations are based on account membership \(to facilitate all users for a particular customer being treated the same, for instance\), the traffic type should be account. Other common types are anonymous and device, but you have total flexibility in employing different traffic types. Go to the [Traffic type](../../feature-management-experimentation/management-and-administration/traffic-types.md) guide for details.

#### TagDirect link to heading(tag)

Use tags to organize and filter feature flags, segments, and metrics across the Harness user interface. Because they allow you to filter items in lists, they are a great way to filter by team, epic, layer of system \(front-end vs back-end\), or any other. Go to the [Tags](../../feature-management-experimentation/management-and-administration/tags.md) guide for details on how to use them.

#### StatusesDirect link to heading(statuses)

Statuses provide a way for teams to indicate which stage of a release or rollout a feature is in at any given moment, and as a way for teammates to filter their feature flags to see only features in a particular stage of the internal release process. There is a fixed list of status types. Go to the [Use statuses](../../feature-management-experimentation/use-fme/feature-management/setup/assign-flag-status.md) guide for details.