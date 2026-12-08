---
title: "dotnet-core-app"
path: /feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/dotnet-core-app.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

This example demonstrates how to build a basic .NET Core Visual Basic \(VB\) application that integrates with the FME SDK version 6.0.1. You will learn how to configure the SDK, enable debug logging with NLog, and evaluate feature flags for your users.

This setup is ideal for developers working with .NET Core and VB who want to incorporate feature flagging and experimentation into their applications.

## EnvironmentDirect link to heading(environment)

This example uses the following environment:
- Visual Studio for Mac 8.4
- NuGet 5.3
- .NET Core SDK 2.1.301

### PackagesDirect link to heading(packages)

The example uses the following packages:
- Common.Logging.NLog41 3.4.1
- NLog.Config 4.6.8
- NLog 4.6.8
- NLog.Schema 4.6.8

## UsageDirect link to heading(usage)

### 1. Configure loggingDirect link to heading(id-1.-configure-logging)

The example uses NLog to enable detailed debug logging of the SDK operations. Logging is configured to write to a rolling file named `splitio.log`.

### 2. Initialize the SDKDirect link to heading(id-2.-initialize-the-sdk)

Update your FME API key, user ID, and feature flag names in the code below to match your environment.

### 3. Review the sample codeDirect link to heading(id-3.-review-the-sample-code)
- Replace `"API Key"`, `"User ID key"`, and `"Feature flag name"` with your actual FME API key, user identifiers, and feature flag names.
- Build and run your .NET Core VB app to start evaluating feature flags.
- Check the generated `splitio.log` file for debug logs.

## Next stepsDirect link to heading(next-steps)
- Go to [.NET SDK](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/server-side-sdks/net-sdk.md) to review the full .NET SDK configuration and methods.
- Go to [Validate your SDK setup](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/validate-sdk-setup.md) to confirm that your SDK is configured correctly.

| [Previous Develop a Node.js project with React Redux using the FME JavaScript SDK](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/nodejs-project.md) | [Next Implement caching with the Ruby SDK and Rails](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/implement-caching-ruby.md) |

Last updated 25 days ago

Was this helpful?
```vb
Imports System
Imports Splitio.Services.Client.Classes
Imports Common.Logging.Configuration
Imports NLog
Imports NLog.Config
Imports NLog.Targets

Public Class Application
Public Shared Sub Main()

  ' Enable debug Logging
  Dim fileTarget = New FileTarget With {
  .Name = "splitio",
  .FileName = "splitio.log",
  .ArchiveFileName = "splitio.{#}.log",
  .LineEnding = LineEndingMode.CRLF,
  .Layout = "${longdate} ${level:uppercase=true} ${logger} - ${message} - ${exception:format=tostring}",
  .ConcurrentWrites = True,
  .CreateDirs = True,
  .ArchiveNumbering = ArchiveNumberingMode.DateAndSequence,
  .ArchiveAboveSize = 200000000,
  .ArchiveDateFormat = "yyyyMMdd",
  .MaxArchiveFiles = 30
  }
  Dim rule = New LoggingRule("*", LogLevel.Debug, fileTarget)
  Dim config = New LoggingConfiguration()
  config.AddTarget("splitio", fileTarget)
  config.LoggingRules.Add(rule)
  LogManager.Configuration = config
  Dim properties As NameValueCollection = New NameValueCollection()
  properties("configType") = "INLINE"
  Common.Logging.LogManager.Adapter = New Common.Logging.NLog.NLogLoggerFactoryAdapter(properties)

  ' Using the FME SDK
  Dim splitConfig As ConfigurationOptions
  splitConfig = New ConfigurationOptions()
  Dim factory As SplitFactory
  factory = New SplitFactory("API Key", splitConfig)
  Dim client As SplitClient
  client = factory.Client()
  client.BlockUntilReady(10000)
  System.Console.WriteLine("SDK is Ready")

  Dim treatment As String
  treatment = client.GetTreatment("User ID key","Feature flag name")
  System.Console.WriteLine(treatment)
End Sub
End Class
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.