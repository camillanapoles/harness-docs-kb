---
title: "quick-reference-to-commands"
path: /self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/quick-reference-to-commands.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Retrieve your MongoDB passwordDirect link to heading(retrieve-your-mongodb-password)

To print your MongoDB password to the command line, use `kubectl get secret`:

```bash
kubectl get secret -n <namespace> mongodb-replicaset-chart -o jsonpath={.data.mongodb-root-password} | base64 --decode | awk '{print $1}'
```
### Shell into MongoDBDirect link to heading(shell-into-mongodb)

Use the `kubectl exec` command to start a shell session in the container that runs MongoDB. Modify the command for your MongoDB configuration:

```bash
kubectl exec -it mongodb-replicaset-chart-0 -n <namespace> -- /bin/sh
```
- If the MongoDB replica is SECONDARY, try `mongodb-replicaset-chart-1` or `mongodb-replicaset-chart-2`.
- If the MongoDB replica is PRIMARY, use `admin`:
```
db.auth('admin', <password>)
```
### Shell into TimescaleDBDirect link to heading(shell-into-timescaledb)

Use the following commands to access your installation of TimescaleDB:

Check the name of the TimescaleDB pod.
1. Use the `kubectl exec` command to open a shell session in the TimescaleDB pod:
2. Connect using the default user role:
3. Enter your password and return.

### Shell into postgresDirect link to heading(shell-into-postgres)

Use the `kubectl exec` command to open a shell session in your postgres pod:

| [Previous Network issues](../../../self-managed-enterprise-edition/troubleshooting-and-resources/troubleshooting/network-issues.md) | [Next Monitoring](../../../self-managed-enterprise-edition/troubleshooting-and-resources/monitoring.md) |

Last updated 1 month ago

Was this helpful?
```
kubectl exec -it harness-timescale-0 -n <namespace> -- /bin/sh
```
```bash
psql -U postgres
```
```bash
kubectl exec --stdin --tty postgres-0 -n <namespace> -- /opt/bitnami/scripts/postgresql/entrypoint.sh /bin/bash
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides a short list of commands that are useful for troubleshooting Harness Self-Managed Enterprise Edition.

**NOTE**

Variables are enclosed in angle brackets \(< >\).