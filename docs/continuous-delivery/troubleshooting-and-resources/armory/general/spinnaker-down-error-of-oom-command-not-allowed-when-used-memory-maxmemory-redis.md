---
title: "spinnaker-down-error-of-oom-command-not-allowed-when-used-memory-maxmemory-redis"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-down-error-of-oom-command-not-allowed-when-used-memory-maxmemory-redis.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

The Spinnaker environment is down and unaccessible, and comes with the Redis error as following: `{"timestamp":1601481892xxx,"status":500,"error":"Internal Server Error","message":"OOM command not allowed when used memory > 'maxmemory'.; nested exception is redis.clients.jedis.exceptions.JedisDataException: OOM command not allowed when used memory > 'maxmemory'."}`

### CauseDirect link to heading(cause)

The **O**`O`**M command not allowed when used memory > ‘maxmemory’** error means that Redis was configured with a memory limit and that particular limit was reached.In other words: its memory is full, it can’t store any new data.

| [Previous Spinnaker does not properly clean up old artifacts and resources when redeploying](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-does-not-properly-clean-up-old-artifacts-and-resources-when-redeploying.md) | [Next Spinnaker Fails to Deploy to Google AppEngine Flex Due to Name Being Too Long](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spinnaker-fails-to-deploy-to-google-appengine-flex-due-to-name-being-too-long.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.