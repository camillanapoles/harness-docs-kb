---
title: "disable-deployment-registration-banner-message-you-configured-a-feature-that-requires-registration"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/disable-deployment-registration-banner-message-you-configured-a-feature-that-requires-registration.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Starting in Armory Enterprise 2.27, users will be prompted with a banner message in the Spinnaker UI to register their instance with Armory Cloud. This feature will attempt to make API calls to Armory in order to check whether the instance has been registered with Armory, which may be considered usage data and therefore not be permitted with some customers depending on their contract or situation.The text of the banner message reads: `You configured a feature that requires registration. Registering shares your unique instance ID, which is required for certain features to work. Register here:` This is a non-optional feature for most users of Armory, however **air-gapped customers may need this feature disabled** as it will attempt to make API calls toward Armory to check registration status.The banner should not be removed, and will not interfere with Spinnaker Usage. Please note customers should be sending this data to ArmoryImplementation: [RegistrationVerificationMessenger.kt](https://github.com/armory-plugins/instance-registration/blob/master/instance-registration-gate/src/main/kotlin/io/armory/spinnaker/gate/registration/RegistrationVerificationMessenger.kt)

### PrerequisitesDirect link to heading(prerequisites)

Air-gapped Armory 2.27\+

### InstructionsDirect link to heading(instructions)

To disable the deployment registration message from appearing, add the following patch to your Spinnaker configuration:

```
apiVersion: spinnaker.armory.io/v1alpha2
kind: SpinnakerService
metadata:
 name: spinnaker
spec:
 spinnakerConfig:
  profiles:
   spinnaker:
    spinnaker: # This second `spinnaker` is required
     extensibility:
      plugins:
       Armory.InstanceRegistration:
        enabled: false
```
| [Previous Disable default repositories for Plugins on air-gapped environments and Specify the Repo](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disable-default-repositories-for-plugins-on-air-gapped-environments-and-specify-the-repo.md) | [Next Disable diagnostic settings results in echo pod unable to start \(Armory 2.21.2\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/disable-diagnostic-settings-results-in-echo-pod-unable-to-start-armory-2-21-2.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.