---
title: "Rule to check if any value in the input contains the secret substring"
path: /harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/sample-policy-use-case.md
depth: 5
in_degree: 10
out_degree: 8
images_b64: 0
---
# Rule to check if any value in the input contains the secret substring
has_secret_value {
walk(input, [_, value])
is_string(value)
contains(value, "<+secrets.getValue")
not contains(value,"<+secrets.getValue(\"account.")
}

# Main denial rule
deny[msg] {
has_secret_value
msg := "Found potentially sensitive value containing 'secret.getValues' in the input"
}
```
```go
package connector

import future.keywords.in

# Choose a connector type to check
connectorType := "K8sCluster"
# Choose one or more allowed auth types for the above connector type
allowedAuthTypes := ["UsernamePassword"]

deny[msg] {
cType := input.entity.type
aType := input.entity.spec.credential.spec.auth.type

# This will deny when both of the below conditions are true
cType == connectorType
not aType in allowedAuthTypes

msg := sprintf("Auth types %s are allowed for connector type %s, used '%s'", [allowedAuthTypes, cType, aType])
}
```
# Choose a connector type to check
connectorType := "K8sCluster"
# Choose one or more user groups, identified by the "identifier" property
AllowedUserGroups := ["_project_all_users"]

deny[msg] {
	cType := input.entity.type

	# Check the connector type is the one we need
	cType == connectorType

	# Check the user groups from the connector are contained in the allowed list
	not contains(input.metadata.userGroups)

	msg := sprintf("Only user groups %s are allowed for connector type %s'", [AllowedUserGroups, cType])
}

contains(userGroups) {
	identifier := userGroups[_].identifier
	AllowedUserGroups[_] = identifier
}
```
```go
package connectors

# Deny connectors whose names do not follow the correct naming convention
# e.g. "Lion - Data Store" is allowed but "Cool connector" is not
# NOTE: Try setting the name to "Test" to see the policy fail
deny[msg] {
	not regex.match("[Cheetah|Tiger|Lion]\\s[-]\\s[a-zA-Z0-9\\s]+", input.entity.name)
	msg := sprintf("Connector name '%s' must follow the correct naming convention 'Team - Account'", [input.entity.name])
}
```
```go
package pipeline

# Deny pipelines that do not use allowed environments
# NOTE: Try removing "test" from the 'allowed_environments' list to see the policy fail
deny[msg] {
	# Find all deployment stages
	stage = input.pipeline.stages[_].stage
	stage.type == "Deployment"

	# ... where the environment is not in the allow list
	not contains(allowed_environments, stage.spec.infrastructure.environment.identifier)

	# Show a human-friendly error message
	msg := sprintf("deployment stage '%s' cannot be deployed to environment '%s'", [stage.name, stage.spec.infrastructure.environment.identifier])
}

# Deny pipelines if the environment is missing completely
deny[msg] {
	# Find all deployment stages
	stage = input.pipeline.stages[_].stage
	stage.type == "Deployment"

	# ... without an environment
	not stage.spec.infrastructure.environment.identifier

	# Show a human-friendly error message
	msg := sprintf("deployment stage '%s' has no environment identifier", [stage.name])
}

# Environments that can be used for deployment
allowed_environments = ["demoprod","stage"]

contains(arr, elem) {
	arr[_] = elem
}
```
# Deny build pipelines that don't push to "us.gcr.io"
# NOTE: Try changing the expected host to see the policy fail
deny[msg] {
# Find all stages ...
stage = input.pipeline.stages[_].stage

# ... that are used for CI
stage.type == "CI"

# ... that have steps
step = stage.spec.execution.steps[_].step

# ... that build and push to GCR steps
step.type == "BuildAndPushGCR"

# ... and do not target "us.gcr.io"
step.spec.host != "us.gcr.io"

# Show a human-friendly error message
msg = sprintf("CI stage '%s' cannot push images to host '%s'", [stage.name, step.spec.host])
}
```
# Deny pipelines that are missing required steps
# NOTE: Try adding "HarnessApproval" to the 'forbidden_steps' list to see the policy fail
deny[msg] {
	# Find all stages ...
	stage = input.pipeline.stages[_].stage

	# Find all steps in each stage ...
	step = stage.spec.execution.steps[_].step

	# ... that use forbidden types
	forbidden_steps[_] = step.type

	# Show a human-friendly error message
	msg := sprintf("deployment stage '%s' has step '%s' that is forbidden type '%s'", [stage.name, step.name, step.type])
}

# Steps that should not used in deployments
forbidden_steps = ["ShellScript"]

# Deny when the current date is after a start date and before an end date
# Could be used for deployment freezes
deny[msg] {
	freezeStart := time.parse_rfc3339_ns("2022-11-18T00:00:00+00:00")
	freezeEnd := time.parse_rfc3339_ns("2022-11-20T00:00:00+00:00")
	now := time.now_ns()

	now > freezeStart
	now < freezeEnd

	# Show a human-friendly error message
	msg := "Deployment is currently frozen from 18th Nov to 20th Nov"
}
```
# Deny when the current date is after a start date and before an end date
# Could be used for deployment freezes
deny[msg] {
# Find all user groups that are in the project
userGroup = input.metadata.userGroups[_]
userGroup.identifier == "groupIdentifier"

# Ensure if user is not part of the specific group
not contains(userGroup.users, input.metadata.user.uuid)

# Ensure user is running pipeline only from default branch
input.pipeline.gitConfig.branch == "defaultBranch"

# Show a human-friendly error message
msg := "Execution is only allowed from default branch for this user"
}
```bash
# Deny step if shell script it contains Maven with debug
# e.g. mvn install -X

deny[msg] {
 step := input.pipeline.stages[_].stage.spec.execution.steps[_].step

 # Find all mvn command -X matches
 regex.match("\\b(mvn\\b[^\\n]*?\\s-X\\b[^\\n]*)\\b", step.spec.source.spec.script)

 msg := sprintf("Shell Script Step contains Maven Debug Flag. This is not allowed.",[step.identifier])
}

 # Find all mvn command -X matches
 regex.match("\\b(mvn\\b[^\\n]*?\\s-X\\b[^\\n]*)\\b", step.spec.command)

 msg := sprintf("Run Step contains Maven Debug Flag. This is not allowed.",[step.identifier])
}
```
```go
package stage

# Deny if stageName doesn't match the regex pattern
# CRITERIA
# Begin with a lowercase letter.
# Followed by lowercase letters, numbers, or hyphens.
# Be between 3 to 10 characters long.

deny[msg] {
  # Find all stages ...
  stage = input.pipeline.stages[_].stage

  # ... that are deployments
  stage.type == "Deployment"

  not regex.match("^[a-z][a-z0-9-]{2,9}$", stage.name)
  msg := sprintf("The provided stage name '%v' is invalid.", [stage.name])
}
```
```go
package feature_flags

# Deny flags whose names do not contain a validly formatted Jira ticket number
# e.g. "FFM-123" is allowed but "Cool flag" is not
# NOTE: Try setting the name to "Test" to see the policy fail
deny[msg] {
	not regex.match("[FFM|OPA|CI|CD]+[-][1-9][0-9]?", input.flag.name)
	msg := sprintf("Flag name '%s' doesn't contain a Jira ticket number", [input.flag.name])
}
```
# Deny flags that aren't "boolean"
# NOTE: Try changing the flag 'kind' to see the policy fail
deny[msg] {
input.flag.kind != "boolean"
msg := sprintf(`Flag '%s' isn't of type "boolean"`, [input.flag.name])
}
```
# Deny flags that serve true by default when turned off
# NOTE: Try setting 'defaultOnVariation' to true to see the policy fail
deny[msg] {
	input.flag.defaultOnVariation != "false"
	msg := sprintf("Flag '%s' does not have default 'on' value of false", [input.flag.name])
}

# Deny flags that serve true by default when turned on
# NOTE: Try setting 'defaultOffVariation' to true to see the policy fail
deny[msg] {
	input.flag.defaultOffVariation != "false"
	msg := sprintf("Flag '%s' does not have default 'off' value of false", [input.flag.name])
}
```
# Deny flags that are enabled in "production" but not in "stage"
# NOTE: Try changing the "production" state to "on" to see the policy fail
deny[msg] {
# Match flags where the "production" environment is on ...
prod := input.flag.envProperties[_]
prod.environment == "production"
prod.state == "on"

# ... and the "stage" environment is off
stage := input.flag.envProperties[_]
stage.environment == "stage"
stage.state == "off"

msg := sprintf(`Flag '%s' cannot be enabled in "production" because it is disabled in "stage"`, [input.flag.name])
}
```
# Deny flags that have too many target rules
# NOTE: Try adding target rules to the input to see the policy fail
deny[msg] {
	env = input.flag.envProperties[_]
	count(env.variationMap[_].targets) > "2"
	msg := sprintf("Flag '%s' has more than 2 target rules", [input.flag.name])
}

# Deny flags that have prerequisite rules
# NOTE: Try adding prerequisite rules to the input to see the policy fail
deny[msg] {
	count(input.flag.prerequisites) > 0
	msg := sprintf("Flag '%s' has a prerequisite rule configured", [input.flag.name])
}
```
# Only allow changes to flags linked to regulated services on a Saturday (maintenance window)
# NOTE: Try setting metadata.timestamp to "1661507619" (a Friday) to see the policy fail
deny[msg] {
services := input.flag.services[_]
regulated_services[_] = services.identifier
changeDay := time.weekday(input.metadata.timestamp*1000000000)
changeDay != "Saturday"
msg := sprintf(`Changes to regulated services are only allowed on a "Saturday", got %s`, [changeDay])
}

