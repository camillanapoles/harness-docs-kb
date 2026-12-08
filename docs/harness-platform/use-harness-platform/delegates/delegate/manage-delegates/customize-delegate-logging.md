---
title: "This creates a new ConfigMap named custom-logback in a harness-delegate-ng namespace"
path: /harness-platform/use-harness-platform/delegates/delegate/manage-delegates/customize-delegate-logging.md
depth: 5
in_degree: 4
out_degree: 2
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)

After you configure custom delegate logging, review related delegate log information.
| [Previous Build Custom Images \(Dockerfile\)](../../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/build-custom-images-delegate-dockerfile.md) | [Next Configure Metrics and Auto Scale](../../../../../harness-platform/use-harness-platform/delegates/delegate/manage-delegates/delegate-metrics.md) |

Last updated 1 month ago

Was this helpful?
```html
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
  <turboFilter class="io.harness.logging.ExpiringDuplicateMessageFilter">
    <allowedRepetitions>0</allowedRepetitions>
    <cacheSize>300</cacheSize>
    <expireAfterWriteSeconds>3600</expireAfterWriteSeconds>
    <includeMarkers>THROTTLED</includeMarkers>
  </turboFilter>

  <statusListener class="ch.qos.logback.core.status.NopStatusListener"/>

  <conversionRule conversionWord="version" converterClass="io.harness.logging.VersionConverter"/>
  <conversionRule conversionWord="process_id" converterClass="io.harness.logging.ProcessIdConverter"/>

  <appender name="file" class="ch.qos.logback.core.rolling.RollingFileAppender">
    <file>delegate.log</file>
    <rollingPolicy class="ch.qos.logback.core.rolling.SizeAndTimeBasedRollingPolicy">

      <fileNamePattern>delegate.%d{yyyy-MM-dd}.%i.log</fileNamePattern>

      <maxFileSize>50MB</maxFileSize>

      <maxHistory>10</maxHistory>
      <totalSizeCap>1GB</totalSizeCap>
    </rollingPolicy>

    <withJansi>true</withJansi>

    <encoder>
      <pattern>%date{ISO8601} [%version] %process_id [%thread] %-5level %logger - %msg %replace(%mdc){'(.+)', '[$1]'} %n</pattern>
    </encoder>
  </appender>

  <appender name="stdout" class="ch.qos.logback.core.ConsoleAppender">
    <withJansi>true</withJansi>
    <encoder>
      <pattern>%date{ISO8601} [%thread] %-5level %logger - %msg %replace(%mdc){'(.+)', '[$1]'} %n</pattern>
    </encoder>
  </appender>

  <if condition='isNull("STACK_DRIVER_LOGGING_ENABLED") || property("STACK_DRIVER_LOGGING_ENABLED").equalsIgnoreCase("true")'>
    <then>
      <appender name="REST2" class="io.harness.logging.remote.RemoteStackdriverLogAppender">
        <threshold>TRACE</threshold>
        <managerHost>${MANAGER_HOST_AND_PORT}</managerHost>
        <accountId>${ACCOUNT_ID}</accountId>
        <clientCertPath>${DELEGATE_CLIENT_CERTIFICATE_PATH:- }</clientCertPath>
        <clientCertKey>${DELEGATE_CLIENT_CERTIFICATE_KEY_PATH:- }</clientCertKey>
        <trustAllCerts>${TRUST_ALL_CERTIFICATES:-false}</trustAllCerts>
        <delegateToken>${DELEGATE_TOKEN:-${ACCOUNT_SECRET}}</delegateToken>
        <appName>delegate</appName>
      </appender>
    </then>
  </if>

  <logger name="software.wings" level="${LOGGING_LEVEL:-INFO}"/>
  <logger name="org.zeroturnaround" level="WARN"/>
  <logger name="io.harness.pcf" level="${LOGGING_LEVEL_PCF:-INFO}"/>
  <logger name="io.harness.event.client.impl" level="${LOGGING_LEVEL_EVENT_CLIENT:-INFO}"/>
  <logger name="io.github.resilience4j" level="WARN"/>
  <logger name="io.kubernetes.client.informer.cache.ReflectorRunnable" level="${KUBE_WATCH_LEVEL:-OFF}"/>
  <logger name="io.fabric8.kubernetes.client.Config" level="CRITICAL"/>
  <logger name="org.yaml.snakeyaml.introspector" level="ERROR"/>
  <root level="${LOGGING_LEVEL:-INFO}">
    <appender-ref ref="file"/>
    <appender-ref ref="REST2"/>
    <appender-ref ref="stdout"/>
  </root>

</configuration>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The delegate automatically creates a new log daily, named `delegate.log`. You can customize delegate logging if the default setup does not fit your needs. For example, you can customize the layout, verbosity, and destination of the messages.

To create customized delegate logging for Kubernetes and Docker delegates, you can provide a custom `logback.xml` file to the delegate. You can accomplish this by mounting the file inside the delegate container or building it in your custom container. Then, update the delegate `JAVA_OPTS` with the logback option for the custom path to the configuration. This will enable you to customize the logging behavior of the delegate according to your specific needs.

Go to to review the default delegate logs.

You can configure Kubernetes and Docker delegates in various ways. Below is an example Kubernetes delegate configuration.

Let's look at an example Kubernetes delegate configuration.

To create a custom custom delegate log, do the following:
1. Create a ConfigMap containing your custom `logback.xml` file.
```
# This creates a new ConfigMap named custom-logback in a harness-delegate-ng namespace
kubectl create configmap custom-logback -n harness-delegate-ng --from-file=custom-logback.xml
```
2. Update your `delegate.yaml` file to mount the new ConfigMap.
```
volumeMounts:
    - name: config-volume
mountPath: /opt/harness-delegate/logback/
volumes:
   - name: config-volume
configMap:
name: custom-logback
items:
     - key: custom-logback.xml
path: custom-logback.xml
```
3. Update your `delegate.yaml` file with your new `JAVA_OPTS` value.
```
    - name: JAVA_OPTS
value: "-Dlogback.configurationFile=/opt/harness-delegate/logback/custom-logback.xml"
```
#### Default logging configurationDirect link to heading(default-logging-configuration)

Here is the default logging configuration for the Harness Delegate.

The following configurations were added by Harness to the default Logback XML.
- `io.harness.logging.ExpiringDuplicateMessageFilter`
- `io.harness.logging.remote.RemoteStackdriverLogAppender`