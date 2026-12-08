---
title: "Observability Configuration"
path: /web-application-and-api-protection/installation/tracing-agent/language-agents/python-agent.md
depth: 4
in_degree: 4
out_degree: 3
images_b64: 0
---
# Observability Configuration
service_name: "blocking-python-svc"
reporting:
endpoint: http://agent.traceableai # update to point to your deployed traceable-agent
# Blocking Configuration
opa:
endpoint: http://agent.traceableai # update to point to your deployed traceable-agent
blocking_config:
enabled: false
remote_config:
endpoint: agent.traceableai:5441 # update to point to your deployed traceable-agent
```
```
export TA_CONFIG_FILE=./config.yaml
```
```
export DJANGO_SETTINGS_MODULE="<project-name>.settings"
```
```
export TA_SERVICE_NAME="example-service-name"
export TA_REPORTING_ENDPOINT="<http://hostname>"
export TA_REPORTING_TRACE_REPORTER_TYPE="OTLP"
export TA_BLOCKING_CONFIG_ENABLED=true
export TA_BLOCKING_CONFIG_EVALUATE_BODY=true
export TA_BLOCKING_CONFIG_MODSECURITY_ENABLED=TRUE
export TA_OPA_ENDPOINT=http://agent.traceableai
export TA_BLOCKING_CONFIG_REMOTE_CONFIG_ENDPOINT=agent.traceableai:5441
```
```
traceableai-instrument python app.py
```
```
traceableai-instrument flask run
```
```
TA_CONFIG_FILE=./config.yaml traceableai-instrument flask run
```
```bash
traceableai-instrument gunicorn --workers=2 test:app
```
```python
# gunicorn_config.py
import traceableai

def post_fork(server, worker):
traceableai.post_fork(server, worker)
```
```bash
traceableai-instrument gunicorn -w 5 -b 0.0.0.0:5000 wsgi:app -c gunicorn_config.py
```
```python
from traceableai.agent import Agent

...

agent = Agent() # initialize the agent
# .instrument() will instrument all available libraries
agent.instrument()

# if you are using flask, you must pass your app instance to the instrument call
agent.instrument(your_flask_app)
agent.add_traceable_filter() # Adds the traceableai blocking filter
...
```
```
python app.py
```
```
flask run
```
```bash
pip install traceable-agent --upgrade
```
```
pip uninstall traceable-agent
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Traceable's Python tracing agent is a lightweight, in-app agent designed to monitor and collect telemetry data from Python applications seamlessly. It captures detailed information about incoming requests, application behavior, and API interactions within your Python application. This data is then sent to the Traceable platform agent, which processes it and forwards it to Traceable's SaaS platform for advanced analysis and actionable insights.

This documentation provides a comprehensive guide to deploying, verifying, troubleshooting, upgrading, and uninstalling the Python tracing agent to ensure seamless integration and operation in your environment.
The flow is as follows:
- **Incoming Requests** are intercepted by the Python tracing agent embedded in your application.
- Traced data is sent from the **Language Agent** to the **Platform Agent** within your environment.
- The **Platform Agent** sends this enriched data to **Traceable's SaaS platform** for further analysis.
* * *

## Before you beginDirect link to heading(before-you-begin)

Make a note of the following points before you proceed with the deployment:
- Make sure that Traceable's platform agent is already installed. Go to [Platform agent](../../../../web-application-and-api-protection/installation/platform-agent.md) for details.
- Note the address of the platform agent, as it is configured as an endpoint in the deployment process.
- Choose a service name by which you would like your Python application to be identified in the Traceable platform.
- Traceable supports Python 3.6\+

### Support for request blockingDirect link to heading(support-for-request-blocking)

Traceable provides request-blocking support on the following operating system versions. You can install the Traceable Python agent on other operating systems and continue to collect telemetry data. However, request blocking is not supported on any other operating system.
- Debian 10\+
- Ubuntu 18.04\+
- Amazon Linux 2\+
- CentOS 7\+
- Alpine 3.9 and later - While using Traceable's Python agent on Alpine, make sure to install two additional system dependencies as mentioned below:
 ```
 apk add --no-cache build-base linux-headers
 ```
### Support matrixDirect link to heading(support-matrix)

**Module/Framework**

**Description**

**Python Versions Tested/Supported**