regulated_services = ["regulated_svc_1","regulated_svc_2"]
```
```go
package fme_feature_flags

# Deny flags whose names don't follow naming conventions
# e.g. "ff_user_authentication_v2" is allowed but "FF_User_Auth" or "user_auth" is not
deny[msg] {
not regex.match("^ff_[a-z]+[a-z0-9_]*$", input.featureFlag.name)
msg := sprintf("FME feature flag name '%s' must start with 'ff_' and contain only lowercase letters, numbers, and underscores", [input.featureFlag.name])
}

# Deny flags with names that are too short
deny[msg] {
count(input.featureFlag.name) < 5
msg := sprintf("FME feature flag name '%s' is too short (minimum 5 characters)", [input.featureFlag.name])
}

# Deny flags with names that are too long
deny[msg] {
count(input.featureFlag.name) > 100
msg := sprintf("FME feature flag name '%s' is too long (maximum 100 characters)", [input.featureFlag.name])
}
```
# Deny flags without any tags
deny[msg] {
	count(input.featureFlag.tags) == 0
	msg := sprintf("FME feature flag '%s' must have at least one tag", [input.featureFlag.name])
}

# Deny flags missing an 'owner' tag
deny[msg] {
	not contains_required_tag("owner")
	msg := sprintf("FME feature flag '%s' must have an 'owner' tag", [input.featureFlag.name])
}

# Deny flags missing a 'team' tag
deny[msg] {
	not contains_required_tag("team")
	msg := sprintf("FME feature flag '%s' must have a 'team' tag", [input.featureFlag.name])
}

# Deny flags missing a 'service' tag
deny[msg] {
	not contains_required_tag("service")
	msg := sprintf("FME feature flag '%s' must have a 'service' tag", [input.featureFlag.name])
}

# Deny flags missing a 'component' tag
deny[msg] {
	not contains_required_tag("component")
	msg := sprintf("FME feature flag '%s' must have a 'component' tag", [input.featureFlag.name])
}

# Helper: check if a required tag exists
contains_required_tag(tag_name) {
	some i
	contains(input.featureFlag.tags[i], tag_name)
}

# Warn if no description is set
warn[msg] {
	input.featureFlag.description == ""
	msg := sprintf("FME feature flag '%s' should have a description for better documentation", [input.featureFlag.name])
}
```
# Deny flags with no owners
deny[msg] {
count(input.entityMetadata.owners) == 0
msg := sprintf("FME feature flag '%s' must have at least one owner", [input.featureFlag.name])
}

# Deny flags owned by individual users
deny[msg] {
some i
owner := input.entityMetadata.owners[i]
owner.ownerType == "user"
owner_name := object.get(owner, "ownerName", owner.ownerId)
msg := sprintf("FME feature flag '%s' has an individual user owner '%s'. Owners must be teams, not individual users", [input.featureFlag.name, owner_name])
}
```
```go
package fme_feature_flag_definitions

# Deny definitions without at least 2 treatments
deny[msg] {
count(input.featureFlagDefinition.treatments) < 2
msg := sprintf("FME feature flag definition '%s' must have at least 2 treatments", [input.featureFlagDefinition.name])
}

# Deny definitions missing an 'on' treatment
deny[msg] {
not has_treatment("on")
msg := sprintf("FME feature flag definition '%s' must have an 'on' treatment", [input.featureFlagDefinition.name])
}

# Deny definitions missing an 'off' treatment
deny[msg] {
not has_treatment("off")
msg := sprintf("FME feature flag definition '%s' must have an 'off' treatment", [input.featureFlagDefinition.name])
}

# Helper: check if a treatment exists
has_treatment(treatment_name) {
some i
input.featureFlagDefinition.treatments[i].name == treatment_name
}

# Deny treatments with an empty or missing description
deny[msg] {
some i
treatment := input.featureFlagDefinition.treatments[i]
description := object.get(treatment, "description", "")
description == ""
msg := sprintf("FME feature flag definition '%s' treatment '%s' must have a non-empty description", [input.featureFlagDefinition.name, treatment.name])
}

# Deny definitions where the default treatment is not 'off'
deny[msg] {
some i
treatment := input.featureFlagDefinition.treatments[i]
treatment.defaultTreatment == true
treatment.name != "off"
msg := sprintf("FME feature flag definition '%s' must have 'off' as the default treatment, but '%s' is set as default", [input.featureFlagDefinition.name, treatment.name])
}
```
```go
package fme_environments

