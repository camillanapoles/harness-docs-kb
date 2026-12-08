---
title: "objects-disappearing-under-the-cluster-tab-and-a-slow-deck-ui-cluster-page"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/objects-disappearing-under-the-cluster-tab-and-a-slow-deck-ui-cluster-page.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

The objects under Clusters tab disappear after a certain time \(3-6 hours\). In the duration that the cluster data shown in the UI is absent, the Clouddriver pods do not restart. Another symptom is that the Cluster page is slow at updating the pod being updated. The following errors are seen running the caching agents: `WARN 1 --- [utionAction-174] c.n.s.c.cache.LoggingInstrumentation : kubernetes:rr-workflow-.....-3/KubernetesCoreCachingAgent[1/1] completed with one or more failures in 0.378s`

### CauseDirect link to heading(cause)

Caching agents being unable to complete will prevent the cache from being up to date as new deployments are not cached. The output of making a request to `http://:7002/cache/introspection` would be for example like:

```
[
2 {
3  "details": {},
4  "id": "...../CustomKubernetes(DestinationRule)[1/1]",
5  "lastExecutionDurationMs": 413,
6  "lastExecutionStartDate": "2021-08-17 21:44:26.928",
7  "lastExecutionStartMs": 1629150266928,
8  "provider": "kubernetes",
9  "totalAdditions": 0,
10  "totalEvictions": 0
11 },
12 {
13  "details": {},
14  "id": "...../KubernetesCoreCachingAgent[1/1]",
15  "lastExecutionDurationMs": 1934,
16  "lastExecutionStartDate": "2021-08-17 21:44:21.928",
17  "lastExecutionStartMs": 1629150271928,
18  "provider": "kubernetes",
19  "totalAdditions": 121,
20  "totalEvictions": 0
21 },
22 {
23  "details": {},
24  "id": "......KubernetesUnregisteredCustomResourceCachingAgent[1/1]",
25  "lastExecutionDurationMs": 1,
26  "lastExecutionStartDate": "2021-08-17 21:44:19.927",
27  "lastExecutionStartMs": 1629150249927,
28  "provider": "kubernetes",
29  "totalAdditions": 0,
30  "totalEvictions": 0
31 }
```
This endpoint contains statistics about how much time it took for each caching agent to complete. All of them should run under 10 minutes \(successfully\) or data will disappear from UI.

| [Previous Oauth Setup for Github](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/oauth-setup-for-github.md) | [Next Obscuring Last Names in Public Articles and Cases - Internal Users](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/obscuring-last-names-in-public-articles-and-cases-internal-users.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.