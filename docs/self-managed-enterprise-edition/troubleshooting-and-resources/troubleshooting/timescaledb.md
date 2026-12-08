---
title: "timescaledb"
path: /self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/timescaledb.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
## OverviewDirect link to heading(overview)

This document explains how to disable the readinessProbe in the TimescaleDB Helm chart. The readinessProbe is used by Kubernetes to determine when a pod is ready to serve traffic, but there might be scenarios where you need to disable it.

## Default configurationDirect link to heading(default-configuration)

By default, the TimescaleDB chart has readinessProbe enabled with the following configuration in `values.yaml`:

```
readinessProbe:
 enabled: true
 initialDelaySeconds: 5
 periodSeconds: 30
 timeoutSeconds: 5
 failureThreshold: 6
 successThreshold: 1
```
When enabled, this probe runs the `pg_isready` command to check if the PostgreSQL database is ready to accept connections.

## How to disable ReadinessProbeDirect link to heading(how-to-disable-readinessprobe)

To disable the readinessProbe, do the following:
1. Update your override file with the following content:

## Understand the StatefulSet deadlock scenarioDirect link to heading(understanding-the-statefulset-deadlock-scenario)

A common issue with TimescaleDB in a StatefulSet configuration is a potential deadlock scenario during initialization. This scenario occurs as follows:
1. The TimescaleDB StatefulSet has `podManagementPolicy: OrderedReady` \(default configuration\).
2. With OrderedReady policy, Kubernetes creates pods sequentially, starting with pod-0 \(timescaledb-0\).
3. Pod-0 starts, but the readinessProbe fails because:
  - It is trying to establish itself as the master, but cannot complete initialization
  - Or, it is expecting to find an existing master to connect to as a replica, but no master exists yet
4. Because pod-0 never passes its readinessProbe, Kubernetes blocks the creation of pod-1.
5. This creates a deadlock: pod-0 cannot become ready without a master, but no other pods can start to potentially become the master.

### Why this happensDirect link to heading(why-this-happens)

This situation commonly occurs when:
- A cluster is being initialized for the first time
- A cluster is restarting after all pods were terminated
- The persistent volumes contain data that confuses the initial leader election process

### How disabling ReadinessProbe helpsDirect link to heading(how-disabling-readinessprobe-helps)

Disabling the readinessProbe temporarily allows all pods to start, regardless of their actual readiness state. This gives the Patroni clustering system \(which manages TimescaleDB high availability\) the chance to perform proper leader election among all available instances.

Once the cluster is established with a proper master-replica relationship, you can re-enable the readinessProbe for normal operation.

### Alternative solutionDirect link to heading(alternative-solution)

As an alternative to disabling the readinessProbe, you can change the pod management policy:
1. **Using Parallel Pod Management**: Change the `podManagementPolicy` to `Parallel` to allow all pods to start simultaneously:

| [Previous Check MongoDB health](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/check-mongodb-health.md) | [Next Helm installation failure](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/helm-install-failure.md) |

Last updated 1 month ago

Was this helpful?
```
platform:
 bootstrap:
  database:
   timescaledb:
    readinessProbe:
     enabled: false
```
```
podManagementPolicy: Parallel
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### Before you beginDirect link to heading(before-you-begin)

Confirm you are seeing a StatefulSet deadlock or readinessProbe failure before you apply the workaround below.