# Deny environments whose names don't follow naming conventions
deny[msg] {
not regex.match("^[a-z][a-z0-9_]*$", input.fmeEnvironment.name)
msg := sprintf("FME environment name '%s' must start with a lowercase letter and contain only lowercase letters, numbers, and underscores", [input.fmeEnvironment.name])
}

# Deny environments with names that are too short
deny[msg] {
count(input.fmeEnvironment.name) < 3
msg := sprintf("FME environment name '%s' is too short (minimum 3 characters)", [input.fmeEnvironment.name])
}

# Deny environments with names that are too long
deny[msg] {
count(input.fmeEnvironment.name) > 100
msg := sprintf("FME environment name '%s' is too long (maximum 100 characters)", [input.fmeEnvironment.name])
}
```
# Deny production environments that don't require approvals
deny[msg] {
	input.fmeEnvironment.environmentType == "production"
	not input.fmeEnvironment.changeSettings.areApprovalsRequired
	msg := sprintf("FME production environment '%s' must have approvals required", [input.fmeEnvironment.name])
}

# Deny production environments with no approvers configured
deny[msg] {
	input.fmeEnvironment.environmentType == "production"
	count(object.get(input.fmeEnvironment.changeSettings, "approvers", [])) == 0
	msg := sprintf("FME production environment '%s' must have at least one approver configured", [input.fmeEnvironment.name])
}
```
```go
package fme_segments

# Deny segments whose names do not follow naming conventions
# Names must start with lowercase letter and contain only lowercase letters, numbers, and underscores
deny[msg] {
  not regex.match("^[a-z][a-z0-9_]*$", input.fmeSegment.name)
  msg := sprintf("FME Segment name '%s' must start with a lowercase letter and contain only lowercase letters, numbers, and underscores", [input.fmeSegment.name])
}

# Deny segments with names that are too short
deny[msg] {
  count(input.fmeSegment.name) < 3
  msg := sprintf("FME Segment name '%s' is too short (minimum 3 characters)", [input.fmeSegment.name])
}

# Deny segments with names that are too long
deny[msg] {
  count(input.fmeSegment.name) > 100
  msg := sprintf("FME Segment name '%s' is too long (maximum 100 characters)", [input.fmeSegment.name])
}
```
```go
package fme_segment_definitions

# Deny rule-based definitions with no rules
deny[msg] {
	input.fmeSegmentDefinition.segmentType == "rule_based_segment"
	count(object.get(input.fmeSegmentDefinition, "definition", [])) == 0
	msg := sprintf("FME rule-based segment definition '%s' in environment '%s' must have at least one rule", [input.fmeSegmentDefinition.name, input.fmeSegmentDefinition.environment.name])
}

# Deny rule-based definitions where a rule has no matchers
deny[msg] {
	input.fmeSegmentDefinition.segmentType == "rule_based_segment"
	some i
	rule := input.fmeSegmentDefinition.definition[i]
	count(object.get(rule.condition, "matchers", [])) == 0
	msg := sprintf("FME rule-based segment definition '%s' rule %d must have at least one matcher", [input.fmeSegmentDefinition.name, i])
}

# Deny definitions that are not active
deny[msg] {
	not input.fmeSegmentDefinition.status == "active"
	msg := sprintf("FME segment definition '%s' in environment '%s' must have status 'active', got '%s'", [input.fmeSegmentDefinition.name, input.fmeSegmentDefinition.environment.name, input.fmeSegmentDefinition.status])
}

# Warn when a large segment has no keys and is not currently uploading
warn[msg] {
	input.fmeSegmentDefinition.segmentType == "large_segment"
	input.fmeSegmentDefinition.currentKeyCount == 0
	not input.fmeSegmentDefinition.uploadingKeys
	msg := sprintf("FME large segment definition '%s' in environment '%s' has no keys and is not currently uploading", [input.fmeSegmentDefinition.name, input.fmeSegmentDefinition.environment.name])
}
```
# Deny rule-based definitions that don't exclude the high_priority_users segment
deny[msg] {
input.fmeSegmentDefinition.segmentType == "rule_based_segment"
not excludes_high_priority_users
msg := sprintf("Rule-based segment definition '%s' in environment '%s' must exclude the 'high_priority_users' segment", [input.fmeSegmentDefinition.name, input.fmeSegmentDefinition.environment.name])
}

excludes_high_priority_users {
some i
input.fmeSegmentDefinition.excludedSegments[i].name == "high_priority_users"
}
```
template := "my_template"
stableVersion := "1"

# Deny a pipeline if the stage uses the template above
# without the stable version stated
deny[msg] {
	stage = input.pipeline.stages[_].stage

	# Check if the stage matches but doesn't have a template
	stage.template.templateRef == template
	stage.template.versionLabel != stableVersion

	# Show a human-friendly error message
	msg = sprintf(
		"Stage %s, has template %s, with version %s, it should be version %s",
		[stage.name, template, stage.template.versionLabel, stableVersion],
	)
}

# Deny a pipeline if the step uses the template above
# without the stable version stated
deny[msg] {
	stage = input.pipeline.stages[_].stage
	step = stage.spec.execution.steps[_].step

	# Check if the stage matches but doesn't have a template
	step.template.templateRef == template
	step.template.versionLabel != stableVersion

	# Show a human-friendly error message
	msg = sprintf(
		"Step %s in stage %s, , has template %s, with version %, it should be version %s",
		[step.name, stage.name, template, stage.template.versionLabel, stableVersion],
	)
}
```
```go
package template
# Deny template that don't have an approval step
# NOTE: Try removing the HarnessApproval step from your input to see the policy fail
deny[msg] {
  # Find all stages that are Deployments ...
  input.template.spec.stages[i].stage.type == "Deployment"
  # ... that are not in the set of stages with HarnessApproval steps
  not stages_with_approval[i]
  # Show a human-friendly error message
  msg := sprintf("deployment stage '%s' does not have a HarnessApproval step", [input.template.spec.stages[i].stage.name])
}
# Find the set of stages that contain a HarnessApproval step
stages_with_approval[i] {
  input.template.spec.stages[i].stage.spec.execution.steps[_].step.type == "HarnessApproval"
}
```
```go
package template
# Deny pipeline template that do not use allowed environments
# NOTE: Try removing "test" from the 'allowed_environments' list to see the policy fail
deny[msg] {
  # Find all deployment stages
  stage = input.template.spec.stages[_].stage
  stage.type == "Deployment"
  # ... where the environment is not in the allow list
  not contains(allowed_environments, stage.spec.environment.infrastructureDefinitions[i].identifier)
  # Show a human-friendly error message
  msg := sprintf("deployment stage '%s' cannot be deployed to environment '%s'", [stage.spec.environment.infrastructureDefinitions[i].identifier])
}
# Deny pipeline templates if the environment is missing completely
deny[msg] {
  # Find all deployment stages
  stage = input.template.spec.stages[_].stage
  stage.type == "Deployment"
  # ... without an environment
  not stage.spec.environment.environmentRef
  # Show a human-friendly error message
  msg := sprintf("deployment stage '%s' has no environment identifier", [stage.name])
}
# Environments that can be used for deployment
allowed_environments = ["prod","stage"]
contains(arr, elem) {
  arr[_] = elem
}
```
stageType := "Deployment"
template := "my_stage_template"

