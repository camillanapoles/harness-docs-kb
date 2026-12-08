---
title: "split-to-harness"
path: /feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/migrate-from-split-to-harness/split-to-harness.md
depth: 4
in_degree: 5
out_degree: 7
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [30 Seconds to Confidence: How Your Migration Will Work](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/migrate-from-split-to-harness/how-it-works.md) to review how the migration proceeds.
- Go to [Account Migrated to Harness](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/migrate-from-split-to-harness/migrated-account.md) to find out what to expect after your account is migrated.

| [Previous Migrate From Split To Harness](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/migrate-from-split-to-harness.md) | [Next How Your Migration Will Work](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/migrate-from-split-to-harness/how-it-works.md) |

Last updated 25 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### OverviewDirect link to heading(overview)

In September 2024, the Split leadership team, now leading Harness's Feature Management & Experimentation business unit, shared a plan to integrate Split with the Harness Platform.

The integration will fulfill key promises:
- **Minimal Effort**: Little to no work required from your team.
- **No Downtime**: Your production applications remain uninterrupted.
- **Immediate Benefits**: New features available from day one.

### Three-Point SummaryDirect link to heading(three-point-summary)

The migration comes down to three points:
1. **Front-End URL Changes, User Flows Remain**
  - On your migration day, Split’s front-end interface will move from `app.split.io` to `app.harness.io`.
  - No Retraining for Users: User tasks stay the same.
  - Changes for Admins: Guides will assist with the transition.
2. **Back-End Stays the Same: No Developer Updates Needed**
  - Split’s back-end infrastructure remains unchanged.
  - No Code Changes Related to SDKs Required: Your developers won’t need to modify any application code interacting with Split SDKs, feature flags, or events.
  - Optional Infrastructure Unchanged: No updates for Split Proxy, Split Synchronizer, or Split Evaluator.
  - Back-end integrations \(i.e. S3, Segment, mParticle, etc.\) will be served from the same back-end after the new Harness front-end is activated for your account. They will not need reconfiguring.
3. **Harness Handles Migration Steps, with Two Exceptions**
  - SSO Configuration: You need to set up a new SSO connection to Harness \(if you use SSO\).
  - Admin API Script Updates: Update automation scripts for any of the 5 affected endpoints.

### Next Steps for UsersDirect link to heading(next-steps-for-users)

Complete the following steps before and after your migration:
- Know Your Migration Window: Your administrator will know which week your migration will take place in. Watch for in-app banner updates as well.
- Watch the [Video Preview](https://youtu.be/Mx4nux9hd2A): Preview the similar user experience, with new read-only settings screens for non-admins.

### Next Steps for AdministratorsDirect link to heading(next-steps-for-administrators)

Complete the following steps to prepare your organization:
- Watch [30 Seconds to Confidence: How Your Migration Will Work](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/migrate-from-split-to-harness/how-it-works.md) \(to see why there will be no downtime for your applications\).
- Identify which of the three scenarios below apply to you \(and plan to take action if needed\).
- Keep an eye out for migration date updates by email and in-app banner notifications.

#### Scenario One: Do You Use Management Screens?Direct link to heading(scenario-one-do-you-use-management-screens)

Review the following task for this scenario:
- Task: Learn to use new screens for managing users, groups, projects, permissions, or API keys.
- Resource: Access the [RBAC for Split Admins](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/administering-migrated-account.md) migration guide.
 - Compare Split and Harness admin screens side-by-side.
 - Watch short interactive and written step-by-step guides designed to quickly get you up to speed with tasks such as adding users, creating and editing groups, etc.
- Future Update: Environment-level Permissions will move out of FME Settings and into Harness RBAC management. We will update the Before and After Guides at that time.

#### Scenario Two: Do You Access Split via SSO?Direct link to heading(scenario-two-do-you-access-split-via-sso)
- Task: create a new SSO Connection at least one week before migration.
- Resource: Access the [SSO for Split Admins](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/sso-for-admins.md) migration guide.
- By April 4th, 2025: Harness account invites were sent to all Split Administrators
 - Task Detail: Accept your invite by resetting your password.
 - Task Detail: Coordinate with your IT team to configure SSO.

#### Scenario Three: Has Your Organization Automated Tasks With the Split Admin API?Direct link to heading(scenario-three-has-your-organization-automated-tasks-with-the-split-admin-api)
- Task: Update scripts if using one of the 5 impacted Split Admin API endpoints.
- Resource: Access the [API for Split Admins](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/api-for-split-admins.md) migration guide. This guide includes ready-to-run API examples in Postman.
- Usage Data: To learn if your organization has recently used any of the 5 impacted endpoints, look for the emails below and read [Admin API Updates](../../../../feature-management-experimentation/troubleshooting-and-resources/split-to-harness-migration/migrate-from-split-to-harness/api-updates.md).
 - February 21st, 2025: "Follow-Up: Changes to Split Admin API Endpoints & Migration to Harness."
 - February 27th, 2025: "Updated 2/27/25: Follow-Up: Changes to Split Admin API Endpoints & Migration to Harness."

### Our Promise To YouDirect link to heading(our-promise-to-you)

This integration enhances Split with Harness's core platform features. With over 1,000 fellow team members, we are accelerating the roadmap and excited to deliver new role-based access control on your migration day.

For questions about what we are planning next, refer to the for Feature Management & Experimentation or ask your Harness representative.

### We Value Your FeedbackDirect link to heading(we-value-your-feedback)

We welcome your questions and concerns about changes. Reach out to your Harness contact or email support@split.io.