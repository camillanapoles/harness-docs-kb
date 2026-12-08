---
title: "how-to-add-a-custom-smtp-server-to-send-notifications"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-add-a-custom-smtp-server-to-send-notifications.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

The [spinnaker.io](https://spinnaker.io/) docs go over basic configuration for how to setup notifications within Spinnaker however, it does not cover the use case of using a custom SMTP server and how to configure it.

### PrerequisitesDirect link to heading(prerequisites)

Have an existing SMTP server to use to send notifications.

### InstructionsDirect link to heading(instructions)

The following provides examples about adding the modifications to the deployment manifest in Halyard and Operator1. To enable notifications, add the below snippet to your `echo.yml` file if you are using Halyard. In Operator, this should go in the `profiles-patch.yml` file under the echo section.Note that the properties section of your server configuration should match your server set up. These can usually be found from an administrator or from the information from the public site. Below are some examples for gmail.In addition, if the SMTP server does not have a user for authentication, **the auth option needs to be set to false and the username/password fields should be left blank or removed**.

```
    mail:
     enabled: true
     from: # Name of the email
    spring:
     mail:
      host: # Typically this is something like smtp.gmail.com but, an IP address will also work
      username: # Enter the SMTP server's user email
      password: # Enter the SMTP server's user password
      port: 587 # Match the port depending on the protocol
      properties:
       mail:
        smtp:
         auth: true
         starttls:
          enable: true
        transport:
         protocol: smtp
        debug: true
```
1. Add the below snippet to the `settings-local.js` file

| [Previous How to add a custom CA for Operator and Vault](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-add-a-custom-ca-for-operator-and-vault.md) | [Next How to Add Additional Users to an Organization](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-add-additional-users-to-an-organization.md) |

Last updated 4 days ago

Was this helpful?
```
     window.spinnakerSettings.notifications = window.spinnakerSettings.notifications || {};
     window.spinnakerSettings.notifications.email = window.spinnakerSettings.notifications.email || {};
     window.spinnakerSettings.notifications.email.enabled = true;
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.