# Deny a pipeline if the stage type above does not
# have a template at all
deny[msg] {
stage = input.pipeline.stages[_].stage

# Check if the stage matches but doesn't have a template
stage.type == stageType
not stage.template

# Show a human-friendly error message
msg = sprintf("Stage %s has no template, it must use template %s", [stage.name, template])
}

# Deny a pipeline if the stage type above does not
# use the template and version required
deny[msg] {
stage = input.pipeline.stages[_].stage

# Check if the stage matches but the template ref
# or version are not matching
stage.type == stageType
stage.template.templateRef != template

# Show a human-friendly error message
msg = sprintf("Stage %s uses the wrong template, it must use template %s", [stage.name, template])
}
```
stepType := "Policy"
template := "my_template"

# Deny a pipeline if the step type above does not
# have a template at all
deny[msg] {
	stage = input.pipeline.stages[_].stage
	step = stage.spec.execution.steps[_].step

	# Check if the step matches but doesn't have a template
	step.type == stepType
	not step.template

	# Show a human-friendly error message
	msg = sprintf("In stage %s, step %s has no template, it must use template %s", [stage.name, step.name, template])
}

# Deny a pipeline if the step type above does not
# use the template and version required
deny[msg] {
	stage = input.pipeline.stages[_].stage
	step = stage.spec.execution.steps[_].step

	# Check if the step matches but the template ref
	# or version are not matching
	step.type == stepType
	step.template.templateRef != template

	# Show a human-friendly error message
	msg = sprintf("In stage %s, step %s uses the wrong template, it must use template %s", [stage.name, step.name, template])
}
```
stage_order := ["OPA check", "deploy"]

# Deny a pipeline if stages do not execute in the
# correct order. This will check that the named stages
# in the array above are in the right order, ignoring
# other stages.
deny[msg] {
# Run through the order rules array
item = stage_order[i]
prev = stage_order[i - 1]
index = getIndex(item, input.pipeline.stages)
prevIndex = getIndex(prev, input.pipeline.stages)

# Makes sure the current rule is after the previous
# rule in the step order
index < prevIndex

# Show a human-friendly error message
msg = sprintf("Stage order is incorrect %s should be after %s", [item, prev])
}

getIndex(str, stages) = result {
stage = input.pipeline.stages[i].stage
str == stage.name
result = i
}
```
# Deny pipelines that are missing required steps
# NOTE: Try adding "ShellScript" to the 'required_steps' list to see the policy fail
deny[msg] {
	# Find all stages ...
	stage = input.pipeline.stages[_].stage

	# ... and create a list of all step types in use
	existing_steps := [s | s = stage.spec.execution.steps[_].step.type]

	# For each required step ...
	required_step := required_steps[_]

	# ... check if it's present in the existing steps
	not contains(existing_steps, required_step)

	# Show a human-friendly error message
	msg := sprintf("deployment stage '%s' is missing required step '%s'", [stage.name, existing_steps])
}

# Steps that must be present in every deployment
required_steps = ["JiraUpdate","HarnessApproval"]

step_order := ["Get version", "Run OPA policy"]

# Deny a pipeline if steps do not execute in the
# correct order, this will check the steps in every
# stage
deny[msg] {
	stage = input.pipeline.stages[_].stage

	# Run through the order rules array
	item = step_order[i]
	prev = step_order[i - 1]
	index = getIndex(item, stage)
	prevIndex = getIndex(prev, stage)

	# Show a human-friendly error message
	msg = sprintf("Step order is incorrect %s should be after %s", [item, prev])
}

getIndex(str, stage) = result {
	item = stage.spec.execution.steps[i]
	str == item.step.name
	result = i
}
```
# Deny usage of jenkins steps outside named pipelines
deny[msg] {
# Check the current pipeline is not in the named list
not contains(jenkins_pipelines, input.pipeline.name)

# Check if the pipeline contains a JenkinsBuild step
step := input.pipeline.stages[_].stage.spec.execution.steps[_].step
step.type == "JenkinsBuild"
msg := sprintf("Pipeline '%s' with Jenkins connector is not permitted", [input.pipeline.name])
}

# Pipelines allowed to have a jenkins step
jenkins_pipelines = ["qa_pipeline","prod_pipeline"]

```go
package secret

# The identifiers for one or more principals allowed to save secrets
allowedPrincipals = ["1234abcd"]

deny["Principal is not allowed to save secrets"] {
	# If the principal is not in the allowed principals list, deny.
	not input.metadata.principalIdentifier in allowedPrincipals
}
```
```go
package secrets

# Deny secrets whose names do not follow the correct naming convention
# e.g. "Lion - MongoDB Password" is allowed but "Cool secret" is not
# NOTE: Try setting the name to "Test" to see the policy fail
deny[msg] {
	not regex.match("[Cheetah|Tiger|Lion]\\s[-]\\s[a-zA-Z0-9\\s]+", input.secret.name)
	msg := sprintf("Secret name '%s' must follow the correct naming convention 'Team - Purpose'", [input.secret.name])
}
```
# Choose one or more allowed providers based on there identifier
allowedProviders := ["harnessSecretManager"]

deny[msg] {
# Check that the secret manager identifier exists in the white list
not input.secret.spec.secretManagerIdentifier in allowedProviders
msg := sprintf("Only %s are allowed as providers", [allowedProviders])
}
```
```html
package securityTests

import future.keywords.in
import future.keywords.if

# Define a set of severities that are denied (Critical, High, Medium, Low, Info) <a href="#define-a-set-of-severities-that-are-denied-critical-high-medium-low-info" id="define-a-set-of-severities-that-are-denied-critical-high-medium-low-info"></a>
# The following example denies if the scan results include any issue with a severity of Critical or High. <a href="#the-following-example-denies-if-the-scan-results-include-any-issue-with-a-severity-of-critical-or-high" id="the-following-example-denies-if-the-scan-results-include-any-issue-with-a-severity-of-critical-or-high"></a>

