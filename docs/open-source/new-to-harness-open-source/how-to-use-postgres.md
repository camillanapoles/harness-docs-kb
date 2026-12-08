---
title: "how-to-use-postgres"
path: /open-source/new-to-harness-open-source/how-to-use-postgres.md
depth: 2
in_degree: 1
out_degree: 1
images_b64: 0
---
## ConfigurationDirect link to heading(configuration)

To configure Harness Open Source to use your Postgres database, set the `GITNESS_DATABASE_DRIVER` and `GITNESS_DATABASE_DATASOURCE` [environment variables](../../open-source/new-to-harness-open-source/settings.md) when you launch your Harness Open Source container.

For example:

```bash
docker run -d \

 -e GITNESS_DATABASE_DRIVER=postgres \

 -e GITNESS_DATABASE_DATASOURCE="host=1.2.3.4 port=5678 sslmode=disable dbname=harness user=$USER password=$PASSWORD" \

 -p 3000:3000 -p 3022:3022 \

 -v /var/run/docker.sock:/var/run/docker.sock \

 -v $HOME/harness:/data \

 --name harness \

 --restart always \

 harness/harness
```
`GITNESS_DATABASE_DRIVER` must be `postgres`.

`GITNESS_DATABASE_DATASOURCE` is the according to your Postgres server configuration. For more information on constructing this string, go to the [Postgres driver documentation](https://www.postgresql.org/docs/current/libpq-connect.md#LIBPQ-CONNSTRING).

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

By default, Harness Open Source writes an [SQLite](https://www.sqlite.org/) database beneath `/data` in the running container.

You can configure Harness Open Source to use an external [Postgres](https://www.postgresql.org/) database.