[flask](https://flask.palletsprojects.com/en/1.1.x/api)

A micro web framework.

1.\* and 2.\*

[django](https://www.djangoproject.com/)

A python web framework.

1.10 and later

[grpc](https://grpc.github.io/grpc/python/)

Python GRPC library.

1.27 and later

[mysql-connector](https://dev.mysql.com/doc/connector-python/en/)

Python MySQL database client library.

8.\*

[psycopg2/postgresql](https://www.psycopg.org/docs/)

Python Postgresql database client library.

2.7.3.1 and later

[requests](https://docs.python-requests.org/en/master/)

Python HTTP client library.

2.\*

[aiohttp](https://docs.aiohttp.org/en/stable/)

Python async HTTP client library.

3.\*
* * *

## Deployment processDirect link to heading(deployment-process)

The Python agent deployment process has three parts:
1. **Installation**: Install Python tracing agent using pip.
2. **Configuration**: Configuration can be done using one of the following options:
  - YAML
  - Environment variable
  - Code-based
3. **Instrumentation**: You can instrument the Python tracing agent using one of the two instrumentation options:
  - **Auto instrumentation** - Auto Instrumentation option requires zero code for installation.
  - **Manual instrumentation** - The manual instrumentation option requires minimal code for installation.

Traceable recommends using Auto instrumentation for most cases because it keeps the instrumentation logic and your application logic separate. However, if you want more granular control over how the Python agent gets initialized, you can choose the manual installation method.
* * *

## InstallationDirect link to heading(installation)

You can install Traceable's Python tracing agent using pip. Enter the following command:

The pre-compiled blocking module installation is dependent on the version.
* * *

## ConfigurationDirect link to heading(configuration)

### Option 1: YAMLDirect link to heading(option-1-yaml)

Create a file named `config.yaml` with a `service_name`. The python application is identified by the `service_name` in the Traceable Dashboard. Following is a sample `config.yaml` file. Change the `endpoint` configuration to point to your deployed Traceable platform agent.

In the above `config.yaml`, the `blocking_config`\* *is set as*`false`*. If you wish to enable blocking, set* `blocking_config` \*as `true` and restart your application

Initialize an environment variable which points to the location of the configuration file. This environment variable will be automatically detected by the Traceable python agent.

If you have a django app deployed in gunicorn, set the following environment variable:

### Option 2: Environment variablesDirect link to heading(option-2-environment-variables)

Following is a list of environment variables that you can configure.

Environment variables take precedence over values set in `config.yaml` file.

Go to for further details.
* * *

## Auto instrumentationDirect link to heading(auto-instrumentation)

To auto-instrument your application with Traceable's tracing agent, prefix your startup command with `traceableai-instrument`. For example:

### PythonDirect link to heading(python)

For Python, enter the following command:

### flask CLIDirect link to heading(flask-cli)

If you are using flask CLI, enter the following command:

If you are using a `config.yaml`, you can set the config file as follows:

### gunicornDirect link to heading(gunicorn)

If you are using gunicorn, you can prepend your gunicorn startup command. For example:

#### Auto instrumentation with pre-fork web serversDirect link to heading(auto-instrumentation-with-pre-fork-web-servers)

If you are using gunicorn or other pre-fork Web servers, then as per a known limitation of a deadlock, Python 3.6 spans are not exported. Make a note of the following:
- If you are using Python 3.7 or later, forked Web server is also instrumented automatically.
- If you are using Python 3.6, the following is a gunicorn example. Add the following code snippet to the gunicorn configuration file, or create one if you are not already using a configuration file.
 ActionScript
 Next, reference the configuration file in your gunicorn launch command, for example:
 ActionScript
* * *

## Manual instrumentationDirect link to heading(manual-instrumentation)

To use manual instrumentation, you have to make some modifications to your application's entry file. For example:

### StartupDirect link to heading(startup)

Start your application by entering the following command:

Or, if you are using the flask CLI, then enter the following command:
* * *

## TroubleshootingDirect link to heading(troubleshooting)

If you do not see any data in Traceable's platform after a few minutes:
1. Make sure that there is load on the instrumented Python application.
2. Check whether Traceable's platform agent has the correct agent token configured. You can copy the agent token by logging into your Traceable platform and navigating to **Settings** → **Account →** **Agent token**.
3. Check the Traceable platform agent logs for any connectivity issues or errors. You can view the logs by navigating to `/var/traceable/log/`.
4. Check the Python tracing agent logs for any connectivity issues or errors. You will have to change the log level to `DEBUG` by setting, `ENV TA_LOG_LEVEL DEBUG`, and restarting the application. For example, in the case of a K8s application, you can configure this in the `dockerfile`.

If you need further assistance, reach out to [Traceable support](https://support.traceable.ai/hc/en-us).
* * *

## UpgradeDirect link to heading(upgrade)

Enter the following command to upgrade to the latest version of Traceable's tracing agentx. Make sure that the current configuration files and environment variables are not changed before you run the `upgrade` command:
* * *

## UninstallDirect link to heading(uninstall)

To uninstall the tracing agent, enter the following command:

| [Previous.NET agent](../../../../web-application-and-api-protection/installation/tracing-agent/language-agents/net-agent.md) | [Next Ruby agent](../../../../web-application-and-api-protection/installation/tracing-agent/language-agents/ruby-agent.md) |

Last updated 1 month ago

Was this helpful?
```
pip install traceable-agent
```
```