deny_list := fill_defaults([
{
"severity": {"value": "Critical", "operator": "=="}
},
{
"severity": {"value": "High", "operator": "=="}
}
])
```
# Define a set of reference-identifiers that are denied <a href="#define-a-set-of-reference-identifiers-that-are-denied" id="define-a-set-of-reference-identifiers-that-are-denied"></a>
# The following policy denies if the scan results include any occurrence of <a href="#the-following-policy-denies-if-the-scan-results-include-any-occurrence-of" id="the-following-policy-denies-if-the-scan-results-include-any-occurrence-of"></a>
# - cwe-772 <a href="#cwe-772" id="cwe-772"></a>
# - cve-2019-14250 <a href="#cve-2019-14250" id="cve-2019-14250"></a>
# - CWE-772 <a href="#cwe-772" id="cwe-772"></a>
# - CVE-2019-14250 <a href="#cve-2019-14250" id="cve-2019-14250"></a>

deny_list := fill_defaults([
 {
  "refId": {"value": "772", "operator": "=="},
  "refType": {"value": "cwe", "operator": "=="}
 },
   {
  "refId": {"value": "772", "operator": "=="},
  "refType": {"value": "CWE", "operator": "=="}
 },
 {
  "refId": {"value": "2019-14250", "operator": "=="},
  "refType": {"value": "cve", "operator": "=="}
 },
 {
  "refId": {"value": "2019-14250", "operator": "=="},
  "refType": {"value": "CVE", "operator": "=="}
 }
])
```html
# Define a set of titles that are denied <a href="#define-a-set-of-titles-that-are-denied" id="define-a-set-of-titles-that-are-denied"></a>
# The following example denies if the scan results include any issues related to `tar@1.34` or `libsqlite3` <a href="#the-following-example-denies-if-the-scan-results-include-any-issues-related-to-tar134-or-libsqlite3" id="the-following-example-denies-if-the-scan-results-include-any-issues-related-to-tar134-or-libsqlite3"></a>

deny_list := fill_defaults([
{
"title": {"value": "tar@1.34", "operator": "~"}
},
{
"title": {"value": "libsqlite3", "operator": "~"}
}
])
```
# Define a set of titles and maximum occurrences that are denied <a href="#define-a-set-of-titles-and-maximum-occurrences-that-are-denied" id="define-a-set-of-titles-and-maximum-occurrences-that-are-denied"></a>
# The following example denies on scan results with more than 25 occurrences of TAR- or cURL-related issues <a href="#the-following-example-denies-on-scan-results-with-more-than-25-occurrences-of-tar-or-curl-related-issues" id="the-following-example-denies-on-scan-results-with-more-than-25-occurrences-of-tar-or-curl-related-issues"></a>

deny_list := fill_defaults([
 {
  "title": {"value": ".*tar.*", "operator": "~"},
  "maxOccurrences": {"value": 25, "operator": ">="},
 },
 {
  "title": {"value": ".*curl.*", "operator": "~"},
  "maxOccurrences": {"value": 25, "operator": ">="},
 }
])
```html
# Define a set of CVE ages (as old/older than given year) and severities (equal/greater than) that are denied <a href="#define-a-set-of-cve-ages-as-oldolder-than-given-year-and-severities-equalgreater-than-that-are-denied" id="define-a-set-of-cve-ages-as-oldolder-than-given-year-and-severities-equalgreater-than-that-are-denied"></a>
# This example denies CVEs for any of the following filters: <a href="#this-example-denies-cves-for-any-of-the-following-filters" id="this-example-denies-cves-for-any-of-the-following-filters"></a>
# - Critical severities, new (2021 or earlier) <a href="#critical-severities-new-2021-or-earlier" id="critical-severities-new-2021-or-earlier"></a>
# - High severities, old (2018 or earlier) <a href="#high-severities-old-2018-or-earlier" id="high-severities-old-2018-or-earlier"></a>
# - Medium severities, very old (2015 or earlier) <a href="#medium-severities-very-old-2015-or-earlier" id="medium-severities-very-old-2015-or-earlier"></a>

deny_list := fill_defaults([
{
"year": {"value": 2023, "operator": "<="},
"severity": {"value": "Critical", "operator": "=="}
},
{
"year": {"value": 2018, "operator": ">="},
"severity": {"value": "High", "operator": "=="}
},
{
"year": {"value": 214, "operator": "<="},
"severity": {"value": "Medium", "operator": "=="}
}
])
```
```go
package pipeline_environment

# Warn or block if the scan step detects any NEW_CRITICAL or NEW_HIGH vulnerabilities

deny[sprintf("Scan can't contain any NEW_CRITICAL vulnerability '%s'", [input[_].outcome.outputVariables.NEW_CRITICAL])] {
input[_].outcome.outputVariables.NEW_CRITICAL != "0"
}

deny[sprintf("Scan can't contain any high vulnerability '%s'", [input[_].outcome.outputVariables.NEW_HIGH])] {
input[_].outcome.outputVariables.NEW_HIGH != "0"
}
```
# Define a set of Output Variables that are denied <a href="#define-a-set-of-output-variables-that-are-denied" id="define-a-set-of-output-variables-that-are-denied"></a>
deny_list :=([
# Fail if CODE_COVERAGE is less than 50.0 <a href="#fail-if-codecoverage-is-less-than-500" id="fail-if-codecoverage-is-less-than-500"></a>
 {
  "name": "CODE_COVERAGE", "value": 50.0, "operator": "<"
 },
# Optionally define more Output Variables here <a href="#optionally-define-more-output-variables-here" id="optionally-define-more-output-variables-here"></a>
# { <a href="#" id=""></a>
# "name": "HIGH", "value": 0, "operator": ">" <a href="#name-high-value-0-operator-greater" id="name-high-value-0-operator-greater"></a>
# } <a href="#" id=""></a>
])
```html
# Define a set of Output Variables that are denied <a href="#define-a-set-of-output-variables-that-are-denied" id="define-a-set-of-output-variables-that-are-denied"></a>
deny_list :=([
# Fail if EXTERNAL_POLICY_FAILURES count is greater than 0 <a href="#fail-if-externalpolicyfailures-count-is-greater-than-0" id="fail-if-externalpolicyfailures-count-is-greater-than-0"></a>
{
"name": "EXTERNAL_POLICY_FAILURES", "value": 0, "operator": ">"
},
# Optionally define more Output Variables here <a href="#optionally-define-more-output-variables-here" id="optionally-define-more-output-variables-here"></a>
# { <a href="#" id=""></a>
# "name": "HIGH", "value": 0, "operator": ">" <a href="#name-high-value-0-operator-greater" id="name-high-value-0-operator-greater"></a>
# } <a href="#" id=""></a>
])
```
# Deny list: list the BASE_* variables we want to check <a href="#deny-list-list-the-base-variables-we-want-to-check" id="deny-list-list-the-base-variables-we-want-to-check"></a>
deny_list := [

 { "name": "APP_CRITICAL", "value": 0, "operator": ">" },
 { "name": "APP_HIGH", "value": 0, "operator": ">" },
 { "name": "APP_MEDIUM", "value": 0, "operator": ">" },
 { "name": "APP_LOW", "value": 0, "operator": ">" },
 { "name": "APP_INFO", "value": 0, "operator": ">" }
]

#### DO NOT CHANGE THE FOLLOWING SCRIPT <a href="#do-not-change-the-following-script" id="do-not-change-the-following-script"></a>

# Top-level deny <a href="#top-level-deny" id="top-level-deny"></a>
deny[msg] {
 item = deny_list_violations[i][j]
 variable := item.variable
 violation := item.violation

 msg := sprintf("Pipeline blocked: Output Variable ['%s'] value violates deny rule %v", [variable.name, violation])
}

# Collect deny list violations <a href="#collect-deny-list-violations" id="collect-deny-list-violations"></a>
deny_list_violations[violations] {
 input[i].name == "output"
 output_variables := input[i].outcome.outputVariables

 ov_name := object.keys(output_variables)[j]
 violations := [x |
  x := {
   "variable": {"name": ov_name},
   "violation": deny_list[k]
  }
  deny_compare(ov_name, output_variables[ov_name], deny_list[k])
 ]
 count(violations) > 0
}

# Compare helper <a href="#compare-helper" id="compare-helper"></a>
deny_compare(ov_name, ov_value, rule) {
 ov_name == rule.name
 num_compare(to_number(ov_value), rule.operator, rule.value)
}

# Numeric comparison helpers <a href="#numeric-comparison-helpers" id="numeric-comparison-helpers"></a>
num_compare(a, "==", b) := a == b
num_compare(a, "<=", b) := a <= b
num_compare(a, ">=", b) := a >= b
num_compare(a, "<", b) := a < b
num_compare(a, ">", b) := a > b
```html
# Deny list: list the BASE_* variables we want to check <a href="#deny-list-list-the-base-variables-we-want-to-check" id="deny-list-list-the-base-variables-we-want-to-check"></a>
deny_list := [
{ "name": "BASE_CRITICAL", "value": 0, "operator": ">" },
{ "name": "BASE_HIGH", "value": 0, "operator": ">" },
{ "name": "BASE_MEDIUM", "value": 0, "operator": ">" },
{ "name": "BASE_LOW", "value": 0, "operator": ">" },
{ "name": "BASE_INFO", "value": 0, "operator": ">" }
]

