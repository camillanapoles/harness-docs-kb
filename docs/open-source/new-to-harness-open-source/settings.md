---
title: "settings"
path: /open-source/new-to-harness-open-source/settings.md
depth: 2
in_degree: 3
out_degree: 3
images_b64: 0
---
### GITNESS\CI\CONTAINER\NETWORKSDirect link to heading(gitnesscicontainernetworks)

Optional comma separated list of Docker networks that are attached to every pipeline step.

Harness Open Source creates a temporary Docker network for steps during pipeline execution. Attach additional Docker networks to all steps in your pipelines by setting this variable.

When setting this variable, must also be set based on the container name.

```
GITNESS_CI_CONTAINER_NETWORKS=networkA,networkB
```
### GITNESS\CI\PARALLEL\WORKERSDirect link to heading(gitnessciparallelworkers)

Optional number of parallel workers. Each worker can run a single pipeline.

The default value is `2`.

### GITNESS\DATABASE\DATASOURCEDirect link to heading(gitnessdatabasedatasource)

Set the database connection string.

The default value is the sqlite database file.

If you configure Harness Open Source to use your own [Postgres database](../../open-source/new-to-harness-open-source/how-to-use-postgres.md), you must set the connection string according to your Postgres server configuration. This can be a URI or a series of key-value pairs, for example:

