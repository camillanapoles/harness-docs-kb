---
title: "configure-external-databases"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/configure-external-databases.md
depth: 4
in_degree: 5
out_degree: 8
images_b64: 0
---
### Benefits of an external databaseDirect link to heading(benefits-of-an-external-database)

Below are some of the benefits of using an external database:
- High availability
- [Disaster recovery](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/set-up-disaster-recovery.md)
- No maintenance downtime
- Secondary read support \(read scaling\)

### SetupDirect link to heading(setup)

The specific steps and procedures to set up an external database with Harness vary, depending on the version and your specific deployment environment. It is always best to refer to the official Harness documentation and consult support resources for the most up-to-date and accurate information regarding database configuration for production-ready deployments.

### Database optionsDirect link to heading(database-options)

You can configure any of the following external databases with Harness Self-Managed Enterprise Edition:
- [Cloud-based MongoDB](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/mongo-db/use-an-external-mongodb-database.md)
- [Self-managed MongoDB](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/mongo-db/use-an-external-self-managed-mongodb.md)
- [Self-managed PostgreSQL](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/postgresql/use-an-external-postgres-database.md)
- [Self-managed Redis](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/redis/use-an-external-redis-database.md)
- [Self-managed TimescaleDB](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/timescaledb/use-an-external-sm-timescaledb.md)

| [Previous External databases](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db.md) | [Next MongoDB](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration/external-db/mongo-db.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

By default, Harness Self-Managed Enterprise Edition uses an embedded database, which is sufficient for evaluation or small to medium scale deployments. However, as your deployment scales and becomes critical for your organization, it is essential to switch to a more robust external database solution.

Harness supports multiple databases when you deploy Harness Self-Managed Enterprise Edition. To use an external database with Harness, you must install and configure the database software as a self-managed or cloud-based solution. Once your external database is set up, you can then configure Harness to connect to it. This involves specifying the database connection properties, such as the database URL, username, and password.