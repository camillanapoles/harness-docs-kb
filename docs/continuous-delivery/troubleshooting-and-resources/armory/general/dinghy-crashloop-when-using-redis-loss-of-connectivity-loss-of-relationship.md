---
title: "dinghy-crashloop-when-using-redis-loss-of-connectivity-loss-of-relationship"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-crashloop-when-using-redis-loss-of-connectivity-loss-of-relationship.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

As per Armory Documentation, Dinghy can use Redis to store relationships, and it is recommended that Admins consider a separate, external Redis with appropriate backups and redundancy. Source: [https://docs.armory.io/armory-enterprise/armory-admin/dinghy-enable/\#configuring-redis](https://docs.armory.io/armory-enterprise/armory-admin/dinghy-enable/#configuring-redis) If Redis were to go down, Dinghy would go into CrashLoop, being unable to connect to the Redis server. `time="2022-07-27T23:38:48Z" level=fatal msg="Redis Server at redis://armory-test-001.iwdfo7.0001.usw1.cache.amazonaws.com could not be contacted: dial tcp: lookup armory-test-redis-001.iwdfo7.0001.usw1.cache.amazonaws.com on 10.100.0.10:53: no such host"`

### CauseDirect link to heading(cause)

As Dinghy uses Redis to provide caching of its services, connection to Redis is essential to its functionality and health. Should the connection break, Dinghy will throw errors resulting from the lack of connectivity.

| [Previous Dinghy Crashing for Customers using 2.24\+ when customers are using a Custom Endpoint](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-crashing-for-customers-using-2-24-plus-when-customers-are-using-a-custom-endpoint.md) | [Next Dinghy Fails to Create Pipelines in Armory 2.19.8 and Prior](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-fails-to-create-pipelines-in-armory-2-19-8-and-prior.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.