For more information, go to the [Postgres driver documentation](https://www.postgresql.org/docs/current/libpq-connect.md#LIBPQ-CONNSTRING).

### GITNESS\DATABASE\DRIVERDirect link to heading(gitnessdatabasedriver)

Set the database driver name.

The default value is the sqlite3 driver.

If you configure Harness Open Source to use your own [Postgres database](../../open-source/new-to-harness-open-source/how-to-use-postgres.md), you must set the database driver to `postgres`.

### GITNESS\DEBUGDirect link to heading(gitnessdebug)

Set DEBUG log level.

The default value is `false`.

### GITNESS\ENCRYPTER\MIXED\CONTENTDirect link to heading(gitnessencryptermixedcontent)

If set to `true`, existing secrets stored in plaintext are fully supported, **even if** **is provided and new secrets are stored encrypted.**

### GITNESS\ENCRYPTER\SECRETDirect link to heading(gitnessencryptersecret)

The secret used to encrypt secrets in the database. **If no value is provided, data is stored in plaintext.**
1. Create an encryption key:
2. Provide the encryption key to Harness Open Source:

This only impacts newly created secrets, existing secrets are not migrated. If this value is changed, all values encrypted with the previous secret will fail decryption.

### GITNESS\GRACEFUL\SHUTDOWN\TIMEDirect link to heading(gitnessgracefulshutdowntime)

The max time the service is waiting for its components to complete any ongoing operations before shutting down.

The default is 300 seconds.

### GITNESS\HTTP\PORTDirect link to heading(gitnesshttpport)

The port on which the system listens for incoming calls.

The default port is `3000`.

### GITNESS\PRINCIPAL\ADMIN\EMAILDirect link to heading(gitnessprincipaladminemail)

Enable the **Admin** user with the email specified. When setting this variable, must also be set.

### GITNESS\PRINCIPAL\ADMIN\PASSWORDDirect link to heading(gitnessprincipaladminpassword)

Enable the **Admin** user with the password specified. When setting this variable, must also be set.

### GITNESS\TOKEN\COOKIE\NAMEDirect link to heading(gitnesstokencookiename)

The name of the cookie that is generated for UI during login/signup which contains the JWT.

The default value is `token`.

### GITNESS\TOKEN\EXPIREDirect link to heading(gitnesstokenexpire)

The validity time of session tokens that are generated during user login/signup.

The default is 720 hours.

### GITNESS\TRACEDirect link to heading(gitnesstrace)

Set TRACE log level.

### GITNESS\URL\APIDirect link to heading(gitnessurlapi)

Used to generate user-facing API URLs.

The default value is `http://$GITNESS_URL_BASE/api`

### GITNESS\URL\BASEDirect link to heading(gitnessurlbase)

Used to generate the default value for all URLs. This allows for a custom DNS address without setting multiple variables.

The default value is `http://localhost:$GITNESS_HTTP_PORT`

### GITNESS\URL\CONTAINERDirect link to heading(gitnessurlcontainer)

Optional endpoint used by pipeline step containers to communicate with Harness Open Source, such as cloning repositories.

This variable is usually set along with .

The default value is `http://host.docker.internal:$GITNESS_HTTP_PORT`

### GITNESS\URL\GITDirect link to heading(gitnessurlgit)

Used to generate user facing git clone URLs for repositories.

The default value is `http://$GITNESS_URL_BASE/git`

### GITNESS\URL\REGISTRYDirect link to heading(gitnessurlregistry)

Set the registry endpoint for your Harness Open Source instance.

The default value is `http://host.docker.internal`.

### GITNESS\URL\UIDirect link to heading(gitnessurlui)

The URL that is used to generate user-facing UI URLs.

The default value is `http://$GITNESS_URL_BASE`

### GITNESS\USER\SIGNUP\ENABLEDDirect link to heading(gitnessusersignupenabled)

Enable user signups.

The default value is `true`.

| [Previous Get Started](../../open-source/new-to-harness-open-source/quick-start.md) | [Next Manage Repositories](../../open-source/use-harness-open-source/repositories-1.md) |

Last updated 2 months ago

Was this helpful?
```
GITNESS_CI_PARALLEL_WORKERS=2
```
```
GITNESS_DATABASE_DATASOURCE=database.sqlite3
```
```php
GITNESS_DATABASE_DATASOURCE=postgres://root:password@1.2.3.4:5432/postgres?sslmode=disable
GITNESS_DATABASE_DATASOURCE="host=1.2.3.4 port=5678 sslmode=disable dbname=gitness user=$USER password=$PASSWORD"
```
```
GITNESS_DATABASE_DRIVER=sqlite3
```
```
GITNESS_DATABASE_DRIVER=postgres
```
```
GITNESS_DEBUG=false
```
```
GITNESS_ENCRYPTER_MIXED_CONTENT=false
```
```bash
$ openssl rand -hex 16
550df36e9620dd842eb06ca37f9e717e
```
```
GITNESS_ENCRYPTER_SECRET=550df36e9620dd842eb06ca37f9e717e
```
```
GITNESS_GRACEFUL_SHUTDOWN_TIME=300s
```
```
GITNESS_HTTP_PORT=3000
```
```perl
GITNESS_PRINCIPAL_ADMIN_EMAIL=mail@example.com
```
```
GITNESS_PRINCIPAL_ADMIN_PASSWORD=correct-horse-battery-staple
```
```
GITNESS_TOKEN_COOKIE_NAME=token
```
```
GITNESS_TOKEN_EXPIRE=720h
```
```
GITNESS_TRACE=false
```
```
GITNESS_URL_API=http://localhost/api
```
```
GITNESS_URL_BASE=http://localhost
```
```
GITNESS_URL_CONTAINER=http://host.docker.internal
```
```
GITNESS_URL_GIT=http://localhost/git
```
```
GITNESS_URL_REGISTRY=http://host.docker.internal
```
```
GITNESS_URL_UI=http://localhost
```
```
GITNESS_USER_SIGNUP_ENABLED=true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure a Harness Open Source instance with the following Docker [environment variables](https://docs.docker.com/compose/environment-variables/set-environment-variables/).

This command starts a Harness Open Source instance and enables the **Admin** account. It disables user registration. The **Admin** account creates all user accounts manually.

```bash
docker run -d \

 -e GITNESS_PRINCIPAL_ADMIN_EMAIL=mail@example.com \

 -e GITNESS_PRINCIPAL_ADMIN_PASSWORD=correct-horse-battery-staple \

 -e GITNESS_USER_SIGNUP_ENABLED=false \

 -p 3000:3000 -p 3022:3022 \

 -v /var/run/docker.sock:/var/run/docker.sock \

 -v /tmp/harness:/data \

 --name opensource \

 --restart always \

 harness/harness
```