# ✅ Skip all checks if BASE_IMAGE_STATUS == "approved"
not ignore_base_vulns(output_variables)

ignore_base_vulns(output_variables) {
status := output_variables["BASE_IMAGE_APPROVED"]
lower(status) == "true"
}

# Configurable inputs: <a href="#configurable-inputs" id="configurable-inputs"></a>
# max_issues - Fail if the number of matching issues exceeds this value <a href="#maxissues-fail-if-the-number-of-matching-issues-exceeds-this-value" id="maxissues-fail-if-the-number-of-matching-issues-exceeds-this-value"></a>
# epss_threshold - EPSS score threshold (in percentage % upto 1 decimal point) <a href="#epssthreshold-epss-score-threshold-in-percentage-percent-upto-1-decimal-point" id="epssthreshold-epss-score-threshold-in-percentage-percent-upto-1-decimal-point"></a>
# epss_percentile_threshold - EPSS Percentile threshold (in percentage % upto 1 decimal point) <a href="#epsspercentilethreshold-epss-percentile-threshold-in-percentage-percent-upto-1-decimal-point" id="epsspercentilethreshold-epss-percentile-threshold-in-percentage-percent-upto-1-decimal-point"></a>

max_issues := 0
epss_threshold := 90.0
epss_percentile_threshold := 90.0

deny_list := fill_defaults([
{
"epssScore": {"value": epss_threshold, "operator": ">"},
},{
"epssPercentile": {"value":epss_percentile_threshold, "operator":">"}
}
])

deny_list_violations[violations] {
input[i].name == "securityTestData"
issue := input[i].outcome.issues[j]

violations := [x |
x := {
"issue": {"id": issue.id, "title": issue.title},
"violation": remove_null(deny_list[k])
}
deny_compare(issue, deny_list[k])
count(x.violation) > 0
]
count(violations) > 0
}

deny[msg] {
# Count unique issue IDs that match ANY rule
unique_issue_ids := {issue.id |
some i, j
input[i].name == "securityTestData"
issue := input[i].outcome.issues[j]
deny_compare(issue, deny_list[_])
}
issue_count := count(unique_issue_ids)
issue_count > max_issues
msg := sprintf("Found %d issue(s) with EPSS defined, which exceeds the maximum allowed of %d ", [issue_count, max_issues])
}

deny_compare(issue, rule) := true if {
num_compare(round_off_one_decimal(issue.details.epss), rule.epssScore.operator, rule.epssScore.value)
num_compare(round_off_one_decimal(issue.details.epssPercentile), rule.epssPercentile.operator, rule.epssPercentile.value)
}

str_compare(a, "==", b) := a == b
str_compare(a, "!", b) := a != b
str_compare(a, "~", b) := regex.match(b, a)
str_compare(a, null, b) := a == b if { b != null}
str_compare(a, null, null) := true

num_compare(a, "==", b) := a == b
num_compare(a, "<=", b) := a <= b
num_compare(a, ">=", b) := a >= b
num_compare(a, "<", b) := a < b
num_compare(a, ">", b) := a > b
num_compare(a, null, b) := a == b if { b != null}
num_compare(a, null, null) := true

semver_compare(a, "<=", b) := semver.compare(b, a) <= 0
semver_compare(a, "<", b) := semver.compare(b, a) < 0
semver_compare(a, "==", b) := semver.compare(b, a) == 0
semver_compare(a, ">", b) := semver.compare(b, a) > 0
semver_compare(a, ">=", b) := semver.compare(b, a) >= 0
semver_compare(a, "!", b) := semver.compare(b, a) == 0
semver_compare(a, "~", b) := regex.match(b, a)
semver_compare(a, null, b) := semver.compare(b, a) == 0 if { b != null}
semver_compare(a, null, null) := true

round_off_one_decimal(score) := result {
result = round(score * 1000) / 10.0
}

get_cve_year(cve, type) := to_number(substring(cve,0,4)) if {
type == "cve"
} else := 1000000

remove_null(obj) := filtered {
filtered := {key: val | val := obj[key]; val.value != null}
}

default_ri(issue) := issue.details.referenceIdentifiers if {
count(issue.details.referenceIdentifiers) != 0
} else := [{
"id": "",
"type": ""
}]

fill_defaults(obj) := list {
defaults := {
"epssScore": {"value": null, "operator": null},
"epssPercentile": {"value": null, "operator": null},
}
list := [x | x := object.union(defaults, obj[_])]
}
```
import future.keywords.if

# maxCISAKnownExploitedIssues: maximum allowed count of CISA KEV issues <a href="#maxcisaknownexploitedissues-maximum-allowed-count-of-cisa-kev-issues" id="maxcisaknownexploitedissues-maximum-allowed-count-of-cisa-kev-issues"></a>
deny_list := fill_defaults([
 {
  "maxCISAKnownExploitedIssues": {"value": 0, "operator": ">"},
 }
])

deny[msg] {
  input[i].name == "securityTestData"
  issues := input[i].outcome.issues
  rule := deny_list[_]

  kev_issues := [issue |
    issue := issues[_]
    issue.details.inKev == true
  ]
  matched_count := count(kev_issues)

  num_compare(matched_count, rule.maxCISAKnownExploitedIssues.operator, rule.maxCISAKnownExploitedIssues.value)

  msg := sprintf("Too many CISA KEV vulnerabilities detected! Found %d issue(s) on the CISA KEV catalog, maximum allowed is %d",
    [matched_count, rule.maxCISAKnownExploitedIssues.value])
}

fill_defaults(obj) := list {
  defaults := {
    "maxCISAKnownExploitedIssues": {"value": null, "operator": null},
  }
  list := [x | x := object.union(defaults, obj[_])]
}
```html
# maxReachableIssuesCount: maximum allowed count of reachable issues <a href="#maxreachableissuescount-maximum-allowed-count-of-reachable-issues" id="maxreachableissuescount-maximum-allowed-count-of-reachable-issues"></a>
deny_list := fill_defaults([
{
"maxReachableIssuesCount": {"value": 0, "operator": ">"},
}
])

