---
title: "nodejs-project"
path: /feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/nodejs-project.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## OverviewDirect link to heading(overview)

This example demonstrates how to integrate the Harness Feature Management Experimentation \(FME\) JavaScript SDK within a Node.js project that uses React and Redux. The sample project illustrates how to configure the SDK to manage feature flags, evaluate features, and respond to flag changes in a React Redux environment.

Whether you are building a new app or adding feature flagging capabilities to an existing React Redux project, this example provides a straightforward starting point. It covers setup, configuration, and usage patterns to help platform and release engineering teams speed up development and enforce governance using Harness FME.

## EnvironmentDirect link to heading(environment)

This example uses the following environment:
- React 16.4.2
- Redux 4.0.0
- React-Redux 5.0.7
- Node.js \(npm\) 5.6.0

## Get startedDirect link to heading(get-started)

This project uses React and Redux to manage application state, incorporating feature flag evaluations into the Redux store for consistent state management across components.

Make sure your authorization key and client keys are securely managed and not exposed publicly.

### 1. Install dependenciesDirect link to heading(id-1.-install-dependencies)

Complete the following steps to install the project dependencies:
1. Run the following command to install the necessary dependencies: `npm install`.

### 2. Configure the SDKDirect link to heading(id-2.-configure-the-sdk)

Complete the following steps to configure the SDK:
1. Open the `./src/Split.js` file.
2. Replace the placeholders for the authorization key, client keys, and traffic types with your Harness FME environment details.

### 3. Define featuresDirect link to heading(id-3.-define-features)

Complete the following steps to define your features:
1. Open the `./src/constants/features.js` file.
2. List the feature flags you want your application to evaluate and manage.

### 4. Start the applicationDirect link to heading(id-4.-start-the-application)

Complete the following steps to start the application:
1. Run this command to launch the app locally: `npm start`.
2. The application will be accessible at http://localhost/.

Go to the FME [JavaScript SDK documentation](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/client-side-sdks/client-side-standard-sdks/javascript-sdk.md) for advanced usage and configuration options.

## Next stepsDirect link to heading(next-steps)
- Go to [Node.js SDK](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/server-side-sdks/nodejs-sdk.md) to review the full Node.js SDK configuration and methods.
- Go to [Validate your SDK setup](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/validate-sdk-setup.md) to confirm that your SDK is configured correctly.

| [Previous Build a React Native app with the Harness FME Node.js SDK](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/react-native-app.md) | [Next Create a .NET Core VB app using the FME SDK](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/dotnet-core-app.md) |

Last updated 25 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.