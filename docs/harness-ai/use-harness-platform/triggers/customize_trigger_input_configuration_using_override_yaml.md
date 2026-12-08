---
title: "customize_trigger_input_configuration_using_override_yaml"
path: /harness-ai/use-harness-platform/triggers/customize_trigger_input_configuration_using_override_yaml.md
depth: 3
in_degree: 6
out_degree: 3
images_b64: 0
---
### Next stepsDirect link to heading(next-steps)

Go to [input sets](../../../harness-ai/use-harness-platform/pipelines/input-sets.md) to review how Harness reuses predefined pipeline inputs.

| [Previous Passing data in custom triggers](../../../harness-ai/use-harness-platform/triggers/custom-trigger-passing-data.md) | [Next Trigger pipelines from a third-party CI system](../../../harness-ai/use-harness-platform/triggers/trigger-pipelines-from-a-third-party-ci-system.md) |

Last updated 1 month ago

Was this helpful?

```
inputSet:
 name: myInputSet
 tags: {}
 identifier: myInputSet
 orgIdentifier: default
 projectIdentifier: test
 pipeline:
  identifier: testTriggerOverrideInputs
  stages:
   - stage:
     identifier: stage2
     type: Deployment
     spec:
      service:
       serviceInputs:
        serviceDefinition:
         type: Kubernetes
         spec:
          artifacts:
           primary:
            primaryArtifactRef: gfgjhjh
            sources:
             - identifier: gfgjhjh
              type: Gcr
              spec:
               tag: v0.4
  variables:
   - name: var1
    type: String
    value: abc
   - name: var2
    type: String
    value: def
```
```
trigger:
 name: triggerWithInputSetOverrides
 identifier: triggerWithInputSetOverrides
 enabled: true
 description: ""
 tags: {}
 stagesToExecute: []
 orgIdentifier: default
 projectIdentifier: test
 pipelineIdentifier: testTriggerOverrideInputs
 source:
  type: Webhook
  spec:
   type: Custom
   spec:
    payloadConditions: []
    headerConditions: []
 inputSetRefs:
  - myInputSet
 inputYaml: |
  pipeline:
   identifier: triggerWithInputSetOverrides
   stages:
    - stage:
      identifier: stage2
      type: Deployment
      spec:
       service:
        serviceInputs:
         serviceDefinition:
          type: Kubernetes
          spec:
           artifacts:
            primary:
             primaryArtifactRef: gfgjhjh
             sources:
              - identifier: gfgjhjh
               type: Gcr
               spec:
                tag: v0.5
   variables:
    - name: var2
     type: String
     value: overridenValue
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

For instance, consider a pipeline that requires a `Service` input among others. While most inputs can be predefined in an `Input Set`, the `Service` name needs to be extracted from the trigger payload.

Previously, triggering a pipeline allowed either using all values from an Input Set or defining all values directly in the trigger configuration. With the support of overriding pipeline input using input YAML in trigger, it is possible to reuse the input set and supply specific input values for pipeline in trigger configuration. This flexibility enables users to provide specific details, like the Service Name, directly from the trigger payload while utilizing the rest of the inputs from the predefined `Input Set`.

You can only customize input parameters using YAML in this setup.

Let's go through the feature with an example:

Suppose you have a trigger referring to an Input set `myInputSet` :

```
 trigger:
 name: triggerWithInputSet
 identifier: triggerWithInputSet
 enabled: true
 description: ""
 tags: {}
 stagesToExecute: []
 orgIdentifier: default
 projectIdentifier: test
 pipelineIdentifier: testTriggerOverrideInputs
 source:
  type: Webhook
  spec:
   type: Custom
   spec:
    payloadConditions: []
    headerConditions: []
 inputSetRefs:
  - myInputSet
```
Input Set:

We observe that the artifact tag, as well as var1 and var2 are coming from the input set.



If you want to change the tag to `v0.5` during the pipeline trigger execution, you can define an `inputYaml` in the trigger YAML. The inputYaml is similar to the Input set YAML; you only need to modify the value of the variable you want to override.



We observe that the artifact tag and `var2` are coming from the override inputs. `var1` is still coming from the input set, since we didn't override it in the trigger's YAML.

**NOTE**
1. When `inputYaml` is provided, the user-supplied values take precedence over all other configurations. In other words, any values specified in the `inputYaml` section will override and take preference over the corresponding values in the Input Set.
2. It's crucial to structure the `inputYaml` similarly to what is defined in the Pipeline Input Set. Additionally, ensure that you provide the correct pipeline, stage, or step `identifier`.
3. If you have an array structure in the Input YAML and need to override one of its values you need to provide the entire array structure in the input YAML, you cannot override only one part of the array.