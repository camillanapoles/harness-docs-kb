---
title: "editing-application-permissions-yields-an-error-cannot-read-property-label-of-undefined"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/editing-application-permissions-yields-an-error-cannot-read-property-label-of-undefined.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When trying to edit the application config and provide permissions to user by going to the application -> selecting config -> edit the application attribute -> permissions -> add user. However, the user permission cannot be added and the following error message is seen: Cannot read property 'label' of undefined TypeError: Cannot read property 'label' of undefined at https://... at Array.map \(\) at PermissionsConfigurer\_PermissionsConfigurer.render \(https://......\) at gi \(https://.....\) at fi \(https://.....\) at Rj \(https://.....\) at Qj \(https://....\) at Kj \(https://....\) at yj \(https://......\) The UI shows the following: "Oh dear, something has gone wrong"

### CauseDirect link to heading(cause)

This error is related to the following issue:[https://github.com/spinnaker/spinnaker/issues/5986\#issuecomment-686650114](https://github.com/spinnaker/spinnaker/issues/5986#issuecomment-686650114)This issue is caused by a group is set up twice with different permissions.

| [Previous ECS- Supporting EphemeralStorage in Fargate](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ecs-supporting-ephemeralstorage-in-fargate.md) | [Next Emoji in REDIS Database error when Migrating from REDIS to MySQL](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/emoji-in-redis-database-error-when-migrating-from-redis-to-mysql.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.