# Count reachable issues
reachable_issues := [issue |
issue := issues[_]
issue.reachability == "reachable"
]
matched_count := count(reachable_issues)

# Check if count exceeds the maximum allowed
num_compare(matched_count, rule.maxReachableIssuesCount.operator, rule.maxReachableIssuesCount.value)

msg := sprintf("Too many reachable vulnerabilities detected! Found %d reachable issues, maximum allowed is %d",
[matched_count, rule.maxReachableIssuesCount.value])
}

remove_null(obj) := filtered {
filtered := {x | x := obj[_]; x.value != null}
}

fill_defaults(obj) := list {
defaults := {
"maxReachableIssuesCount": {"value": null, "operator": null},
}
list := [x | x := object.union(defaults, obj[_])]
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness supports policy enforcement through Open Policy Agent \(OPA\) and Rego. You can apply policies in two ways:
- **By scope:** Apply a policy across all pipelines in an account, organization, or project. To configure this, go to [Harness Policy As Code quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md).
- **By stage:** Add a policy step to a pipeline with a policy set and JSON payload to evaluate. Policies run when the pipeline reaches that step, allowing evaluation of resolved expressions and runtime data. To configure this, go to [Add a policy step to a pipeline](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/add-a-governance-policy-step-to-a-pipeline.md).

This topic provides sample policies you can use in policy steps and pipeline-level events such as **On Run** and **On Save**.
### Policy samplesDirect link to heading(policy-samples)

#### Root policy samplesDirect link to heading(root-policy-samples)

This section includes the following sample policy:
**Evaluate secrets in pipeline and only allow secrets that are at the account level**

This rule is set in place to ensure the pipeline yaml does not include secrets at the project level, but will allow secrets at the account level.

#### Connector policy samplesDirect link to heading(connector-policy-samples)

This section includes the following sample policies:
**Enforce authorization type while configuring a Kubernetes connector**

Enforce authorization type to prevent users from setting up connectors that might not be standard or in compliance with the account owner's guidelines.

Here is a sample policy that you can evaluate using the **On Save** event for a Harness connector:

**Enforce access control for a specific connector at runtime while configuring the pipeline**

The administrator can control which users can select a specific connector for pipeline configuration and pipeline execution.

Here is a sample policy to enforce which users and user groups can deploy and build using the connector:

**Enforce the connector naming conventions when users add a new connector**

Administrators can enforce naming conventions for connectors created in the Harness account.

Here is a sample policy to enforce naming conventions for connectors that can be applied using the **On Save** event for connector:

#### Pipeline enforcement policy samplesDirect link to heading(pipeline-enforcement-policy-samples)
**Prevent other developers from deploying into a non-compliant environment**

Administrators can enforce policies to restrict the environments that developers can deploy to.

Here is a sample policy to do this. This policy can be applied using the **On Run** event for a pipeline:

**Enforce the container registry selected for building and publishing code**

Administrators can restrict and prevent users from publishing images to public repos, ensuring that only approved repos can be used.

Here is a sample policy that can be applied using the **On Run** event for a pipeline:

**Prevent users from leveraging steps that are not allowed by the company**

You can restrict developers from using specific steps in their pipelines.

Here is a sample policy that can be applied using the **On Save** and **On Run** events for a pipeline:

**Enforce a deployment freeze via policy**

Administrators can configure a deployment freeze via policy to supplement the [deployment freeze](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-freeze.md) feature. The policy is great for one-off freezes as opposed to recurring freezes.

Here is a sample policy to do this, that can be applied using the **On Run** event for a pipeline:

**Enforce remote pipeline execution from the default branch only if the user is not part of a specific user group**

Users in a specific user group can run remote pipelines from any branch, but others can only run pipelines from the default branch.

**Restrict certain commands from Inline ShellScript or Run Steps**

The following outlines methods to restrict certain commands from being utilized within Shell Scripts or Run Steps. These will apply to templates as well. Note that scripts that are used, but are stored in Harness File Store will not be evaluated as the only YAML informatil that exists within the pipeline will be a reference to the file, and not the content of the file.

For this example, a customer wants to remove any possibility of running `Maven Debug processes`.

**Enforce a Stage Name via Regex**

On Pipeline Save you can enforce a stage to adhere to a specific naming convention.

#### Feature Flag policiesDirect link to heading(feature-flag-policies)
**Enforce flag naming conventions**

Ensure flag names match your organization's naming conventions. Apply this policy using the **On Save** event for a feature flag.

**Enforce allowed flag types**

Ensure only boolean flags can be created. Apply this policy using the **On Creation** event for a feature flag.

**Enforce default flag values**

Ensure flags have default on and off values of `false` to prevent accidentally enabling a flag for all users.

**Enforce flag environment states**

Ensure flags are enabled in a lower environment before they can be enabled in a higher one.

**Enforce flag rules**

Control how flag targeting rules can be configured, including limits on target rules and prerequisites.

**Enforce service change windows**

Ensure flags linked to regulated services can only be modified during an allowed maintenance window.

#### FME Feature Flag policiesDirect link to heading(fme-feature-flag-policies)
**Enforce FME flag naming conventions**

Ensure feature flag names follow your organization's naming convention. For example, names must start with `ff_` and contain only lowercase letters, numbers, and underscores, between 5 and 100 characters long.

**Enforce required tags**

Ensure every feature flag has the required tags for categorization and tracking: `owner`, `team`, `service`, and `component`.

**Require team ownership**

Ensure every feature flag has at least one owner, and that all owners are teams rather than individual users.

#### FME Feature Flag Definition policiesDirect link to heading(fme-feature-flag-definition-policies)
**Enforce flag definition validation rules**

Ensure every feature flag definition has at least two treatments \(`on` and `off`\), that each treatment has a non-empty description, and that the default treatment is always `off`.

#### FME Environment policiesDirect link to heading(fme-environment-policies)
**Enforce environment naming conventions**

Ensure environment names start with a lowercase letter and contain only lowercase letters, numbers, and underscores, between 3 and 100 characters long.

**Require approvals for production environments**

Ensure production environments have approvals enabled and at least one approver configured.

#### FME Segment policiesDirect link to heading(fme-segment-policies)
**Enforce segment naming conventions**

Ensure segment names start with a lowercase letter and contain only lowercase letters, numbers, and underscores, between 3 and 100 characters long.

#### FME Segment Definition policiesDirect link to heading(fme-segment-definition-policies)
**Enforce segment definition validation rules**

Ensure segment definitions meet organizational requirements across standard, rule-based, and large segment types. Rule-based segments must have at least one rule with at least one matcher, all definitions must be active, and large segments warn when no keys are uploaded.

**Exclude high-priority users from rule-based segments**

Ensure all rule-based segment definitions explicitly exclude the `high_priority_users` segment.

#### Template policy samplesDirect link to heading(template-policy-samples)
**Enforce the use of stable templates in a pipeline**

Enforce policies to ensure that the correct version of a template is used in the pipeline.

Here is a sample policy that can be applied using the `On Save` or `On Run` events for a pipeline:

**Enforce an Approval step in a stage template**

Ensure that an Approval Step is configured in a stage template when a user is creating a template. Here is a sample policy that can be applied using the **On Save** event of a template.

**Enforce specific environments to be configured for a stage template**

This policy enforces only allowed environments to be configured on a stage template at design time.

Here is a sample policy that can be applied using the **On Save** of a template.

**Enforce use of an approved stage template in a pipeline**

You can apply this sample policy using the **On Save** or **On Run** events for a pipeline:

**Enforce step templates to be used in a pipeline**

Enforce the usage of a step template in a pipeline. This ensures that correct and approved steps are used.

Here is a sample policy that can be applied using the **On Save** or **On Run** event for a pipeline:

**Enforce the stage structure of a pipeline**

Enforce policies to ensure pipelines are designed with a recommended or mandatory structure.

This ensures that pipeline designers have the freedom to design a pipeline while following the guardrails.

Here is a sample policy that can be applied using the **On Save** event for a pipeline:

**Enforce steps in a pipeline**

Enforce policies to ensure mandatory steps are configured in a pipeline.

**Enforce step order in a pipeline**

Enforce policies for the ordering of steps that are configured in a pipeline.

**Enforce a step is used only in specific pipelines**

The below policy can be applied on pipeline save or on pipeline run. Users can deny a step being used in a particular list of pipelines. In the below example, users can enforce the Jenkins step in a particular list of pipelines.

#### Secret policy samplesDirect link to heading(secret-policy-samples)
**Ensure there are no principals in the secret secrets**

Enforce policies to ensure that the secrets configured in Harness are configured by the correct .

Here is a sample policy that can be applied using the **On Save** event for a secret:

**Enforce secret naming conventions**

Enforce policies to ensure that developers add secrets to Harness with a common naming standard. This makes it easy to identify and manage them.

**Enforce what secrets manager can be used to save secrets.**

Enforce policies to store your secrets in a specific secrets manager.

#### Security Test policy samplesDirect link to heading(security-test-policy-samples)

The Harness Policy Library includes the following [policy samples](../../../../../harness-platform/use-harness-platform/governance/policy-as-code/sample-policy-use-case.md) that make it easy to and enforce them against your scan results.
**Warn or Block vulnerabilities by severity**

Apply a policy to a scan step to warn or block on any vulnerabilities with the specified severity.

You must copy the entire sample code from the OPA policy library, as described in .

Here is a sample policy that you can evaluate using the **On Step** event for a scan step.

This policy sample supports the following vulnerabilities only: `Critical`, `High`, `Medium`, `Low`, and `Info`. To create policies based on output variables such as `NEW_CRITICAL`, go to .

**Warn or Block vulnerabilities by reference ID**

Apply a policy to a scan step to warn or block on any vulnerabilities in a specific list of CVEs or CWEs.

**Warn or Block vulnerabilities by title**

Apply a policy to a scan step to warn or block on any vulnerabilities in a specific list of issue titles.

You can use the `~` operator to find titles based on [Python regular expressions](https://docs.python.org/3/library/re.md).

**Warn or Block vulnerabilities by number of occurrences**

Apply a policy to a scan step to warn or block vulnerabilities based on a set of titles and the maximum allowed number of occurrences for each vulnerability.

**Warn or Block vulnerabilities by CVE age**

Apply a policy to a scan step to warn or block vulnerabilities based on CVEs by severity and age.

**Warn or Block vulnerabilities using STO output variables**

You can create policies based on the [output variables](../../../../../security-testing-orchestration/new-to-sto/key-concepts/output-variables.md) generated by an STO scan step.

For example, suppose you want a policy to warn or block if a scan step finds any new vulnerabilities with severities of Critical or High. In this case, you can with the following OPA code:

**Warn or Block the pipeline based on the code coverage results**

Apply a policy to the scan step to either warn or block the pipeline based on the code coverage value. You can use the sample policy **Security Test - Code Coverage**. Below is a sample policy for reference:

**Warn or Block the pipeline based on external policy failures**

Apply a policy to the scan step to either warn or block the pipeline based on the external policy failures. You can use the sample policy **Security Tests - External Policy Failures**. Below is a sample policy for reference:

**Warn or Block vulnerabilities from application layers of your container image**

Apply a policy to the scan step to either warn or block the pipeline based on the vulnerabilities found in the application layers of your container image. You can use the following sample policy:

**Warn or Block vulnerabilities from base image of your container image**

Apply a policy to the scan step to either warn or block the pipeline based on vulnerabilities found in the base image of your container image.

The following sample policy works as follows:
1. Verifies whether the base image of your container image is approved.
2. If the base image is approved, no further checks are performed and the policy passes.
3. If the base image is not approved, it checks for vulnerabilities in the base image and warns or blocks the pipeline based on the severity count of the vulnerabilities.

**Warn or Block vulnerabilities based on the EPSS score**

Apply a policy to the scan step to either warn or block the pipeline based on the code coverage value. You can use the sample policy **Security Test - EPSS score found in issues.** Below is a sample policy for reference:

**Warn or Block vulnerabilities based on CISA KEV count**

Apply a policy to the scan step to warn or block the pipeline when the number of issues on the [CISA Known Exploited Vulnerabilities \(KEV\) catalog](../../../../../security-testing-orchestration/use-sto/risk-and-priortization/cisa-kev.md) exceeds your threshold. You can use the sample policy **Security Tests – CISA Known Exploited Vulnerabilities**. Below is a sample policy for reference:

**Warn or Block Reachable or Exploitable Vulnerabilities reported by the Harness Scanner**

Apply a policy to the Harness scan step to either warn or block the pipeline based on the reachability or exploitable vulnerabilities reported by the Harness Scanner.

You can use the sample policy Security Tests - Static Reachability of an Issue. Below is a sample policy for reference:

### Related conceptsDirect link to heading(related-concepts)
- [Harness Governance Quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md)
- [Policy step](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/add-a-governance-policy-step-to-a-pipeline.md)

| [Previous Policy as Code for GitOps Applications](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/policy-as-code-for-gitops-applications.md) | [Next Policy as Code FAQs](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/policy-as-code-faqs.md) |

Last updated 1 month ago

Was this helpful?
```
package policy