---
title: "api"
path: /sast-and-sca/prezero/api/api.md
depth: 3
in_degree: 4
out_degree: 2
images_b64: 0
---
## AuthenticationDirect link to heading(authentication)

Use of the Qwiet API requires an access token, which is available via the [Qwiet UI](https://app.shiftleft.io/user/profile).

## AlertingDirect link to heading(alerting)

Notification and alerting related endpoints \(such as webhooks\)

## Set up a webhookDirect link to heading(set-up-a-webhook)

Set up a webhook for the given organization

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/alerting/webhook`

**Authorizations**

*BearerToken*

**Path parameters**

Parameter

`orgID` *\(required\)*

string <uuid> The org ID

**Query parameters**

`version`

integer Default: 2 Enum: 1 2 Example: version=2Webhook configuration version to use \(1 = legacy flow, 2 = normal flow\). Defaults to 2 \(normal flow\) if not specified.

**Request body schema: application/json**

The schema table for this request body is not available on this page. Go to the [OpenAPI specification](https://docs.shiftleft.io/redocusaurus/plugin-redoc-0.yaml) for the full schema.

### ResponsesDirect link to heading(responses)

`200`

Success

`default`

Error

### Request samplesDirect link to heading(request-samples)

Example request body for webhook registration using Bearer token authentication

### Response samplesDirect link to heading(response-samples)

## Delete a webhookDirect link to heading(delete-a-webhook)

Delete the webhook for the given organization

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/alerting/webhook`

### ResponsesDirect link to heading(responses-1)

### Response samplesDirect link to heading(response-samples-1)

## Get a webhookDirect link to heading(get-a-webhook)

Get the webhook url and token ID for the given organization

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/alerting/webhook`

### ResponsesDirect link to heading(responses-2)

### Response samplesDirect link to heading(response-samples-2)

## Get alerting eventsDirect link to heading(get-alerting-events)

Get the list of events that can be subscribed to receive webhook notifications.

`GET https://app.shiftleft.io/api/v4/alerting/events`

### ResponsesDirect link to heading(responses-3)

### Response samplesDirect link to heading(response-samples-3)

## App groupsDirect link to heading(app-groups)

The user-created groups of applications.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-3251cbed-4ae3-4b06-8cad-c8748e49c7ec?action=collection%2Ffork&collection-url=entityId%3D9829310-3251cbed-4ae3-4b06-8cad-c8748e49c7ec%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Read organization app groupsDirect link to heading(read-organization-app-groups)

Return a list of all the organization groups.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/app_groups`

### ResponsesDirect link to heading(responses-4)

### Response samplesDirect link to heading(response-samples-4)

## Read app groupDirect link to heading(read-app-group)

Return information about an app group.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/app_groups/{appGroupName}`

`appGroupName` *\(required\)*

string The group name

### ResponsesDirect link to heading(responses-5)

### Response samplesDirect link to heading(response-samples-5)

## Create or update app groupDirect link to heading(create-or-update-app-group)

Create or update an application group.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/app_groups/{appGroupName}`

Field

`rename`

string A new name for the group \(optional\)

`add_app_ids`

Array of strings The application IDs to add to the group

`remove_app_ids`

Array of strings The application IDs to remove from the group

### ResponsesDirect link to heading(responses-6)

### Request samplesDirect link to heading(request-samples-1)

### Response samplesDirect link to heading(response-samples-6)

## Delete app groupDirect link to heading(delete-app-group)

Deletes an application group.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/app_groups/{appGroupName}`

### ResponsesDirect link to heading(responses-7)

### Response samplesDirect link to heading(response-samples-7)

## App labelsDirect link to heading(app-labels)

The user-created application labels.

[Run in Postman](https://god.gw.postman.com/run-collection/30743751-da3c929b-651f-414c-993c-ee2b2573b2f4?action=collection%2Ffork&collection-url=entityId%3D30743751-da3c929b-651f-414c-993c-ee2b2573b2f4%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Update application labelsDirect link to heading(update-application-labels)

Update the application's labels.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/labels`

`appID` *\(required\)*

string The app ID \(e.g., `HelloQwiet`\)

`add`

Array of strings

`remove`

`clear`

boolean A boolean flag that is true when all labels should be removed from the application

### ResponsesDirect link to heading(responses-8)

### Request samplesDirect link to heading(request-samples-2)

### Response samplesDirect link to heading(response-samples-8)

## ApplicationsDirect link to heading(applications)

The applications submitted for analysis by Qwiet AI by Harness.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-e9d0bf19-30bd-46f4-b40c-9df03d2a463a?action=collection%2Ffork&collection-url=entityId%3D9829310-e9d0bf19-30bd-46f4-b40c-9df03d2a463a%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Create AppsDirect link to heading(create-apps)

Create one or more apps owned by an organization and potentially assigned to a team.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps`

**Request body schema: application/json** *\(array\)*

`id` *\(required\)*

string\[a-zA-Z0-9\]\(\[a-zA-Z0-9\_:.-\]\*\[a-zA-Z0-9\]\)? the id of the app

`name`

string the user friendly name of the app

`team_id`

string the id of the team the app belongs to

`base_branch`

string the name of the principal branch of the app.

### ResponsesDirect link to heading(responses-9)

### Request samplesDirect link to heading(request-samples-3)

### Response samplesDirect link to heading(response-samples-9)

## List appsDirect link to heading(list-apps)

Return a list of the apps owned by the org.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps`

### ResponsesDirect link to heading(responses-10)

### Response samplesDirect link to heading(response-samples-10)

## Delete appDirect link to heading(delete-app)

Delete an app owned by an organization.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}`

### ResponsesDirect link to heading(responses-11)

### Response samplesDirect link to heading(response-samples-11)

## Read appDirect link to heading(read-app)

Return an app owned by an organization.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}`

### ResponsesDirect link to heading(responses-12)

### Response samplesDirect link to heading(response-samples-12)

## List app branchesDirect link to heading(list-app-branches)

Return a list of the branches of a specific app scanned for an org.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/branches`

`app`

string App name

`from`

integer The earliest scan time for a branch to be included. Value should be a Unix timestamp \(in seconds\). Defaults to 1 week ago

`until`

integer The latest scan time for a branch to be included. Value should be a Unix timestamp \(in seconds\). Defaults to now

### ResponsesDirect link to heading(responses-13)

### Response samplesDirect link to heading(response-samples-13)

## Read app configDirect link to heading(read-app-config)

Return the configuration of an application.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/configuration`

### ResponsesDirect link to heading(responses-14)

### Response samplesDirect link to heading(response-samples-14)

## Update app configDirect link to heading(update-app-config)

Update the app's configuration.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/configuration`

### ResponsesDirect link to heading(responses-15)

### Request samplesDirect link to heading(request-samples-4)

### Response samplesDirect link to heading(response-samples-15)

## Patch app configDirect link to heading(patch-app-config)

Partially update the app's configuration. Only fields present in the request body will be updated; all other fields are preserved. This is safer than PUT when you only need to change a subset of the configuration.

`PATCH https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/configuration`

### ResponsesDirect link to heading(responses-16)

### Request samplesDirect link to heading(request-samples-5)

### Response samplesDirect link to heading(response-samples-16)

## Update Application Default BranchDirect link to heading(update-application-default-branch)

Update the application's default branch.

`PATCH https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/configuration/default_branch`

`default_branch` *\(required\)*

string The repository's default branch

### ResponsesDirect link to heading(responses-17)

### Request samplesDirect link to heading(request-samples-6)

### Response samplesDirect link to heading(response-samples-17)

## Read merged app configDirect link to heading(read-merged-app-config)

Return the effective configuration of an application by combining the organization configuration and the configuration of a potentially assigned team as defaults first, before merging in the actual app configuration on top, overriding those defaults.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/configuration/merged`

### ResponsesDirect link to heading(responses-18)

### Response samplesDirect link to heading(response-samples-18)

## AutoFixDirect link to heading(autofix)

The AutoFix suggestions for findings in applications. Harness SAST and SCA AutoFix uses large language models \(LLMs\) to generate potential code fix suggestions for findings produced by Qwiet AI by Harness analyses.

[Run in Postman](https://god.gw.postman.com/run-collection/30743751-b06912bf-f25e-46a3-92c1-c12ba2ef162a?action=collection%2Ffork&collection-url=entityId%3D30743751-b06912bf-f25e-46a3-92c1-c12ba2ef162a%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Get the number of fixes available per compoundDirect link to heading(get-the-number-of-fixes-available-per-compound)

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/stats/num_fixes_per_compound`

### ResponsesDirect link to heading(responses-19)

### Response samplesDirect link to heading(response-samples-19)

## Read Recommended Fix if it existsDirect link to heading(read-recommended-fix-if-it-exists)

Retrieve the recommended fix for a specific finding if it exists

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}/recommended_fix`

`findingID` *\(required\)*

string The finding ID

### ResponsesDirect link to heading(responses-20)

### Response samplesDirect link to heading(response-samples-20)

## Read finding's fix if it existsDirect link to heading(read-findings-fix-if-it-exists)

Retrieve the fix for a specific finding if it exists. This feature is disabled by default. Contact Qwiet AI Customer Success if you need assistance.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}/fixes`

### ResponsesDirect link to heading(responses-21)

### Response samplesDirect link to heading(response-samples-21)

## Azure BoardsDirect link to heading(azure-boards)

The endpoints to manage the Azure Boards integration.

## Get azureboard authorization statusDirect link to heading(get-azureboard-authorization-status)

Get azureboard authorization status for organization

`GET https://app.shiftleft.io/api/v4/azureboard/authorization/orgs/{orgID}/status`

### ResponsesDirect link to heading(responses-22)

Success \(Authorized\)

### Response samplesDirect link to heading(response-samples-22)

## azureboard authorization at the org levelDirect link to heading(azureboard-authorization-at-the-org-level)

azureboard authorization at the org level

`GET https://app.shiftleft.io/api/v4/azureboard/authorization/orgs/{orgID}`

### ResponsesDirect link to heading(responses-23)

`302`

Redirect

### Response samplesDirect link to heading(response-samples-23)

## AzureCallback is authorized redirect\url in oAuth2 appDirect link to heading(azurecallback-is-authorized-redirecturl-in-oauth2-app)

AzureCallback is authorized redirect\_url in oAuth2 app

`GET https://app.shiftleft.io/api/v4/azureboard/callback`

### ResponsesDirect link to heading(responses-24)

Error redirect

## Get AzureBoard AssociationDirect link to heading(get-azureboard-association)

Get AzureBoard Association

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/integrations/azureboard/association`

### ResponsesDirect link to heading(responses-25)

`404`

No azure project is associated with the application

### Response samplesDirect link to heading(response-samples-24)

## Update AzureBoard AssociationDirect link to heading(update-azureboard-association)

Update AzureBoard Association

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/integrations/azureboard/association`

`azure_org_name` *\(required\)*

string The name of the Azure DevOps organization.

`azure_project_name` *\(required\)*

string The name of the Azure DevOps project.

`finding_work_item_type`

string Work item type that will be used to create work items

### ResponsesDirect link to heading(responses-26)

`400`

Bad Request

`403`

UnAuthorized

Not Found

### Request samplesDirect link to heading(request-samples-7)

### Response samplesDirect link to heading(response-samples-25)

## Get AzureBoard AssociationDirect link to heading(get-azureboard-association-1)

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/integrations/azureboard/association`

### ResponsesDirect link to heading(responses-27)

### Response samplesDirect link to heading(response-samples-26)

## Get Azure organizationsDirect link to heading(get-azure-organizations)

Get Azure organizations

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/integrations/azureboard/organizations`

### ResponsesDirect link to heading(responses-28)

### Response samplesDirect link to heading(response-samples-27)

## Get azureboard association by finding idDirect link to heading(get-azureboard-association-by-finding-id)

Get azureboard association by finding id

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/integrations/azureboard/findings/{findingID}`

### ResponsesDirect link to heading(responses-29)

### Response samplesDirect link to heading(response-samples-28)

## Puts azureboard association by finding idsDirect link to heading(puts-azureboard-association-by-finding-ids)

Puts azureboard association by finding ids

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/integrations/azureboard/findings`

### ResponsesDirect link to heading(responses-30)

### Request samplesDirect link to heading(request-samples-8)

### Response samplesDirect link to heading(response-samples-29)

## BranchesDirect link to heading(branches)

The branch information for Qwiet AI by Harness scans of applications.

## List application scans branchesDirect link to heading(list-application-scans-branches)

Return the list of branches of an application that have been scanned, not to be confused with the soon to be deprecated /branches endpoint.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scanbranches`

### ResponsesDirect link to heading(responses-31)

### Response samplesDirect link to heading(response-samples-30)

## CommentsDirect link to heading(comments)

The text threads \(with individual comments ordered by time\) attached to findings.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-49dbc330-9cb4-4dac-9257-a9cc79b1103c?action=collection%2Ffork&collection-url=entityId%3D9829310-49dbc330-9cb4-4dac-9257-a9cc79b1103c%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Create app finding commentDirect link to heading(create-app-finding-comment)

Create a comment on a finding.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}/comments`

`comment`

string The text of the comment

### ResponsesDirect link to heading(responses-32)

### Request samplesDirect link to heading(request-samples-9)

### Response samplesDirect link to heading(response-samples-31)

## List app finding commentsDirect link to heading(list-app-finding-comments)

Return a list of the finding's comments thread.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}/comments`

### ResponsesDirect link to heading(responses-33)

### Response samplesDirect link to heading(response-samples-32)

## Read specific comment for a findingDirect link to heading(read-specific-comment-for-a-finding)

Read a comment for a specific finding for an app.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}/comments/{commentID}`

`commentID` *\(required\)*

string The comment ID

### ResponsesDirect link to heading(responses-34)

### Response samplesDirect link to heading(response-samples-33)

## Multi-Language AppsDirect link to heading(multi-language-apps)

Multi-Language Apps are groups of applications that are scanned together as a single application. This is useful for applications that are a compound of various programming languages and configurations of frameworks.

## Un/Archive CompoundDirect link to heading(unarchive-compound)

Toggle the archived status of a compound

`PATCH https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}`

`compoundName` *\(required\)*

string A compound's name

**Request body schema: application/json** *\(required\)*

`is_archived` *\(required\)*

boolean Whether to archive the compound \(true\) or unarchive it \(false\)

### ResponsesDirect link to heading(responses-35)

### Request samplesDirect link to heading(request-samples-10)

### Response samplesDirect link to heading(response-samples-34)

## List scans in a compound, returning a subset of the scan summary informationDirect link to heading(list-scans-in-a-compound-returning-a-subset-of-the-scan-summary-information)

The full information we can return about a scan is a lot of data, which slows down a UI that only wants to present a subset of it to the user. This endpoint returns only the subset actually needed for rendering that UI. As such it's meant for internal use only, but is documented because other API users may find it useful for similar reasons.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/scans/streamlined`

`limit`

integer \[ 1 .. 100 \] Default: 10 The number of scans to return.

`branch`

string Only consider scans on this branch.

`upto`

integer Only list scans created before this time \(given in nanoseconds since the UNIX Epoch\).

### ResponsesDirect link to heading(responses-36)

### Response samplesDirect link to heading(response-samples-35)

## Read compound scanDirect link to heading(read-compound-scan)

Retrieve details for a specific scan of a compound

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/scans/{scanID}`

`scanID` *\(required\)*

string The ID of the scan to retrieve

`archived`

boolean If present, includes archived compounds

### ResponsesDirect link to heading(responses-37)

### Response samplesDirect link to heading(response-samples-36)

## Read branches for compoundDirect link to heading(read-branches-for-compound)

List all the branches for a specific compound

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/branches`

### ResponsesDirect link to heading(responses-38)

### Response samplesDirect link to heading(response-samples-37)

## List Scans of CompoundDirect link to heading(list-scans-of-compound)

List all scans for a specific compound

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/scans`

`status`

string Enum: "completed" "running" "failed" Filter scans by status

string Filter scans by branch

integer The number of scans to return \(must be between 1 and 50, inclusive\). The default is 10 scans

### ResponsesDirect link to heading(responses-39)

### Response samplesDirect link to heading(response-samples-38)

## List CompoundsDirect link to heading(list-compounds)

List all compounds for an organization

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds`

boolean If present, returns archived compounds \(true\) or non-archived compounds \(false\)

`page`

integer >= 1 Default: 1 Page number

`per_page`

integer \[ 1 .. 100 \] Default: 20 Number of items per page

### ResponsesDirect link to heading(responses-40)

### Response samplesDirect link to heading(response-samples-39)

## Read shallow compoundDirect link to heading(read-shallow-compound)

Returns a shallow compound object, which includes the compound's ID, name, and description.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/shallow/{compoundID}`

`compoundID` *\(required\)*

string <uuid> A compound's ID

### ResponsesDirect link to heading(responses-41)

### Response samplesDirect link to heading(response-samples-40)

## Read shallow compound by IDDirect link to heading(read-shallow-compound-by-id)

Returns a shallow compound object by its ID, which includes the compound's ID, name, and the IDs of the apps that are part of the compound.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/byid/{compoundID}/shallow`

### ResponsesDirect link to heading(responses-42)

### Response samplesDirect link to heading(response-samples-41)

## Read shallow compound by nameDirect link to heading(read-shallow-compound-by-name)

Returns a shallow compound object by its name. If no compound is found with the given name, falls back to looking up a project with that name.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/byname/{compoundName}/shallow`

### ResponsesDirect link to heading(responses-43)

### Response samplesDirect link to heading(response-samples-42)

## Delete compoundDirect link to heading(delete-compound)

Deletes a compound and all of its associated apps.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/{compoundID}`

### ResponsesDirect link to heading(responses-44)

### Response samplesDirect link to heading(response-samples-43)

## Read full compoundDirect link to heading(read-full-compound)

Returns a full compound object, which includes the compound's ID, name, description, and the IDs of the apps that are part of the compound.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/full/{compoundID}`

### ResponsesDirect link to heading(responses-45)

### Response samplesDirect link to heading(response-samples-44)

## FindingsDirect link to heading(findings)

The results of a Qwiet AI by Harness scan \(which can include vulnerabilities, secrets, or insights\).

## List app findingsDirect link to heading(list-app-findings)

List findings for the specified app. Results are filtered to a single scan \(by default, this is the latest scan\).

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings`

`type`

string The type of findings. Accepted values are `oss_vuln`, `vuln`, and `secret`

`severity`

string \(Severity\) Enum: "low" "medium" "high" "critical" The severity filter

`tags`

Array of strings The scan tags to filter by \(e.g., `branch=main`\)

`finding_tags`

Array of strings Example: finding\_tags=category=XSSThe findings' filtering tag

`assignee`

string The email addresses of users assigned to this finding

`assignment`

string \(Assignment\) Enum: "unassigned" "assigned" The assignment status filter. By default, all findings, both `unassigned` and `assigned`, are returned.

`category`

string The category filter

`details_tags`

Array of strings The filter for the finding's details tags

string \(Status\) Enum: "unset" "fixed" "ignored" "3rdparty" "any" The status filter. By default, only `unset` findings are included.

`sort`

string How to sort results; defaults to ID

`order`

string Enum: "desc" "asc" Direction of the sort; defaults to descending

`only_counts`

boolean Whether to include only finding counts; excludes the list of findings

integer The page of results to fetch. Results are not guaranteed to be deterministic using this approach; we recommended using the `next_page` URL in a paginated response

integer Number of results per page; defaults to 50

string Version to filter findings for; defaults to the latest scan

`scan`

string ID of the scan to filter to; defaults to the latest scan

`source`

string^scan\\\\d\+\|tag\\\\w=\\w$ Example: source=scan.128\|tag.branch=samplebranchThe source scan for a comparision

`diff`

string \(Diff\) Enum: "new" "regression" "common" "fixed" Return a diff of findings \(as compared to the source\)

`fields`

Array of stringsItems Enum: "-description" "-details" "-related\_findings" Specifies the fields included or excluded in the response.

### ResponsesDirect link to heading(responses-46)

### Response samplesDirect link to heading(response-samples-45)

## List compound findings DeprecatedDirect link to heading(list-compound-findings-deprecated)

DEPRECATED - use /orgs/\{orgID\}/compounds/byname/\{compoundName\}/findings instead. List findings for the specified compound. Results are filtered to a single scan \(by default, this is the latest scan\).

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/findings`

### ResponsesDirect link to heading(responses-47)

### Response samplesDirect link to heading(response-samples-46)

## List compound findingsDirect link to heading(list-compound-findings)

List findings for the specified compound. Results are for a single polyglot scan \(by default, this is the latest scan\).

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/byname/{compoundName}/findings`

### ResponsesDirect link to heading(responses-48)

### Response samplesDirect link to heading(response-samples-47)

## Read app finding detailDirect link to heading(read-app-finding-detail)

Read the details for a single finding

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}`

### ResponsesDirect link to heading(responses-49)

### Response samplesDirect link to heading(response-samples-48)

## Set finding statusDirect link to heading(set-finding-status)

Set the current status for a finding

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}/status`

string Enum: "fixed" "ignore" "codeviolationfixed" "codeviolationignore" "codeviolationremovestatus" The status to be set; leaving it blank will remove status

`optional_comment`

string Optional text to be used as the comment that is created along with every status.

### ResponsesDirect link to heading(responses-50)

### Request samplesDirect link to heading(request-samples-11)

### Response samplesDirect link to heading(response-samples-49)

## Set finding assigneeDirect link to heading(set-finding-assignee)

Set the current assignee for a finding

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings/{findingID}/assignment`

string The email of the person to be assigned to the finding

### ResponsesDirect link to heading(responses-51)

### Request samplesDirect link to heading(request-samples-12)

### Response samplesDirect link to heading(response-samples-50)

## Set multiple findings statusDirect link to heading(set-multiple-findings-status)

Set the current status for multiple findings

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings_status`

`findings`

Array of integers

### ResponsesDirect link to heading(responses-52)

### Request samplesDirect link to heading(request-samples-13)

### Response samplesDirect link to heading(response-samples-51)

## Set multiple findings assigneeDirect link to heading(set-multiple-findings-assignee)

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/findings_assignment`

string The email of the person to be assigned to the findings

### ResponsesDirect link to heading(responses-53)

### Request samplesDirect link to heading(request-samples-14)

### Response samplesDirect link to heading(response-samples-52)

## Read the SCA packages of a compound scanDirect link to heading(read-the-sca-packages-of-a-compound-scan)

Return information about the packages found in a scan of an app

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/sca/packages`

`polyglot_scan`

integer Example: polyglot\_scan=42Polyglot scan ID of the scan to filter to; defaults to the latest scan.

`scan_version`

string Example: scan\_version=9b7e138e1b16dc5261803cceffb86c36800c2c7fThe version of which to get the latest scan. This is usually a SHA1. Ignored if polyglot\_scan is given.

`scan_branch`

string Example: scan\_branch=feature/1234The branch of which to get the latest scan. Ignored if polygot\_scan or scan\_version are given.

`scan_tag`

string^\(?<key>.\*?\)\_\_eq\_\_\(?<value>.\*\)$ Tags passed to the analyzer at scan time. Ignored if polygot\_scan, scan\_version, or scan\_branch are given.

`scan_platform`

string \(ScanPlatform\) Enum: "java" "go" "csharp" "javascript" "c" "python" "terraform\_hcl" "ruby" "php" "fuzzytestlang" "kotlin" "javasrc" "pythonsrc" "jssrc" "secrets" "swiftsrc" "plsql" "apex" "groovy" The analysis platform. Cannot be specified together with scan\_language.

`scan_language`

string \(ScanLanguage\) Enum: "java" "go" "csharp" "javascript" "c" "python" "terraform\_hcl" "ruby" "php" "fuzzytestlang" "kotlin" "swift" "plsql" "apex" "groovy" The analysis language. Cannot be specified together with scan\_platform.

string Enum: "package" "container\_package" Example: type=packageThe package finding types to include.

`tag`

string Example: tag=package\_type\_\_eq\_\_alpinea tag query used to filter the findings

integer \[ 1 .. 10000 \] Default: 100 The number of results per page.

integer >= 1 Default: 1 The specific page of the results to fetch.

string Enum: "package" "url" "name" "namespace" "type" "version" "license" "created\_at" "num\_vulns" "num\_reachable" "num\_exploitable" How to sort results; defaults to ID

### ResponsesDirect link to heading(responses-54)

### Response samplesDirect link to heading(response-samples-53)

## Read the count of multiple tags of an app.Direct link to heading(read-the-count-of-multiple-tags-of-an-app)

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/sca/packages`

integer Example: scan=42The ID of the scan to filter to. Defaults to the latest scan.

string Example: branch=feature/1234The branch of which to get the latest scan.

### ResponsesDirect link to heading(responses-55)

### Response samplesDirect link to heading(response-samples-54)

## List org findingsDirect link to heading(list-org-findings)

Return all findings for the org.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/findings`

### ResponsesDirect link to heading(responses-56)

### Response samplesDirect link to heading(response-samples-55)

## Read org findings summaryDirect link to heading(read-org-findings-summary)

Return a summary of findings for the org.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/findings/summary`

`default_branch`

boolean Return findings from scans of the app's configured default branch

### ResponsesDirect link to heading(responses-57)

### Response samplesDirect link to heading(response-samples-56)

## Organization BackupDirect link to heading(organization-backup)

The endpoints for downloading backups of an organization's data.

## Download Organization BackupDirect link to heading(download-organization-backup)

Downloads the backup for the specified organization.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/backup/download`

`backup_id`

string Backup ID to filter to; defaults to the latest backup.

### ResponsesDirect link to heading(responses-58)

Organization backup file streamed as a `.tar.gz` download

### Response samplesDirect link to heading(response-samples-57)

## List Organization BackupsDirect link to heading(list-organization-backups)

Lists the existing backups for the specified organization.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/backup`

### ResponsesDirect link to heading(responses-59)

### Response samplesDirect link to heading(response-samples-58)

## OrganizationsDirect link to heading(organizations)

The logical grouping \(e.g., tenant/account\) within Qwiet that defines a set of users, teams, and applications.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-f0ae38d5-6c27-41a9-a1c3-9721d39f5df0?action=collection%2Ffork&collection-url=entityId%3D9829310-f0ae38d5-6c27-41a9-a1c3-9721d39f5df0%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Download audit log CSVDirect link to heading(download-audit-log-csv)

Download the CSV formatted audit log for an organization for a specific month. This feature is disabled by default. Contact Qwiet AI Customer Success to enable it.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/audit/csv/{auditYear}/{auditMonth}`

`auditYear` *\(required\)*

number The year for a requested report

`auditMonth` *\(required\)*

number The month for a requested report

### ResponsesDirect link to heading(responses-60)

## Upsert check-analysis ConfigurationDirect link to heading(upsert-check-analysis-configuration)

Upload configuration file for the `check-analysis` server-side configuration and returns the hash of the uploaded file when successful. The reference here takes no tag, just a name.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/checkanalysis/policies/{reference}`

`reference` *\(required\)*

string the reference

string the tags

`useDefaults`

boolean whether to apply the default versioning mechanism

**Request body schema: application/yaml**

string <binary>

### ResponsesDirect link to heading(responses-61)

### Response samplesDirect link to heading(response-samples-59)

## Resolve check-analysis ConfigurationDirect link to heading(resolve-check-analysis-configuration)

Resolve the given reference \(name plus a tag, which is usually a version number\) and return the raw file back to the caller.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/checkanalysis/policies/{reference}`

### ResponsesDirect link to heading(responses-62)

### Response samplesDirect link to heading(response-samples-60)

## List check-analysis ConfigurationsDirect link to heading(list-check-analysis-configurations)

List all check-analysis configurations for the given

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/checkanalysis/policies`

string Any names to filter for, only those policies tagged with these names will be returned

### ResponsesDirect link to heading(responses-63)

### Response samplesDirect link to heading(response-samples-61)

## Returns the audit log report for the org's SCM secretsDirect link to heading(returns-the-audit-log-report-for-the-orgs-scm-secrets)

Returns the audit log report for the org's SCM secrets, showing the number of times secrets were attempted to be committed to a repository. The report can be grouped by project or user. One of the 'by-project' or 'by-user' query parameters must be specified.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/scm-secrets-audit-log`

`days`

integer Default: 31 Specifies the number of days for which the audit log should be calculated; defaults to 31.

`by-project`

boolean If present, the report will be grouped by project.

`by-user`

boolean If present, the report will be grouped by user.

### ResponsesDirect link to heading(responses-64)

### Response samplesDirect link to heading(response-samples-62)

## Update org configurationDirect link to heading(update-org-configuration)

Update configuration options for the organization. Note that this endpoint will overwrite all configuration existing configuration options. We recommend using the GET endpoint to obtain the current configuration for your records before proceeding. Alternatively, if you intend to change only analysis configuration, then you can use UpdateOrgAnalysisConfig endpoint

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/configuration`

### ResponsesDirect link to heading(responses-65)

### Request samplesDirect link to heading(request-samples-15)

### Response samplesDirect link to heading(response-samples-63)

## Patch org configurationDirect link to heading(patch-org-configuration)

Partially update configuration options for the organization. Only fields present in the request body will be updated; all other fields are preserved. This is safer than PUT when you only need to change a subset of the configuration.

`PATCH https://app.shiftleft.io/api/v4/orgs/{orgID}/configuration`

### ResponsesDirect link to heading(responses-66)

### Request samplesDirect link to heading(request-samples-16)

### Response samplesDirect link to heading(response-samples-64)

## Read org configurationDirect link to heading(read-org-configuration)

Return the configuration options for the organization

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/configuration`

### ResponsesDirect link to heading(responses-67)

### Response samplesDirect link to heading(response-samples-65)

## Read AutoFix configuration for the organizationDirect link to heading(read-autofix-configuration-for-the-organization)

Return the AutoFix configuration options for the organization

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/autofix_configuration`

### ResponsesDirect link to heading(responses-68)

### Response samplesDirect link to heading(response-samples-66)

## Update org analysis configurationDirect link to heading(update-org-analysis-configuration)

Create analysis analysis configuration options for the organization. Doesn't touch other parts of configuration \(like e.g. default\_saml\_config\)

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/configuration/analysis`

### ResponsesDirect link to heading(responses-69)

### Request samplesDirect link to heading(request-samples-17)

### Response samplesDirect link to heading(response-samples-67)

## Update org analysis configurationDirect link to heading(update-org-analysis-configuration-1)

Update analysis analysis configuration options for the organization. Doesn't touch other parts of configuration \(like e.g. default\_saml\_config\)

`PATCH https://app.shiftleft.io/api/v4/orgs/{orgID}/configuration/analysis`

### ResponsesDirect link to heading(responses-70)

### Request samplesDirect link to heading(request-samples-18)

### Response samplesDirect link to heading(response-samples-68)

## RBAC \(users and teams\)Direct link to heading(rbac-users-and-teams)

Roles-based access control \(RBAC\) allows you to control the permissions users in an organization are granted.

The permissions granted to a user are additive. The base level of a user's permission is determined by their role in the organization.

A team represents a group of users and the applications that group of users can access. Users are granted additional permissions based on their team role.

Users can belong to multiple teams, but an application can only belong to one team.

You can use the `TEAM_DEFINED` organization role to limit user access to only the apps assigned to their team.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-c002d05e-2fae-4914-8629-54cff59e1e6b?action=collection%2Ffork&collection-url=entityId%3D9829310-c002d05e-2fae-4914-8629-54cff59e1e6b%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## List rolesDirect link to heading(list-roles)

Return a list of roles an org has available to use \(includes only the roles that are managed by Qwiet\). Note that the ID and role ID for a CI token are also used for access tokens. The ID and role ID for an integration token are also used for a Jira integration token.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/roles`

### ResponsesDirect link to heading(responses-71)

### Response samplesDirect link to heading(response-samples-69)

## Create custom RBAC roleDirect link to heading(create-custom-rbac-role)

Creates a custom RBAC role for the provided organization

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/roles`

`name` *\(required\)*

string The name of the role

`description`

string The description of the role

`scopes` *\(required\)*

Array of strings \(Scope\) \[^\\w\+:\\w\+$\|^\\w\+:\\$\] The array of scopes that are granted by the role

`role_type`

string \(RoleType\) Enum: "team" "organization" "qwiet" The type of role. This is used to categorize roles and determine in what context they can be used. Team roles can only be used in teams, organization roles can be used across the organization, and qwiet roles are predefined roles. Note that 'qwiet' type is reserved for system-defined roles and cannot be used when creating or updating custom roles.

### ResponsesDirect link to heading(responses-72)

`201`

Created

`409`

Conflict

### Request samplesDirect link to heading(request-samples-19)

### Response samplesDirect link to heading(response-samples-70)

## Update RBAC roleDirect link to heading(update-rbac-role)

Update the scopes of an existing RBAC role.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/roles/{rbacRoleID}`

`rbacRoleID` *\(required\)*

string <uuid> The role ID

### ResponsesDirect link to heading(responses-73)

### Request samplesDirect link to heading(request-samples-20)

### Response samplesDirect link to heading(response-samples-71)

## Delete a custom RBAC roleDirect link to heading(delete-a-custom-rbac-role)

Deletes a custom RBAC role for the provided organization. This operation only applies to custom roles and will not delete built-in system roles.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/roles/{rbacRoleID}`

### ResponsesDirect link to heading(responses-74)

Successfully deleted the role

Role not found

### Response samplesDirect link to heading(response-samples-72)

## List available RBAC scopesDirect link to heading(list-available-rbac-scopes)

Returns a list of RBAC scopes available for an organization to use when creating custom roles. These will match directly with the Super Admin role scopes.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/scopes`

### ResponsesDirect link to heading(responses-75)

### Response samplesDirect link to heading(response-samples-73)

## List usersDirect link to heading(list-users)

Returns a list users in the organization, along with their team membership and roles, it allows filter by email.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/users`

`email` *\(required\)*

string <email> The user's email

### ResponsesDirect link to heading(responses-76)

### Response samplesDirect link to heading(response-samples-74)

## Update userDirect link to heading(update-user)

Update a user

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/users/{userIDv2}`

`userIDv2` *\(required\)*

string <uuid> The user's ID

`org_role` *\(required\)*

string Enum: "SUPER\_ADMIN" "POWER\_USER" "MEMBER" "GUEST" "TEAM\_DEFINED" The role that should be assigned to the user.

### ResponsesDirect link to heading(responses-77)

### Request samplesDirect link to heading(request-samples-21)

### Response samplesDirect link to heading(response-samples-75)

## Delete userDirect link to heading(delete-user)

Delete a user

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/users/{userIDv2}`

### ResponsesDirect link to heading(responses-78)

### Response samplesDirect link to heading(response-samples-76)

## List human groupsDirect link to heading(list-human-groups)

Return a list of human groups in the organization.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/groups`

string The human group name, case sensitive

`iname`

string The human group name, case insensitive

### ResponsesDirect link to heading(responses-79)

### Response samplesDirect link to heading(response-samples-77)

## Create teamDirect link to heading(create-team)

Create a new team for an organization.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams`

### ResponsesDirect link to heading(responses-80)

### Request samplesDirect link to heading(request-samples-22)

### Response samplesDirect link to heading(response-samples-78)

## List teamsDirect link to heading(list-teams)

Return a list of all teams within an organization.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams`

`teamName`

string The team name

`no_members`

boolean Value: true Indicates whether or not to include the team members in the response

### ResponsesDirect link to heading(responses-81)

### Response samplesDirect link to heading(response-samples-79)

## Update the members of a teamDirect link to heading(update-the-members-of-a-team)

Update the members of a team.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/membership`

`rbacTeamID` *\(required\)*

string <uuid> The team ID

### ResponsesDirect link to heading(responses-82)

### Request samplesDirect link to heading(request-samples-23)

### Response samplesDirect link to heading(response-samples-80)

## Update a team's applicationsDirect link to heading(update-a-teams-applications)

Update the apps assigned to a team.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/apps`

`version` *\(required\)*

integer The team configuration version

`add_applications`

Array of strings A list of the applications to add to the team

`force_app_inclusion`

boolean Whether the app should be added if it belongs to another team. The app will be removed from the conflicting team if added

`remove_applications`

Array of strings A list of the application IDs to remove from the team

### ResponsesDirect link to heading(responses-83)

### Request samplesDirect link to heading(request-samples-24)

### Response samplesDirect link to heading(response-samples-81)

## Update the metadata of a teamDirect link to heading(update-the-metadata-of-a-team)

Update the metadata of a team.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/metadata`

`change_name`

string The team's new name

### ResponsesDirect link to heading(responses-84)

### Request samplesDirect link to heading(request-samples-25)

### Response samplesDirect link to heading(response-samples-82)

## Read teamDirect link to heading(read-team)

Return information about a team.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}`

### ResponsesDirect link to heading(responses-85)

### Response samplesDirect link to heading(response-samples-83)

## Update a teamDirect link to heading(update-a-team)

Update a team within an organization.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}`

### ResponsesDirect link to heading(responses-86)

### Request samplesDirect link to heading(request-samples-26)

### Response samplesDirect link to heading(response-samples-84)

## Delete teamDirect link to heading(delete-team)

Delete a team within an organization.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}`

integer The team's configuration version

### ResponsesDirect link to heading(responses-87)

### Request samplesDirect link to heading(request-samples-27)

### Response samplesDirect link to heading(response-samples-85)

## List groupsDirect link to heading(list-groups)

Return a list of all groups within a team.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/groups`

### ResponsesDirect link to heading(responses-88)

### Response samplesDirect link to heading(response-samples-86)

## Create or update groupDirect link to heading(create-or-update-group)

Create or update a group within a team.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/groups`

### ResponsesDirect link to heading(responses-89)

### Request samplesDirect link to heading(request-samples-28)

### Response samplesDirect link to heading(response-samples-87)

## Read groupDirect link to heading(read-group)

Return information about a group.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/groups/{groupID}`

`groupID` *\(required\)*

string <uuid> A human group's ID

### ResponsesDirect link to heading(responses-90)

### Response samplesDirect link to heading(response-samples-88)

## Update groupDirect link to heading(update-group)

Update a group's role within a team.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/groups/{groupID}`

`team_role`

### ResponsesDirect link to heading(responses-91)

### Request samplesDirect link to heading(request-samples-29)

### Response samplesDirect link to heading(response-samples-89)

## Remove group from teamDirect link to heading(remove-group-from-team)

Remove a group's membership to a team.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/groups/{groupID}`

### ResponsesDirect link to heading(responses-92)

### Response samplesDirect link to heading(response-samples-90)

## Read Team groupDirect link to heading(read-team-group)

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/groups/{groupID}`

### ResponsesDirect link to heading(responses-93)

### Response samplesDirect link to heading(response-samples-91)

## ReportsDirect link to heading(reports)

The summaries of applications and their findings for a specific organization.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-b675d7af-bdd5-49a4-982b-4e57c4f4a44c?action=collection%2Ffork&collection-url=entityId%3D9829310-b675d7af-bdd5-49a4-982b-4e57c4f4a44c%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Read HTML PCI DSS report for a scanDirect link to heading(read-html-pci-dss-report-for-a-scan)

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans/{scanID}/reports/pci_dss/html`

string ID of the scan

`ignore_info_findings`

boolean Whether findings marked as informational should be included in the report or not

### ResponsesDirect link to heading(responses-94)

### Response samplesDirect link to heading(response-samples-92)

## Read Detailed OWASP report for a scanDirect link to heading(read-detailed-owasp-report-for-a-scan)

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans/{scanID}/reports/owasp-{year}.{ext}`

`ext` *\(required\)*

string Enum: "html" "pdf" Example: pdfthe extension wanted

`year` *\(required\)*

string Enum: "2017" "2021" Example: 2021the year wanted

`comments`

boolean Whether to include comments

`tz`

string Example: tz=America/New\_YorkThe timezone for any times shown in the report. By default, times are shown in UTC.

### ResponsesDirect link to heading(responses-95)

### Response samplesDirect link to heading(response-samples-93)

## Read CWE report for a scanDirect link to heading(read-cwe-report-for-a-scan)

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans/{scanID}/reports/cwe.{ext}`

### ResponsesDirect link to heading(responses-96)

### Response samplesDirect link to heading(response-samples-94)

## SAMLDirect link to heading(saml)

The integration endpoints allowing orgs to configure Qwiet to act as a SAML service provider \(SP\) that uses the customer's identity provider \(IdP\) to log users in.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-a411d1c3-c232-4843-a89d-b302df399d99?action=collection%2Ffork&collection-url=entityId%3D9829310-a411d1c3-c232-4843-a89d-b302df399d99%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Create a SAML configuration for an orgDirect link to heading(create-a-saml-configuration-for-an-org)

Create a SAML configuration that can be used to authenticate users for an organization

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/saml_configs`

`idp_metadata_url`

string <uri> The URL of the SAML Identity Provider's \(IdP\) metadata endpoint

`idp_metadata`

string The raw XML metadata that can be provided instead of idp\_metadata\_url

`allow_implicit_invites`

boolean Sets whether any successful SAML-identified user should be allowed to join your org \(true\) or not \(false\)

`default_org_role`

string The default role that new users in the org are given when joining via SAML. If not specified, this defaults to "TEAM\_DEFINED"

`sign_auth_requests`

boolean Whether to sign SAML requests sent from Qwiet to the SAML IdP

`allow_idp_initiated_logins`

boolean Whether SAML-initiated logins should be allowed or not. By default they are disabled, as *service provider* \(SP\) initiated logins are generally considered safer. When enabled, the saml\_config endpoint will have another field, "idp\_default\_relay\_state", which contains an opaque blob that needs to be set as the *default relay state* in the IdP configuration. This state will be sent on every request where no *relay state* was provided and contains some additional information to help the SP \(Qwiet\) properly route the request.

string \(SAMLConfigName\) ^\[a-zA-Z0-9-\_\]\{1, 255\}$ The name and ID of the specified SAML configuration

### ResponsesDirect link to heading(responses-97)

### Request samplesDirect link to heading(request-samples-30)

### Response samplesDirect link to heading(response-samples-95)

## List SAML configurations for an orgDirect link to heading(list-saml-configurations-for-an-org)

List the SAML Configurations that can be used to authenticate users in an organization

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/saml_configs`

### ResponsesDirect link to heading(responses-98)

### Response samplesDirect link to heading(response-samples-96)

## Update SAML configuration for an orgDirect link to heading(update-saml-configuration-for-an-org)

Update a SAML Configuration used to authenticate users for an organization

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/saml_configs/{SAMLConfigName}`

`SAMLConfigName` *\(required\)*

### ResponsesDirect link to heading(responses-99)

### Request samplesDirect link to heading(request-samples-31)

### Response samplesDirect link to heading(response-samples-97)

## Delete an org's SAML configurationDirect link to heading(delete-an-orgs-saml-configuration)

Delete a SAML Configuration that is used to authenticate users in an organization

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/saml_configs/{SAMLConfigName}`

### ResponsesDirect link to heading(responses-100)

### Response samplesDirect link to heading(response-samples-98)

## Provision or update SAML users for an organization.Direct link to heading(provision-or-update-saml-users-for-an-organization)

Create or update SAML users and their org or team roles. Users cannot be deleted.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/saml/provision`

### ResponsesDirect link to heading(responses-101)

### Request samplesDirect link to heading(request-samples-32)

### Response samplesDirect link to heading(response-samples-99)

## Reset a SAML user's access token.Direct link to heading(reset-a-saml-users-access-token)

Blanks the access token of a specific SAML user in the organization. The organization must have SAML enabled and the target user must be a SAML user.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/saml/users/{userIDv2}/access_token/reset`

### ResponsesDirect link to heading(responses-102)

`204`

Access token successfully reset.

### Response samplesDirect link to heading(response-samples-100)

## Bulk reset SAML user access tokens.Direct link to heading(bulk-reset-saml-user-access-tokens)

Blanks the access tokens of multiple SAML users in the organization. The organization must have SAML enabled. Users that are not found or are not SAML users are reported separately in the response.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/saml/access_token/reset`

`user_ids` *\(required\)*

Array of strings <uuid> non-empty \[ items <uuid > \] list of user IDs \(v2\) whose access tokens should be reset.

### ResponsesDirect link to heading(responses-103)

### Request samplesDirect link to heading(request-samples-33)

### Response samplesDirect link to heading(response-samples-101)

## SARIFDirect link to heading(sarif)

The integration endpoints for generating and downloading SARIF reports for applications.

## Download Compound SARIF ReportDirect link to heading(download-compound-sarif-report)

Downloads the SARIF report for the specified compound.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/reports/sarif`

string Polyglot scan ID to filter to; defaults to the latest scan.

string The version of the code at scan time. Ignored if polyglot\_scan is given.

string The code branch at scan time. Ignored if polygot\_scan or scan\_version are given.

### ResponsesDirect link to heading(responses-104)

SARIF report file streamed as download

### Response samplesDirect link to heading(response-samples-102)

## Saved SearchesDirect link to heading(saved-searches)

The saved searches endpoints allow users to save specific search queries for organization and app findings

## Get all saved searches for an userDirect link to heading(get-all-saved-searches-for-an-user)

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/saved_searches`

### ResponsesDirect link to heading(responses-105)

A list of saved searches

### Response samplesDirect link to heading(response-samples-103)

## Create a new saved search for a userDirect link to heading(create-a-new-saved-search-for-a-user)

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/saved_searches`

`search_name`

`path_name`

`search_query`

### ResponsesDirect link to heading(responses-106)

Saved search created

### Request samplesDirect link to heading(request-samples-34)

## Update a saved search for a userDirect link to heading(update-a-saved-search-for-a-user)

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/saved_searches/{searchID}`

`searchID` *\(required\)*

### ResponsesDirect link to heading(responses-107)

Saved search updated

### Request samplesDirect link to heading(request-samples-35)

## Delete a saved search for a userDirect link to heading(delete-a-saved-search-for-a-user)

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/saved_searches/{searchID}`

### ResponsesDirect link to heading(responses-108)

Saved search deleted

## SCADirect link to heading(sca)

The summaries of software composition analysis \(SCA\) results for apps in an organization.

[Run in Postman](https://god.gw.postman.com/run-collection/30743751-08a1d64d-5913-409a-ac8a-7074ce5a62d7?action=collection%2Ffork&collection-url=entityId%3D30743751-08a1d64d-5913-409a-ac8a-7074ce5a62d7%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## Read the SCA packages of a compound scanDirect link to heading(read-the-sca-packages-of-a-compound-scan-1)

### ResponsesDirect link to heading(responses-109)

### Response samplesDirect link to heading(response-samples-104)

## Read the count of multiple tags of an app.Direct link to heading(read-the-count-of-multiple-tags-of-an-app.-1)

### ResponsesDirect link to heading(responses-110)

### Response samplesDirect link to heading(response-samples-105)

## List dependencies that match the searchDirect link to heading(list-dependencies-that-match-the-search)

Return all dependencies for the org apps if they match the search criteria.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/dependencies`

`search`

string Search filter that looks for matches in finding titles and tags

integer \[ 1 .. 20 \] Default: 1 Example: page=1The page of results to fetch. Currently asking for pages beyond 20 will fail.

integer \[ 0 .. 1000 \] Default: 250 Number of results per page.

integer Packages found during scans created as of this time are included in the search. Value should be a Unix timestamp \(in seconds\). Defaults to 4 months before `until`. Increasing the time window increases the chance that the search will timeout.

integer Packages found during scans created up to this time are included in the search. Value should be a Unix timestamp \(in seconds\). Defaults to the creation timestamp of the most recent successful scan.

### ResponsesDirect link to heading(responses-111)

### Response samplesDirect link to heading(response-samples-106)

## Retrieve package information \(CVEs, licenses, and more\) for a list of PURLsDirect link to heading(retrieve-package-information-cves-licenses-and-more-for-a-list-of-purls)

`POST https://app.shiftleft.io/api/v4/package_info`

`purls`

### ResponsesDirect link to heading(responses-112)

### Request samplesDirect link to heading(request-samples-36)

### Response samplesDirect link to heading(response-samples-107)

## ScansDirect link to heading(scans)

The instances where Qwiet AI by Harness is invoked to identify findings in an application.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-dc6a68d5-995d-4ba4-8098-e3b67773cf0e?action=collection%2Ffork&collection-url=entityId%3D9829310-dc6a68d5-995d-4ba4-8098-e3b67773cf0e%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## List scansDirect link to heading(list-scans)

Return the most recent scans for the indicated app.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans`

### ResponsesDirect link to heading(responses-113)

### Response samplesDirect link to heading(response-samples-108)

## Compare scansDirect link to heading(compare-scans)

Compare two scans and return a list of the findings in each, along with regression information.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans/compare`

`source` *\(required\)*

string^scan\\\\d\+\|tag\\\\w=\\w$ Example: source=scan.128\|tag.branch=samplebranchThe source scan for a comparison

`target` *\(required\)*

string^scan\\\\d\+\|tag\\\\w=\\w$ Example: target=scan.128\|tag.branch=samplebranchThe target scan for a comparison

### ResponsesDirect link to heading(responses-114)

### Response samplesDirect link to heading(response-samples-109)

## Check a scan against a set of rulesDirect link to heading(check-a-scan-against-a-set-of-rules)

Check a scan against a set of rules, using another scan as a reference.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{compoundName}/scans/check`

### ResponsesDirect link to heading(responses-115)

### Request samplesDirect link to heading(request-samples-37)

### Response samplesDirect link to heading(response-samples-110)

## Read scan detailsDirect link to heading(read-scan-details)

Return details for the specified scan.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans/{scanID}`

### ResponsesDirect link to heading(responses-116)

### Response samplesDirect link to heading(response-samples-111)

## Read check scans reportDirect link to heading(read-check-scans-report)

Read Check Scans Report.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans/{scanID}/report`

### ResponsesDirect link to heading(responses-117)

### Response samplesDirect link to heading(response-samples-112)

## List scans in a compound, returning a subset of the scan summary informationDirect link to heading(list-scans-in-a-compound-returning-a-subset-of-the-scan-summary-information-1)

### ResponsesDirect link to heading(responses-118)

### Response samplesDirect link to heading(response-samples-113)

## Read compound scanDirect link to heading(read-compound-scan-1)

### ResponsesDirect link to heading(responses-119)

### Response samplesDirect link to heading(response-samples-114)

## List Scans of CompoundDirect link to heading(list-scans-of-compound-1)

### ResponsesDirect link to heading(responses-120)

### Response samplesDirect link to heading(response-samples-115)

## Read scan's finding counts \(grouped by OWASP category\)Direct link to heading(read-scans-finding-counts-grouped-by-owasp-category)

Returns a detailed list of OWASP categories and sub-categories and their counts \(where available\).

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/scans/{scanID}/owasp_counts`

### ResponsesDirect link to heading(responses-121)

### Response samplesDirect link to heading(response-samples-116)

## ScopesDirect link to heading(scopes)

Scopes define the type of resource and the operation that you can perform with the access token you bear. For example, `scans:create` means that the bearer of the token with this scope can create scans via the API.

For each endpoint, we indicate the scope required to perform an operation under **Authorizations**.

We also offer helper endpoints that allow you to determine what the allowed scopes for your access token are in the context of a specific API resource.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-54d0d8f3-0cc0-42c3-8eee-2eb66e1ea835?action=collection%2Ffork&collection-url=entityId%3D9829310-54d0d8f3-0cc0-42c3-8eee-2eb66e1ea835%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## List user's org scopesDirect link to heading(list-users-org-scopes)

Return a list of the scopes the user's bearer token is allowed to perform in the context of an org.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/my_scopes`

### ResponsesDirect link to heading(responses-122)

### Response samplesDirect link to heading(response-samples-117)

## List user's app scopesDirect link to heading(list-users-app-scopes)

Return a list of scopes the user is allowed to perform in the context of an app.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/my_scopes`

### ResponsesDirect link to heading(responses-123)

### Response samplesDirect link to heading(response-samples-118)

## List user's team scopesDirect link to heading(list-users-team-scopes)

Return a list of scopes the user is allowed to perform in the context of their team.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/my_scopes`

### ResponsesDirect link to heading(responses-124)

### Response samplesDirect link to heading(response-samples-119)

## SlackDirect link to heading(slack)

The integration endpoints enabling users to set up a Slack integration.

## Authorize SlackDirect link to heading(authorize-slack)

Authorize Slack for the given organization and redirect to Slack authorization prompt

`GET https://app.shiftleft.io/api/v4/slack/authorize/orgs/{orgID}`

### ResponsesDirect link to heading(responses-125)

### Response samplesDirect link to heading(response-samples-120)

## Receive Slack OAuth 2.0 dataDirect link to heading(receive-slack-oauth-2.0-data)

Receive Slack OAuth 2.0 data and set up organization configuration with API token

`GET https://app.shiftleft.io/api/v4/slack/orgs/{orgID}`

### ResponsesDirect link to heading(responses-126)

### Response samplesDirect link to heading(response-samples-121)

## Delete Slack OAuth 2.0 dataDirect link to heading(delete-slack-oauth-2.0-data)

Delete the Slack configuration for the given organization and revoke stored API token

`DELETE https://app.shiftleft.io/api/v4/slack/orgs/{orgID}`

### ResponsesDirect link to heading(responses-127)

### Response samplesDirect link to heading(response-samples-122)

## Team configurationDirect link to heading(team-configuration)

The endpoints to manage team-level configuration.

## Read team configDirect link to heading(read-team-config)

Return the configuration of a team.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/configuration`

### ResponsesDirect link to heading(responses-128)

### Response samplesDirect link to heading(response-samples-123)

## Update team configDirect link to heading(update-team-config)

Update the team's configuration.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/configuration`

### ResponsesDirect link to heading(responses-129)

### Request samplesDirect link to heading(request-samples-38)

### Response samplesDirect link to heading(response-samples-124)

## Patch team configDirect link to heading(patch-team-config)

Partially update the team's configuration. Only fields present in the request body will be updated; all other fields are preserved.

`PATCH https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/configuration`

### ResponsesDirect link to heading(responses-130)

### Request samplesDirect link to heading(request-samples-39)

### Response samplesDirect link to heading(response-samples-125)

## Read merged team configDirect link to heading(read-merged-team-config)

Return the effective configuration of a team by taking the organization configuration before merging in the actual team configuration on top, overriding those defaults.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/rbac/teams/{rbacTeamID}/configuration/merged`

### ResponsesDirect link to heading(responses-131)

### Response samplesDirect link to heading(response-samples-126)

## Access tokensDirect link to heading(access-tokens)

Used to authenticate with the API.

Can be issued by org admins. Each access token is owned by the org that issued it.

[Run in Postman](https://god.gw.postman.com/run-collection/9829310-0a2fce9d-f679-41e8-a438-bcf13ddec403?action=collection%2Ffork&collection-url=entityId%3D9829310-0a2fce9d-f679-41e8-a438-bcf13ddec403%26entityType%3Dcollection%26workspaceId%3Da63f69cc-5c31-4f2b-8d28-b647f83b9e97)

## List access token rolesDirect link to heading(list-access-token-roles)

Return a list of roles an that are assigned to an access token and are available for use \(includes only the roles that are managed by Qwiet\).

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/roles`

### ResponsesDirect link to heading(responses-132)

### Response samplesDirect link to heading(response-samples-127)

## List tokensDirect link to heading(list-tokens)

Return a list of tokens issued by the org.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/tokens`

The token data returned includes metadata that identifies a token, included permissions, and an ID you can use to delete/revoke the token. The token data does NOT return the token value, which is exposed only when Qwiet issues the token.

`show_expired`

boolean Whether expired tokens should be returned or not

`token_type`

string \(TokenType\) Enum: "access" "integration" Filter the response by the type of token

### ResponsesDirect link to heading(responses-133)

### Response samplesDirect link to heading(response-samples-128)

## Create tokenDirect link to heading(create-token)

Create a new token for use with the API. The token can be assigned a role using the `role_id` parameter in the request body.

`POST https://app.shiftleft.io/api/v4/orgs/{orgID}/tokens`

`label` *\(required\)*

string A user-defined label to identify the token

string A user-defined description that describes why this token was created and how it should be used

`role_id` *\(required\)*

string The ID of the role attached to this token. For integration tokens, this can be either a predefined role ID from the List access token roles endpoint or a custom organization role ID from the List custom RBAC roles endpoint.

string \(TokenType\) Enum: "access" "integration"

`valid_for_seconds`

integer The duration \(in seconds\) for which the token is valid \(optional\)

### ResponsesDirect link to heading(responses-134)

### Request samplesDirect link to heading(request-samples-40)

### Response samplesDirect link to heading(response-samples-129)

## Delete tokenDirect link to heading(delete-token)

Delete an access token using its identifier.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/tokens/{tokenID}`

`tokenID` *\(required\)*

string <uuid> The token ID

### ResponsesDirect link to heading(responses-135)

### Response samplesDirect link to heading(response-samples-130)

## UsersDirect link to heading(users)

Users pertains the users in general as qwiet.ai users and of each org as organization users.

## Read user and their organization information.Direct link to heading(read-user-and-their-organization-information)

Read the user and their organization membership and invites information.

`GET https://app.shiftleft.io/api/v4/user`

### ResponsesDirect link to heading(responses-136)

### Response samplesDirect link to heading(response-samples-131)

## VersionsDirect link to heading(versions)

The specific instances of an application scanned using Qwiet AI by Harness.

## List app versionsDirect link to heading(list-app-versions)

Return a list of the versions of the app that Qwiet has scanned

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/versions`

### ResponsesDirect link to heading(responses-137)

### Response samplesDirect link to heading(response-samples-132)

## Read summary of findings for an app versionDirect link to heading(read-summary-of-findings-for-an-app-version)

Return a summary of findings for a single version

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/apps/{appID}/versions/{versionID}`

`versionID` *\(required\)*

string The version ID \(e.g., `7d0...8b10`\)

string The ID of the scan to filter to. Defaults to the latest scan

### ResponsesDirect link to heading(responses-138)

### Response samplesDirect link to heading(response-samples-133)

## WizDirect link to heading(wiz)

The endpoints to manage the Wiz integration.

## Get WIZ client credentialsDirect link to heading(get-wiz-client-credentials)

Get the client credentials i.e. authURL, apiURL.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/integrations/wiz/creds`

### ResponsesDirect link to heading(responses-139)

Credentials Not Found

### Response samplesDirect link to heading(response-samples-134)

## Store WIZ client credentialsDirect link to heading(store-wiz-client-credentials)

Captures the wiz client credentials such as clientID, clientSecret, authentication url & API endpoint.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/integrations/wiz/creds`

`client_id`

string service account client id

`client_secret`

string service account client secret

`auth_url`

string wiz authentication url \(i.e. "[https://auth.app.wiz.io/oauth/token](https://auth.app.wiz.io/oauth/token)"\)

`api_url`

string wiz api endpoint \(i.e. "[https://api.us17.app.wiz.io/graphql](https://api.us17.app.wiz.io/graphql)"\)

### ResponsesDirect link to heading(responses-140)

The provided wiz auth/api url is invalid

`401`

The provided wiz client credentials are invalid

The provided wiz credentials does not have sufficient permissions for enrichment

### Request samplesDirect link to heading(request-samples-41)

### Response samplesDirect link to heading(response-samples-135)

## Get Wiz Compound enrollment statusDirect link to heading(get-wiz-compound-enrollment-status)

Get the compound enrollment status. Provides detail about enrolled enrichments. If no compound level configuration present, it fetches the organization level configurations.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/integrations/wiz/enrollment`

### ResponsesDirect link to heading(responses-141)

Enrollment not found

### Response samplesDirect link to heading(response-samples-136)

## Update Wiz Compound enrollmentDirect link to heading(update-wiz-compound-enrollment)

Updates compound enrollment. A compound can be enrolled for multiple supported enrichment \[SAST/SCA\]. Only the projects under enrolled compound are allowed for wiz integration after the successful project scan.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/integrations/wiz/enrollment`

`enrolled_for`

Array of strings enrichment type, possible values \[SAST, SCA\]

`scope`

string indicates the scope from which configuration are fetched. If no config found for requested scope, it fetches the config from higher level. possible values- compound / organization.

`is_enabled`

boolean disables enrichment at the config level. i.e. If a compound level enrichment is disabled, the compound will be ignored during enrichment even if the org level enrichment is enabled. Granular level configuration takes the higher precedence.

### ResponsesDirect link to heading(responses-142)

The provided wiz enrichment type is invalid

### Request samplesDirect link to heading(request-samples-42)

### Response samplesDirect link to heading(response-samples-137)

## Remove Wiz Compound enrollmentDirect link to heading(remove-wiz-compound-enrollment)

Removes compoud enrollment. Removed compound will not be used for wiz enrichment.

`DELETE https://app.shiftleft.io/api/v4/orgs/{orgID}/compounds/named/{compoundName}/integrations/wiz/enrollment`

### ResponsesDirect link to heading(responses-143)

### Response samplesDirect link to heading(response-samples-138)

## Get Wiz Org enrollment statusDirect link to heading(get-wiz-org-enrollment-status)

Get the org enrollment status. Provides detail about enrolled enrichments.

`GET https://app.shiftleft.io/api/v4/orgs/{orgID}/integrations/wiz/enrollment`

### ResponsesDirect link to heading(responses-144)

### Response samplesDirect link to heading(response-samples-139)

## Update Wiz Org enrollmentDirect link to heading(update-wiz-org-enrollment)

Updates Wiz org enrollment. This configuration will be default for all compounds under the organization unless overridden at compound level.

`PUT https://app.shiftleft.io/api/v4/orgs/{orgID}/integrations/wiz/enrollment`

### ResponsesDirect link to heading(responses-145)

### Request samplesDirect link to heading(request-samples-43)

### Response samplesDirect link to heading(response-samples-140)

| [Previous API](../../../sast-and-sca/prezero/api.md) | [Next Returning scan-related information](../../../sast-and-sca/prezero/api/walkthrough.md) |

Last updated 2 months ago

Was this helpful?
Payload · application/json

```
{
 "url": "https://example.com/webhook",
 "events": [
  {
   "name": "scan.finished"
  }
 ],
 "token": {
  "token": "your-bearer-token",
  "renewalMetadata": {
   "url": "https://example.com/renew-token",
   "method": "POST",
   "bodyFields": {
    "client_id": "your-client-id",
    "client_secret": "your-client-secret",
    "grant_type": "client_credentials"
   },
   "asJson": false,
   "forceFormUrlEncoding": false
  },
  "responseHandling": {
   "tokenField": "access_token",
   "ttlField": "expires_in",
   "typeField": "token_type"
  }
 },
 "authType": "bearer",
 "enableEmailNotification": true
}
```
200 · application/json

```
{
 "ok": true,
 "response": {
  "secret": "string",
  "authType": "hmac",
  "url": "http://example.com",
  "events": [
   "string"
  ]
 }
}
```
```
{
 "ok": true
}
```
```
{
 "url": "string",
 "tokenID": "07ccbd51-b8ea-4e1c-8c6d-a0bd172d9768",
 "events": [
  "string"
 ]
}
```
```
{
 "events": [
  {
   "name": "string"
  }
 ]
}
```
```
{
 "ok": true,
 "response": [
  "group_1",
  "group_2",
  "group_3"
 ]
}
```
```
{
 "ok": true,
 "response": [
  {
   "app_ids": [
    "a_project_n_0",
    "a_project_n_4",
    "a_project_n_5"
   ],
   "name": "newName"
  }
 ]
}
```
```
{
 "rename": "newGroupName",
 "add_app_ids": [
  "one_application_id",
  "another_application_id"
 ],
 "remove_app_ids": [
  "a_different_application_id",
  "yet_another_application_id"
 ]
}
```
```
{
 "add": [
  "string"
 ],
 "remove": [
  "string"
 ],
 "clear": true
}
```
```
{
 "ok": true,
 "response": [
  "string"
 ]
}
```
```
[
 {
  "id": "string",
  "name": "string",
  "team_id": "string",
  "base_branch": "master"
 }
]
```
```
{
 "ok": true,
 "response": [
  {
   "id": "BillingAPI",
   "name": "BillingAPI",
   "tags": [
    {
     "key": "group",
     "value": "billing"
    }
   ]
  }
 ]
}
```
```
{
 "ok": true,
 "response": [
  {
   "id": "hsl",
   "name": "hsl",
   "default_branch": "master",
   "branches": [
    "master",
    "develop"
   ]
  }
 ]
}
```
```
{
 "ok": true,
 "response": {
  "default_branch": "string",
  "analysis_configuration": {
   "secrets": {
    "entropy": 0,
    "disable": true
   },
   "cpg2sp": {
    "max-steps": 0
   }
  }
 }
}
```
```
{
 "default_branch": "string",
 "analysis_configuration": {
  "secrets": {
   "entropy": 0,
   "disable": true
  },
  "cpg2sp": {
   "max-steps": 0
  }
 }
}
```
```
{
 "ok": true,
 "response": {
  "default_branch": "string"
 }
}
```
```
{
 "default_branch": "string"
}
```
```
{
 "ok": true,
 "response": {
  "organization_id": "string",
  "stats": [
   {
    "compound_name": "string",
    "fix_count": 0
   }
  ]
 }
}
```
```
{
 "ok": true,
 "response": {
  "fix": "this is a really big long thing text that normally should be in markdown format",
  "fix_notes": "this is a note about the fix"
 }
}
```
```
{
 "ok": true,
 "response": {
  "organization_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
  "project_id": "myAwesomeProject",
  "scan_id": 1234,
  "sp_id": "sl/5b588.../",
  "status": "fixed",
  "fingerprint_hash": "",
  "finding_id": 4321,
  "fix": "this is a really big long thing text that normally should be in markdown format"
 }
}
```
default · application/json

```
{
 "ok": true,
 "code": "INTERNAL_SERVER_ERROR",
 "message": "Internal Server Error",
 "validation_errors": [
  "string"
 ]
}
```
```
{
 "azure_org_name": "string",
 "azure_project_name": "string",
 "finding_work_item_type": "string"
}
```
```
{
 "ok": true,
 "response": {
  "azure_org_name": "string",
  "azure_project_name": "string",
  "finding_work_item_type": "string"
 }
}
```
```
{
 "ok": true,
 "response": {
  "accounts": [
   {
    "name": "string"
   }
  ]
 }
}
```
```
{
 "azure_org_name": "string",
 "azure_project_name": "string",
 "azure_workitem_id": 0,
 "azure_workitem_url": "string"
}
```
```
{
 "scan_id": 0,
 "finding_ids": [
  0
 ],
 "extra_parameters": {
  "property1": "string",
  "property2": "string"
 }
}
```
```
{
 "ok": true,
 "response": {
  "created_at": "2019-08-24T14:15:22Z",
  "updated_at": "2019-08-24T14:15:22Z",
  "branch_name": "string",
  "scan_count": 0,
  "first_scan": 0,
  "last_scan": 0
 }
}
```
```
{
 "comment": "string"
}
```
```
{
 "ok": true,
 "response": [
  {
   "id": "30",
   "created_at": "2019-08-24T14:15:22Z",
   "app_id": "hsl",
   "org_id": "261f1203-748d-4010-a57d-4cf3107f8647",
   "finding_id": "3",
   "owner": {
    "email": "string",
    "name": "string"
   },
   "comment": "string"
  }
 ]
}
```
```
{
 "is_archived": true
}
```
```
{
 "ok": true,
 "next_page": "https://api.shiftleft.io/orgs/4c07962d-745f-4465-9965-002f6cf3c7ff/findings?page=2",
 "response": {
  "agents": [
   "vscode"
  ],
  "scans": [
   {
    "polyglot_scan_id": 1,
    "created_at": "2019-08-24T14:15:22Z",
    "agent": "harness",
    "branch": "feature/more-potatoes",
    "languages": [
     "javascript"
    ],
    "platforms": [
     "JAVASCRIPT"
    ],
    "vulns": {
     "critical": 1,
     "high": 2,
     "medium": 3,
     "low": 5
    },
    "oss_vulns": {
     "critical": 1,
     "high": 2,
     "medium": 3,
     "low": 5,
     "unreachable": 7
    },
    "container_vulns": {
     "critical": 1,
     "high": 2,
     "medium": 3,
     "low": 5,
     "unreachable": 7
    },
    "secrets": 42,
    "oss_risks": 3,
    "failures": [
     "Failed to create CPG File"
    ]
   }
  ]
 }
}
```
```
{
 "ok": true,
 "response": {
  "branches": [
   "string"
  ]
 }
}
```
```perl
{
 "ok": true,
 "next_page": "https://api.shiftleft.io/orgs/4c07962d-745f-4465-9965-002f6cf3c7ff/findings?page=2",
 "response": {
  "scans": [
   {
    "id": "1234",
    "app": "hello-qwiet",
    "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
    "successful": true,
    "is_default_branch": true,
    "started_at": "2019-08-24T14:15:22Z",
    "completed_at": "2019-08-24T14:15:22Z",
    "language": "javascript",
    "number_of_expressions": 10,
    "tags": { },
    "oss_info": {
     "enabled": true,
     "successful": true,
     "failure_reason": "string"
    },
    "counts": [
     {
      "key": "category",
      "value": "XSS",
      "finding_type": "vuln",
      "count": 42
     }
    ],
    "findings_summaries": [
     {
      "finding_type": "vuln",
      "total": 10,
      "total_reachable": 0,
      "total_ignored": 1,
      "total_fixed": 3,
      "by_severity": {
       "info": {
        "total": 6
       },
       "critical": {
        "total": 3,
        "total_fixed": 3
       },
       "moderate": {
        "total": 1,
        "total_ignored": 1
       }
      },
      "by_category": {
       "Sensitive Data Leak": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      },
      "by_assignee": {
       "test@qwiet.ai": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      }
     }
    ],
    "total": 101,
    "total_fixed": 42,
    "total_ignored": 17
   }
  ]
 }
}
```
```
{
 "ok": true,
 "next_page": "https://api.shiftleft.io/orgs/4c07962d-745f-4465-9965-002f6cf3c7ff/findings?page=2",
 "response": {
  "compounds": [
   {
    "id": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4",
    "name": "shiftleft-python-demo",
    "apps": {
     "11": {
      "id": "shiftleft-python-demo_element_TERRAFORM_HCL",
      "name": "shiftleft-python",
      "can_delete": true,
      "is_subscription_active": true,
      "configuration": {
       "analysis_configuration": {
        "secrets": { },
        "cpg2sp": { }
       }
      },
      "compound": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4"
     },
     "17": {
      "id": "shiftleft-python-demo_element_PYTHONSRC",
      "name": "shiftleft-python",
      "can_delete": true,
      "is_subscription_active": true,
      "configuration": {
       "analysis_configuration": {
        "secrets": { },
        "cpg2sp": { }
       }
      },
      "compound": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4"
     },
     "18": {
      "id": "shiftleft-python-demo",
      "name": "shiftleft-python-demo",
      "can_delete": true,
      "is_subscription_active": true,
      "configuration": {
       "analysis_configuration": {
        "secrets": { },
        "cpg2sp": { }
       }
      },
      "avg_scan_duration_ms": 43674,
      "compound": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4"
     }
    }
   }
  ]
 }
}
```
```
{
 "ok": true,
 "response": {
  "id": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4",
  "name": "shiftleft-python-demo",
  "apps": [
   "shiftleft-python-demo",
   "shiftleft-python-demo_element_PYTHONSRC",
   "shiftleft-python-demo_element_TERRAFORM_HCL"
  ]
 }
}
```
```
{
 "ok": true,
 "response": {
  "id": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4",
  "name": "shiftleft-python-demo",
  "apps": {
   "11": {
    "id": "shiftleft-python-demo_element_TERRAFORM_HCL",
    "name": "shiftleft-python",
    "can_delete": true,
    "is_subscription_active": true,
    "configuration": {
     "analysis_configuration": {
      "secrets": { },
      "cpg2sp": { }
     }
    },
    "compound": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4"
   },
   "17": {
    "id": "shiftleft-python-demo_element_PYTHONSRC",
    "name": "shiftleft-python",
    "can_delete": true,
    "is_subscription_active": true,
    "configuration": {
     "analysis_configuration": {
      "secrets": { },
      "cpg2sp": { }
     }
    },
    "compound": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4"
   },
   "18": {
    "id": "shiftleft-python-demo",
    "name": "shiftleft-python-demo",
    "can_delete": true,
    "is_subscription_active": true,
    "configuration": {
     "analysis_configuration": {
      "secrets": { },
      "cpg2sp": { }
     }
    },
    "avg_scan_duration_ms": 43674,
    "compound": "fab0089f-cc8c-44a8-a927-26e83f6eb6d4"
   }
  }
 }
}
```
```perl
{
 "ok": true,
 "next_page": "https://api.shiftleft.io/orgs/4c07962d-745f-4465-9965-002f6cf3c7ff/findings?page=2",
 "response": {
  "has_more": true,
  "scan": {
   "id": "1234",
   "app": "hello-qwiet",
   "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
   "successful": true,
   "is_default_branch": true,
   "started_at": "2019-08-24T14:15:22Z",
   "completed_at": "2019-08-24T14:15:22Z",
   "language": "javascript",
   "number_of_expressions": 10,
   "tags": { },
   "oss_info": {
    "enabled": true,
    "successful": true,
    "failure_reason": "string"
   },
   "counts": [
    {
     "key": "category",
     "value": "XSS",
     "finding_type": "vuln",
     "count": 42
    }
   ],
   "findings_summaries": [
    {
     "finding_type": "vuln",
     "total": 10,
     "total_reachable": 0,
     "total_ignored": 1,
     "total_fixed": 3,
     "by_severity": {
      "info": {
       "total": 6
      },
      "critical": {
       "total": 3,
       "total_fixed": 3
      },
      "moderate": {
       "total": 1,
       "total_ignored": 1
      }
     },
     "by_category": {
      "Sensitive Data Leak": {
       "total": 10,
       "total_fixed": 3,
       "total_ignored": 1
      }
     },
     "by_assignee": {
      "test@qwiet.ai": {
       "total": 10,
       "total_fixed": 3,
       "total_ignored": 1
      }
     }
    }
   ],
   "total": 101,
   "total_fixed": 42,
   "total_ignored": 17
  },
  "findings": [
   {
    "id": "1",
    "app": "hello-qwiet",
    "type": "vuln",
    "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
    "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure",
    "severity": "low",
    "owasp_category": "a3-sensitive-data-exposure",
    "category": "Sensitive Data Leak",
    "status": "unset",
    "assignee": "string",
    "version_first_seen": "string",
    "details": { },
    "internal_id": "sensitive-to-http/f5ecc6f0cae821f47a06c939d1b9c7ee",
    "tags": [
     {
      "key": "severity",
      "value": "info"
     },
     {
      "key": "cvss_score",
      "value": 2
     }
    ]
   }
  ],
  "counts": [
   {
    "key": "category",
    "value": "XSS",
    "finding_type": "vuln",
    "count": 42
   }
  ]
 }
}
```
```perl
{
 "ok": true,
 "next_page": "https://api.shiftleft.io/orgs/4c07962d-745f-4465-9965-002f6cf3c7ff/findings?page=2",
 "response": {
  "has_more": true,
  "polyglot_scan": {
   "compound_id": "a935d696-abd6-44ac-b175-9f5ba2b26ed0",
   "polyglot_scan_id": 1,
   "scans": [
    {
     "id": "1234",
     "app": "hello-qwiet",
     "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
     "successful": true,
     "is_default_branch": true,
     "started_at": "2019-08-24T14:15:22Z",
     "completed_at": "2019-08-24T14:15:22Z",
     "language": "javascript",
     "number_of_expressions": 10,
     "tags": { },
     "oss_info": {
      "enabled": true,
      "successful": true,
      "failure_reason": "string"
     },
     "counts": [
      {
       "key": "category",
       "value": "XSS",
       "finding_type": "vuln",
       "count": 42
      }
     ],
     "findings_summaries": [
      {
       "finding_type": "vuln",
       "total": 10,
       "total_reachable": 0,
       "total_ignored": 1,
       "total_fixed": 3,
       "by_severity": {
        "info": {
         "total": 6
        },
        "critical": {
         "total": 3,
         "total_fixed": 3
        },
        "moderate": {
         "total": 1,
         "total_ignored": 1
        }
       },
       "by_category": {
        "Sensitive Data Leak": {
         "total": 10,
         "total_fixed": 3,
         "total_ignored": 1
        }
       },
       "by_assignee": {
        "test@qwiet.ai": {
         "total": 10,
         "total_fixed": 3,
         "total_ignored": 1
        }
       }
      }
     ],
     "total": 101,
     "total_fixed": 42,
     "total_ignored": 17
    }
   ]
  },
  "findings": [
   {
    "id": "1",
    "app": "hello-qwiet",
    "type": "vuln",
    "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
    "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure",
    "severity": "low",
    "owasp_category": "a3-sensitive-data-exposure",
    "category": "Sensitive Data Leak",
    "status": "unset",
    "assignee": "string",
    "version_first_seen": "string",
    "details": { },
    "internal_id": "sensitive-to-http/f5ecc6f0cae821f47a06c939d1b9c7ee",
    "tags": [
     {
      "key": "severity",
      "value": "info"
     },
     {
      "key": "cvss_score",
      "value": 2
     }
    ]
   }
  ],
  "total_count": 0,
  "counts": [
   {
    "key": "cvss_31_severity_ratings",
    "value_counts": {
     "critical": 1,
     "high": 2
    }
   }
  ]
 }
}
```
```
{
 "ok": true,
 "response": {
  "id": "1",
  "app": "hello-qwiet",
  "type": "vuln",
  "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
  "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure",
  "severity": "low",
  "owasp_category": "a3-sensitive-data-exposure",
  "category": "Sensitive Data Leak",
  "status": "unset",
  "assignee": "string",
  "version_first_seen": "string",
  "details": { },
  "internal_id": "sensitive-to-http/f5ecc6f0cae821f47a06c939d1b9c7ee",
  "tags": [
   {
    "key": "severity",
    "value": "info"
   },
   {
    "key": "cvss_score",
    "value": 2
   }
  ]
 }
}
```
```
{
 "status": "fixed",
 "optional_comment": "string"
}
```
```
{
 "assignee": "string"
}
```
```
{
 "findings": [
  0
 ],
 "status": "fixed"
}
```
```
{
 "findings": [
  0
 ],
 "assignee": "string"
}
```
```
{
 "ok": true,
 "response": {
  "packages": [
   {
    "package": "github.com/concourse/s3-resource",
    "url": "pkg:golang/github.com/concourse/s3-resource@%28devel%29",
    "name": "s3-resource",
    "namespace": "github.com/concourse",
    "type": "golang",
    "version": "(devel)",
    "license": "Apache-2.0",
    "created_at": "2023-05-26T15:04:07.278721+01:00",
    "finding_type": "container_package",
    "num_vulns": 5,
    "num_reachable": 3,
    "num_exploitable": 0
   },
   {
    "package": "axios",
    "url": "pkg:npm/axios@0.19.0",
    "name": "axios",
    "namespace": "",
    "type": "npm",
    "version": "0.19.0",
    "license": "MIT",
    "created_at": "2023-05-26T11:26:35.521801+01:00",
    "finding_type": "package",
    "num_vulns": 2,
    "num_reachable": 2,
    "num_exploitable": 1
   }
  ],
  "has_more": true,
  "total_count": 42
 }
}
```
```
{
 "ok": true,
 "response": {
  "packages": [
   {
    "package": "github.com/concourse/s3-resource",
    "url": "pkg:golang/github.com/concourse/s3-resource@%28devel%29",
    "name": "s3-resource",
    "namespace": "github.com/concourse",
    "type": "golang",
    "version": "(devel)",
    "license": "Apache-2.0",
    "created_at": "2023-05-26T15:04:07.278721+01:00",
    "finding_type": "container_package",
    "num_vulns": 5,
    "num_reachable": 3,
    "num_exploitable": 0
   },
   {
    "package": "axios",
    "url": "pkg:npm/axios@0.19.0",
    "name": "axios",
    "namespace": "",
    "type": "npm",
    "version": "0.19.0",
    "license": "MIT",
    "created_at": "2023-05-26T11:26:35.521801+01:00",
    "finding_type": "package",
    "num_vulns": 2,
    "num_reachable": 2,
    "num_exploitable": 1
   }
  ],
  "has_more": true
 }
}
```
```
{
 "ok": true,
 "next_page": "https://api.shiftleft.io/orgs/4c07962d-745f-4465-9965-002f6cf3c7ff/findings?page=2",
 "response": {
  "has_more": true,
  "findings": [
   {
    "id": "1",
    "app": "hello-qwiet",
    "type": "vuln",
    "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
    "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure",
    "severity": "low",
    "owasp_category": "a3-sensitive-data-exposure",
    "category": "Sensitive Data Leak",
    "status": "unset",
    "assignee": "string",
    "version_first_seen": "string",
    "details": { },
    "internal_id": "sensitive-to-http/f5ecc6f0cae821f47a06c939d1b9c7ee",
    "tags": [
     {
      "key": "severity",
      "value": "info"
     },
     {
      "key": "cvss_score",
      "value": 2
     }
    ]
   }
  ],
  "counts": [
   {
    "key": "category",
    "value": "XSS",
    "finding_type": "vuln",
    "count": 42
   }
  ]
 }
}
```
```perl
{
 "ok": true,
 "response": {
  "findings_summaries": [
   {
    "finding_type": "vuln",
    "total": 10,
    "total_reachable": 0,
    "total_ignored": 1,
    "total_fixed": 3,
    "by_severity": {
     "info": {
      "total": 6
     },
     "critical": {
      "total": 3,
      "total_fixed": 3
     },
     "moderate": {
      "total": 1,
      "total_ignored": 1
     }
    },
    "by_category": {
     "Sensitive Data Leak": {
      "total": 10,
      "total_fixed": 3,
      "total_ignored": 1
     }
    },
    "by_assignee": {
     "test@qwiet.ai": {
      "total": 10,
      "total_fixed": 3,
      "total_ignored": 1
     }
    }
   }
  ],
  "apps": [
   {
    "app": "string",
    "findings_summaries": [
     {
      "finding_type": "vuln",
      "total": 10,
      "total_reachable": 0,
      "total_ignored": 1,
      "total_fixed": 3,
      "by_severity": {
       "info": {
        "total": 6
       },
       "critical": {
        "total": 3,
        "total_fixed": 3
       },
       "moderate": {
        "total": 1,
        "total_ignored": 1
       }
      },
      "by_category": {
       "Sensitive Data Leak": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      },
      "by_assignee": {
       "test@qwiet.ai": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      }
     }
    ],
    "scan": {
     "id": "1234",
     "app": "hello-qwiet",
     "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
     "successful": true,
     "is_default_branch": true,
     "started_at": "2019-08-24T14:15:22Z",
     "completed_at": "2019-08-24T14:15:22Z",
     "language": "javascript",
     "number_of_expressions": 10,
     "tags": { },
     "oss_info": {
      "enabled": true,
      "successful": true,
      "failure_reason": "string"
     },
     "counts": [
      {
       "key": "category",
       "value": "XSS",
       "finding_type": "vuln",
       "count": 42
      }
     ],
     "findings_summaries": [
      {
       "finding_type": "vuln",
       "total": 10,
       "total_reachable": 0,
       "total_ignored": 1,
       "total_fixed": 3,
       "by_severity": {
        "info": {
         "total": 6
        },
        "critical": {
         "total": 3,
         "total_fixed": 3
        },
        "moderate": {
         "total": 1,
         "total_ignored": 1
        }
       },
       "by_category": {
        "Sensitive Data Leak": {
         "total": 10,
         "total_fixed": 3,
         "total_ignored": 1
        }
       },
       "by_assignee": {
        "test@qwiet.ai": {
         "total": 10,
         "total_fixed": 3,
         "total_ignored": 1
        }
       }
      }
     ],
     "total": 101,
     "total_fixed": 42,
     "total_ignored": 17
    }
   }
  ]
 }
}
```
```
{
 "ok": true,
 "response": [
  {
   "organization_id": "string",
   "backup_id": "dc6df094-e377-4015-b87b-a5d80b7a0935",
   "status": "completed",
   "created_at": "2019-08-24T14:15:22Z",
   "completed_at": "2019-08-24T14:15:22Z"
  }
 ]
}
```
```
{
 "ok": true,
 "response": {
  "contentHash": "cf070ba492a9ec9d411e615e7399c0c94d11be0888862c5385b7184a5da53ec7",
  "tags": [
   "v1",
   "v2",
   "latest"
  ]
 }
}
```
```
{
 "ok": true,
 "response": [
  {
   "contentHash": "18269b4a713bfc9aa8e8c74d9b9c6a5ced89b4d46364644e2ede7ffa39f54aa9",
   "tags": [
    {
     "name": "blah",
     "tags": [
      "latest",
      "v1",
      "v2"
     ]
    }
   ]
  }
 ]
}
```
```
{
 "ok": true,
 "response": {
  "total_attempts": 3,
  "total_user_ids": [
   "261f1203-748d-4010-a57d-4cf3107f8647"
  ],
  "total_token_ids": [
   "261f1203-748d-4010-a57d-4cf3107f8647"
  ],
  "projects": [
   {
    "project_id": "hsl",
    "attempts": 3,
    "user_ids": [
     "261f1203-748d-4010-a57d-4cf3107f8647"
    ],
    "token_ids": [
     "261f1203-748d-4010-a57d-4cf3107f8647"
    ]
   }
  ]
 }
}
```
```
{
 "sso_name": "string",
 "default_saml_config": "string",
 "allowed_non_admin_auth_providers": [
  "google"
 ],
 "security_training_provider": "kontra",
 "analysis_configuration": {
  "secrets": {
   "entropy": 0,
   "disable": true
  }
 },
 "autofix_configuration": {
  "enable": true,
  "disable": true,
  "auto_run": true,
  "auto_run_disable": true,
  "manual": true,
  "manual_disable": true,
  "max_fixes_per_run": 0,
  "fix_only_severities": [
   "low"
  ]
 },
 "session_timeout_hours": 0
}
```
```
{
 "ok": true,
 "response": {
  "sso_name": "string",
  "default_saml_config": "string",
  "allowed_non_admin_auth_providers": [
   "google"
  ],
  "security_training_provider": "kontra",
  "analysis_configuration": {
   "secrets": {
    "entropy": 0,
    "disable": true
   }
  },
  "autofix_configuration": {
   "enable": true,
   "disable": true,
   "auto_run": true,
   "auto_run_disable": true,
   "manual": true,
   "manual_disable": true,
   "max_fixes_per_run": 0,
   "fix_only_severities": [
    "low"
   ]
  },
  "session_timeout_hours": 0
 }
}
```
```
{
 "ok": true,
 "response": {
  "autofix_configuration": {
   "enable": true,
   "disable": true,
   "auto_run": true,
   "auto_run_disable": true,
   "manual": true,
   "manual_disable": true,
   "max_fixes_per_run": 0,
   "fix_only_severities": [
    "low"
   ]
  }
 }
}
```
```
{
 "secrets": {
  "entropy": 0,
  "disable": true
 }
}
```
```
{
 "ok": true,
 "response": [
  {
   "description": "",
   "id": "e7ca42af-8dd5-4928-8eb9-28d5e41b5564",
   "id_aliases": [
    "MEMBER",
    "TEAM_MEMBER"
   ],
   "name": "Member",
   "scopes": [
    "apps:list",
    "cold_start_subscription:read",
    "cold_start_subscription:update",
    "findings:list",
    "kontra:login",
    "kontra:read",
    "org:read",
    "org_inspect_configuration:validate",
    "org_user_notification:create",
    "org_user_notification:delete",
    "org_user_notification:read",
    "org_user_notification:update",
    "roles:list",
    "subscriptions:read"
   ]
  },
  {
   "description": "",
   "id": "c46b7cba-6726-11eb-8232-e3aecb012972",
   "id_aliases": [
    "LEGACY_COLLABORATOR"
   ],
   "name": "Collaborator",
   "scopes": [
    "apps:list",
    "findings:list",
    "findings:read",
    "kontra:login",
    "kontra:read",
    "metrics:write",
    "org:read",
    "org_inspect_configuration:validate",
    "org_invitations:list",
    "org_runs:create",
    "org_runs:read",
    "org_user_notification:create",
    "org_user_notification:delete",
    "org_user_notification:read",
    "org_user_notification:update",
    "scan_status:update",
    "seats:claim",
    "seats:list",
    "subscriptions:read",
    "teams:list",
    "tokens:create",
    "uploads:write"
   ]
  },
  {
   "description": "",
   "id": "6fc50b34-6705-11eb-b610-435a3f7b9ad3",
   "id_aliases": [
    "SUPER_ADMIN"
   ],
   "name": "Super Admin",
   "scopes": [
    "apps:list",
    "auth_provider:*",
    "blocked_seats:list",
    "blocked_seats:update",
    "cold_start_subscription:read",
    "cold_start_subscription:update",
    "findings:list",
    "findings:read",
    "github:install",
    "github_fork_demo:create",
    "github_repos:list",
    "github_user_repo:create",
    "kontra:login",
    "kontra:read",
    "org:delete",
    "org:read",
    "org:update",
    "org_alert_notification:read",
    "org_alert_notification:update",
    "org_configuration:read",
    "org_configuration:write",
    "org_inspect_configuration:create",
    "org_inspect_configuration:validate",
    "org_invitations:create",
    "org_invitations:delete",
    "org_invitations:list",
    "org_metrics:read",
    "org_user:list",
    "org_user_notification:create",
    "org_user_notification:delete",
    "org_user_notification:read",
    "org_user_notification:update",
    "project:create",
    "roles:create",
    "roles:list",
    "saml_config:create",
    "saml_config:delete",
    "saml_config:list",
    "saml_config:update",
    "seats:claim",
    "seats:delete",
    "seats:delete",
    "seats:list",
    "seats:write",
    "subscriptions:read",
    "subscriptions_trial:update",
    "teams:create",
    "teams:delete",
    "teams:list",
    "tokens:create",
    "tokens:delete",
    "tokens:list",
    "webhook:read",
    "webhook:write"
   ]
  },
  {
   "description": "",
   "id": "6d5fbe08-0512-46e0-b5d2-45902ee6c0ba",
   "id_aliases": [
    "GUEST",
    "TEAM_GUEST"
   ],
   "name": "Guest",
   "scopes": [
    "apps:list",
    "cold_start_subscription:read",
    "cold_start_subscription:update",
    "findings:list",
    "kontra:login",
    "kontra:read",
    "org:read",
    "org_user_notification:create",
    "org_user_notification:delete",
    "org_user_notification:read",
    "org_user_notification:update",
    "reports:read",
    "roles:list",
    "subscriptions:read"
   ]
  },
  {
   "description": "",
   "id": "09e9fc1f-8190-4b09-b2bf-a1beabd62c2a",
   "id_aliases": [
    "POWER_USER",
    "TEAM_ADMIN"
   ],
   "name": "Power User",
   "scopes": [
    "apps:list",
    "cold_start_subscription:read",
    "cold_start_subscription:update",
    "findings:list",
    "kontra:login",
    "kontra:read",
    "org:read",
    "org_inspect_configuration:validate",
    "org_user:list",
    "org_user_notification:create",
    "org_user_notification:delete",
    "org_user_notification:read",
    "org_user_notification:update",
    "project:create",
    "project:delete",
    "project:update",
    "roles:list",
    "subscriptions:read",
    "teams:list"
   ]
  },
  {
   "description": "",
   "id": "033d8bd8-849f-4665-9dd8-72787c0b2494",
   "id_aliases": [
    "TEAM_DEFINED"
   ],
   "name": "Team Defined",
   "scopes": [
    "apps:list",
    "findings:list",
    "org:read",
    "reports:read",
    "roles:list",
    "subscriptions:read"
   ]
  },
  {
   "description": "This is a custom role - it features an organization_id since it's specific to an organization",
   "id": "033d8bd8-849f-4665-9dd8-72787c0b2494",
   "name": "Custom Organization Role",
   "organization_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
   "scopes": [
    "apps:list",
    "reports:read",
    "roles:list",
    "subscriptions:read"
   ]
  }
 ]
}
```
```
{
 "name": "Custom team role",
 "description": "This is a custom team role",
 "scopes": [
  "apps:list",
  "findings:list",
  "org:read",
  "roles:list",
  "subscriptions:read"
 ],
 "role_type": "team"
}
```
201 · application/json

```
{
 "ok": true,
 "response": {
  "id": "e7ca42af-8dd5-4928-8eb9-28d5e41b5564",
  "name": "Member",
  "resource_type": "organization",
  "description": "",
  "scopes": [
   "apps:list",
   "findings:list",
   "org:read",
   "roles:list",
   "subscriptions:read"
  ],
  "role_type": "team"
 }
}
```
```
{
 "name": "Member",
 "description": "This is a member role",
 "scopes": [
  "apps:list",
  "findings:list",
  "org:read",
  "roles:list",
  "subscriptions:read"
 ]
}
```
```
{
 "ok": true,
 "response": [
  "apps:list",
  "findings:list",
  "org:read",
  "roles:list",
  "subscriptions:read"
 ]
}
```
```perl
{
 "ok": true,
 "response": [
  {
   "name": "Peter Gibbons",
   "email": "peter@example.com",
   "id_v2": "61f9da5b-d316-419d-a206-1a006ae9e3a5",
   "team_membership": [
    {
     "team_name": "",
     "team_id": "",
     "role": "033d8bd8-849f-4665-9dd8-72787c0b2494",
     "role_name": "Team Defined",
     "role_aliases": [
      "TEAM_DEFINED"
     ]
    },
    {
     "team_name": "ATeam",
     "team_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
     "role": "6d5fbe08-0512-46e0-b5d2-45902ee6c0ba",
     "role_name": "Guest",
     "role_aliases": [
      "GUEST"
     ]
    }
   ]
  }
 ]
}
```
```
{
 "org_role": "TEAM_DEFINED"
}
```
```perl
{
 "ok": true,
 "response": {
  "groups": [
   {
    "group_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
    "group_name": "Group1",
    "members": [
     {
      "user_id_v2": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
      "email": "example@qwiet.ai"
     },
     {
      "user_id_v2": "5b588f3a-7fe0-444d-afbb-213141321233",
      "email": "example2@qwiet.ai"
     }
    ],
    "teams": [
     {
      "team_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
      "team_name": "Team1",
      "role": "TEAM_MANAGER"
     },
     {
      "team_id": "5b588f3a-7fe0-444d-afbb-213141321233",
      "team_name": "Team2",
      "role": "TEAM_MEMBER"
     }
    ]
   },
   {
    "group_id": "5b588f3a-7fe0-444d-afbb-213141321233",
    "group_name": "Group2"
   }
  ]
 }
}
```
```
{
 "name": "ATeam",
 "applications": [
  "app01"
 ],
 "team_membership": [
  {
   "user_id_v2": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
   "team_role": "a003f608-67d1-11eb-b8a6-fbc4104446af"
  }
 ]
}
```
```
{
 "ok": true,
 "response": {
  "team_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b"
 }
}
```
```
{
 "ok": true,
 "response": [
  {
   "team_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
   "team_name": "Team1"
  },
  {
   "team_id": "5b588f3a-7fe0-444d-afbb-213141321233",
   "team_name": "Team2,"
  }
 ]
}
```
```
{
 "version": 1,
 "add_team_membership": [
  {
   "user_id_v2": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
   "team_role": "a003f608-67d1-11eb-b8a6-fbc4104446af"
  }
 ],
 "remove_team_membership": [
  {
   "user_id_v2": "77788f3a-7fe0-444d-afbb-c0d5ee04139b",
   "team_role": "a003f608-67d1-11eb-b8a6-fbc4104446af"
  }
 ]
}
```
```
{
 "ok": true,
 "response": {
  "version": 1,
  "team_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
  "team_name": "ATeam",
  "applications": [
   "one_application_id"
  ],
  "users": [
   {
    "user_id_v2": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
    "team_role": "a003f608-67d1-11eb-b8a6-fbc4104446af"
   }
  ]
 }
}
```
```
{
 "version": 1,
 "add_applications": [
  "app01"
 ],
 "remove_applications": [
  "app02"
 ]
}
```
```
{
 "version": 1,
 "change_name": "a new name"
}
```
```
{
 "ok": true,
 "response": {
  "version": 1,
  "team_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
  "team_name": "a new name",
  "applications": [
   "one_application_id"
  ],
  "users": [
   {
    "user_id_v2": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
    "team_role": "a003f608-67d1-11eb-b8a6-fbc4104446af"
   }
  ]
 }
}
```
```
{
 "version": 1,
 "add_applications": [
  "app01"
 ],
 "remove_applications": [
  "app02"
 ],
 "add_team_membership": [
  {
   "user_id_v2": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
   "team_role": "a003f608-67d1-11eb-b8a6-fbc4104446af"
  }
 ],
 "remove_team_membership": [
  {
   "user_id_v2": "77788f3a-7fe0-444d-afbb-c0d5ee04139b",
   "team_role": "a003f608-67d1-11eb-b8a6-fbc4104446af"
  }
 ]
}
```
```
{
 "version": 1
}
```
```
{
 "ok": true,
 "response": [
  {
   "group_id": "string",
   "group_name": "string",
   "members": [
    {
     "user_id": "string",
     "email": "string"
    }
   ],
   "teams": [
    {
     "team_id": "string",
     "team_name": "string",
     "role": "string"
    }
   ]
  }
 ]
}
```
```
{
 "group_ids": [
  {
   "group_id": "string",
   "team_role": "string"
  }
 ]
}
```
```
{
 "team_role": "string"
}
```
200 · text/html

```html
<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8" />
    <!-- report data -->
  </head>
  <body></body>
</html>
```
```
{
 "idp_metadata_url": "http://example.com",
 "idp_metadata": "string",
 "allow_implicit_invites": true,
 "default_org_role": "string",
 "sign_auth_requests": true,
 "allow_idp_initiated_logins": true,
 "name": "string"
}
```
```
{
 "ok": true,
 "response": [
  {
   "idp_metadata_url": "http://example.com",
   "idp_metadata": "string",
   "allow_implicit_invites": true,
   "default_org_role": "string",
   "sign_auth_requests": true,
   "allow_idp_initiated_logins": true,
   "name": "string",
   "idp_default_relay_state": "string",
   "sp_metadata_url": "http://example.com",
   "sp_login_url": "http://example.com"
  }
 ]
}
```
```
{
 "idp_metadata_url": "http://example.com",
 "idp_metadata": "string",
 "allow_implicit_invites": true,
 "default_org_role": "string",
 "sign_auth_requests": true,
 "allow_idp_initiated_logins": true
}
```
```
[
 {
  "name": "string",
  "email": "string",
  "organization_role": "SUPER_ADMIN",
  "team_membership": [
   {
    "team_id": "string",
    "role": "TEAM_ADMIN"
   }
  ]
 }
]
```
```perl
{
 "ok": true,
 "response": {
  "users": [
   {
    "idv2": "c0da4f6a-7041-4fb3-850f-b89fcfaddf43",
    "idv1": "string",
    "name": "string",
    "email": "user@example.com",
    "emailVerified": true,
    "membership": [
     {
      "organization": "452c1a86-a0af-475b-b03f-724878b0f387",
      "organizationName": "string"
     }
    ],
    "invites": [
     {
      "organization": "452c1a86-a0af-475b-b03f-724878b0f387",
      "organizationName": "string",
      "inviteId": "14ca54c2-5d85-4c93-81b5-495a2e7e0ca4"
     }
    ],
    "lastLoginUTCTimestampHistory": [
     0
    ]
   }
  ],
  "rejected_emails": [
   "string"
  ],
  "rejected_org_roles": [
   "string"
  ],
  "rejected_team_roles": [
   "string"
  ]
 }
}
```
```
{
 "user_ids": [
  "497f6eca-6276-4993-bfeb-53cbbbba6f08"
 ]
}
```
```
{
 "ok": true,
 "response": {
  "reset": [
   "497f6eca-6276-4993-bfeb-53cbbbba6f08"
  ],
  "not_found": [
   "497f6eca-6276-4993-bfeb-53cbbbba6f08"
  ],
  "not_saml": [
   "497f6eca-6276-4993-bfeb-53cbbbba6f08"
  ]
 }
}
```
200 · application/sarif\+json

```
"string"
```
```
[
 {
  "id": "string",
  "search_name": "string",
  "path_name": "string",
  "search_query": "string",
  "updated_at": "2019-08-24T14:15:22Z"
 }
]
```
```
{
 "search_name": "string",
 "path_name": "string",
 "search_query": "string"
}
```
```
{
 "ok": true,
 "response": [
  {
   "id": "1",
   "app": "hello-qwiet",
   "type": "vuln",
   "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
   "tags": [
    {
     "key": "severity",
     "value": "info"
    },
    {
     "key": "cvss_score",
     "value": 2
    }
   ]
  }
 ]
}
```
```
{
 "purls": [
  "pkg:maven/commons-io/commons-io@2.5"
 ]
}
```
```
{
 "ok": true,
 "response": [
  {
   "purl": "pkg:maven/commons-io/commons-io@2.5",
   "licenses": [
    "Apache-2.0"
   ],
   "cves": [
    {
     "id": "CVE-2021-29425",
     "internalId": "GHSA-gwrp-pvrq-jmwv",
     "assigner": "GitHub",
     "cweIds": [
      "CWE-20",
      "CWE-22"
     ],
     "references": [
      {
       "url": "string",
       "name": "string",
       "refsource": "string",
       "tags": [
        "string"
       ]
      }
     ],
     "descriptions": [
      {
       "lang": "string",
       "value": "string"
      }
     ],
     "impact": {
      "exploitabilityScore": 0,
      "impactScore": 0,
      "cvssV3": {
       "version": "string",
       "vectorString": "string",
       "confidentialityImpact": "string",
       "integrityImpact": "string",
       "availabilityImpact": "string",
       "baseScore": 0,
       "attackVector": "string",
       "attackComplexity": "string",
       "privilegesRequired": "string",
       "userInteraction": "string",
       "scope": "string",
       "baseSeverity": "string"
      }
     },
     "publishedDate": "2019-08-24T14:15:22Z",
     "lastModifiedDate": "2019-08-24T14:15:22Z"
    }
   ]
  }
 ]
}
```
```perl
{
 "ok": true,
 "response": {
  "scans": [
   {
    "id": "1234",
    "app": "hello-qwiet",
    "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
    "successful": true,
    "is_default_branch": true,
    "started_at": "2019-08-24T14:15:22Z",
    "completed_at": "2019-08-24T14:15:22Z",
    "language": "javascript",
    "number_of_expressions": 10,
    "tags": { },
    "oss_info": {
     "enabled": true,
     "successful": true,
     "failure_reason": "string"
    },
    "counts": [
     {
      "key": "category",
      "value": "XSS",
      "finding_type": "vuln",
      "count": 42
     }
    ],
    "findings_summaries": [
     {
      "finding_type": "vuln",
      "total": 10,
      "total_reachable": 0,
      "total_ignored": 1,
      "total_fixed": 3,
      "by_severity": {
       "info": {
        "total": 6
       },
       "critical": {
        "total": 3,
        "total_fixed": 3
       },
       "moderate": {
        "total": 1,
        "total_ignored": 1
       }
      },
      "by_category": {
       "Sensitive Data Leak": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      },
      "by_assignee": {
       "test@qwiet.ai": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      }
     }
    ],
    "total": 101,
    "total_fixed": 42,
    "total_ignored": 17
   }
  ]
 }
}
```
```
{
 "ok": true,
 "response": {
  "source": {
   "id": "1234",
   "app": "hello-qwiet",
   "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
   "successful": true,
   "started_at": "2019-08-24T14:15:22Z",
   "completed_at": "2019-08-24T14:15:22Z",
   "language": "javascript",
   "number_of_expressions": 10,
   "tags": { }
  },
  "target": {
   "id": "1234",
   "app": "hello-qwiet",
   "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
   "successful": true,
   "started_at": "2019-08-24T14:15:22Z",
   "completed_at": "2019-08-24T14:15:22Z",
   "language": "javascript",
   "number_of_expressions": 10,
   "tags": { }
  },
  "new": [
   {
    "id": "1",
    "app": "hello-qwiet",
    "type": "vuln",
    "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
    "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure",
    "severity": "low",
    "owasp_category": "a3-sensitive-data-exposure",
    "category": "Sensitive Data Leak",
    "version_first_seen": "string",
    "details": { },
    "internal_id": "sensitive-to-http/f5ecc6f0cae821f47a06c939d1b9c7ee",
    "regression": true
   }
  ],
  "fixed": [
   {
    "id": "1",
    "app": "hello-qwiet",
    "type": "vuln",
    "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
    "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure",
    "severity": "low",
    "owasp_category": "a3-sensitive-data-exposure",
    "category": "Sensitive Data Leak",
    "version_first_seen": "string",
    "details": { },
    "internal_id": "sensitive-to-http/f5ecc6f0cae821f47a06c939d1b9c7ee",
    "regression": true
   }
  ],
  "common": [
   {
    "id": "1",
    "app": "hello-qwiet",
    "type": "vuln",
    "title": "Sensitive Data Leak: Sensitive data contained in HTTP request/response",
    "description": "Sensitive data included in HTTP request/response. This could result in sensitive data exposure",
    "severity": "low",
    "owasp_category": "a3-sensitive-data-exposure",
    "category": "Sensitive Data Leak",
    "version_first_seen": "string",
    "details": { },
    "internal_id": "sensitive-to-http/f5ecc6f0cae821f47a06c939d1b9c7ee",
    "regression": true
   }
  ]
 }
}
```
```
{
 "version": 2,
 "meta": {
  "num_findings": 5,
  "kind": "single",
  "send-to-jira": true
 },
 "source": {
  "branch": "main"
 },
 "target": {
  "branch": "feature-branch"
 },
 "rules": [
  {
   "id": "no-crits",
   "tags": {
    "severity": [
     "critical"
    ]
   },
   "threshold": 0,
   "num_findings": 100
  }
 ]
}
```
```perl
{
 "ok": true,
 "response": [
  {
   "id": "1234",
   "app": "hello-qwiet",
   "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
   "successful": true,
   "is_default_branch": true,
   "started_at": "2019-08-24T14:15:22Z",
   "completed_at": "2019-08-24T14:15:22Z",
   "language": "javascript",
   "number_of_expressions": 10,
   "tags": { },
   "oss_info": {
    "enabled": true,
    "successful": true,
    "failure_reason": "string"
   },
   "counts": [
    {
     "key": "category",
     "value": "XSS",
     "finding_type": "vuln",
     "count": 42
    }
   ],
   "findings_summaries": [
    {
     "finding_type": "vuln",
     "total": 10,
     "total_reachable": 0,
     "total_ignored": 1,
     "total_fixed": 3,
     "by_severity": {
      "info": {
       "total": 6
      },
      "critical": {
       "total": 3,
       "total_fixed": 3
      },
      "moderate": {
       "total": 1,
       "total_ignored": 1
      }
     },
     "by_category": {
      "Sensitive Data Leak": {
       "total": 10,
       "total_fixed": 3,
       "total_ignored": 1
      }
     },
     "by_assignee": {
      "test@qwiet.ai": {
       "total": 10,
       "total_fixed": 3,
       "total_ignored": 1
      }
     }
    }
   ],
   "total": 101,
   "total_fixed": 42,
   "total_ignored": 17
  }
 ]
}
```
```
{
 "ok": true,
 "response": [
  {
   "source": {
    "id": 1
   },
   "target": {
    "id": 1
   },
   "rules": {
    "property1": {
     "by_tag": {
      "property1": {
       "property1": 0,
       "property2": 0
      },
      "property2": {
       "property1": 0,
       "property2": 0
      }
     },
     "reachable": 0,
     "matched": 0,
     "over_threshold": 0,
     "findings": [
      {
       "id": 0,
       "title": "string",
       "tags": {
        "property1": [
         "string"
        ],
        "property2": [
         "string"
        ]
       }
      }
     ]
    },
    "property2": {
     "by_tag": {
      "property1": {
       "property1": 0,
       "property2": 0
      },
      "property2": {
       "property1": 0,
       "property2": 0
      }
     },
     "reachable": 0,
     "matched": 0,
     "over_threshold": 0,
     "findings": [
      {
       "id": 0,
       "title": "string",
       "tags": {
        "property1": [
         "string"
        ],
        "property2": [
         "string"
        ]
       }
      }
     ]
    }
   },
   "totals": {
    "by_tag": {
     "property1": {
      "property1": 0,
      "property2": 0
     },
     "property2": {
      "property1": 0,
      "property2": 0
     }
    },
    "reachable": 0,
    "matched": 0,
    "over_threshold": 0,
    "findings": [
     {
      "id": 0,
      "title": "string",
      "tags": {
       "property1": [
        "string"
       ],
       "property2": [
        "string"
       ]
      }
     }
    ]
   }
  }
 ]
}
```
```
{
 "ok": true,
 "response": {
  "2017": {
   "uncategorized": {
    "Authentication Bypass": 0,
    "Cross-Site Request Forgery": 0,
    "Deprecated Function Use": 0,
    "Fingerprinting": 0,
    "Insecure Direct Object Reference": 0,
    "Invalid Certificate Validation": 0,
    "Open Redirect": 0,
    "Phishing": 0,
    "Potential Cross-Site Scripting": 0,
    "Potential NoSQL Injection": 0,
    "Potential Regex Injection": 0,
    "Potential Remote Code Execution": 0,
    "Potential Server-Side Request Forgery": 0,
    "Potential XML External Entities": 0,
    "Remote Code Execution": 0,
    "Security Misconfiguration": 0,
    "Server-Side Request Forgery": 0,
    "Weak Cipher": 0,
    "Weak Hash": 0,
    "Weak Random": 0,
    "Weak Secret Storage": 0
   },
   "a1-injection": {
    "Command Injection": 0,
    "Cross-Site Scripting": 0,
    "Deprecated Function Use": 0,
    "Deserialization": 0,
    "HTTP to Database": 0,
    "Header Injection": 0,
    "JSON Injection": 0,
    "LDAP Injection": 0,
    "Log Forging": 0,
    "Mail Injection": 0,
    "NoSQL Injection": 0,
    "Open Redirect": 0,
    "Potential SQL Injection": 0,
    "Prototype Pollution": 0,
    "Regex Injection": 0,
    "Remote Code Execution": 0,
    "SQL Injection": 0,
    "Security Best Practices": 0,
    "Sensitive Data Leak": 0,
    "Server-Side Request Forgery": 0,
    "Unsafe Lambda Call": 0,
    "Unsafe Reflection": 0,
    "XML External Entities": 0,
    "XPath Injection": 0
   },
   "a2-broken-authentication": {
    "Insecure Authentication": 0,
    "Security Misconfiguration": 0,
    "Session Injection": 0,
    "Timing Attack": 0
   },
   "a3-sensitive-data-exposure": {
    "Crypto": 0,
    "Denial of Service": 0,
    "Deprecated Function Use": 0,
    "Error Handling": 0,
    "Hardcoded Credentials": 0,
    "Security Best Practices": 0,
    "Security Misconfiguration": 0,
    "Sensitive Data Exposure": 0,
    "Sensitive Data Leak": 0,
    "Sensitive Data Usage": 0,
    "Weak Cipher": 0,
    "Weak Hash": 0
   },
   "a4-xml-external-entities": {
    "XML External Entities": 0
   },
   "a5-broken-access-control": {
    "Authentication Bypass": 0,
    "CRLF Injection": 0,
    "Directory Traversal": 0,
    "HTTP to Model": 0,
    "Insecure Content Provider": 0,
    "Insecure Data Storage": 0,
    "Insecure File Provider Paths": 0,
    "Loose File Permissions": 0,
    "Race Condition": 0,
    "Session Injection": 0
   },
   "a6-security-misconfiguration": {
    "Cross-Site Request Forgery": 0,
    "Cross-Site Scripting": 0,
    "Denial of Service": 0,
    "Directory Listing": 0,
    "Hardcoded Credentials": 0,
    "Improper Input Validation": 0,
    "Intent Redirection": 0,
    "Security Best Practices": 0,
    "Security Misconfiguration": 0,
    "Sensitive Data Leak": 0,
    "Weak Secret Storage": 0
   },
   "a7-cross-site-scripting": {
    "Cross-Site Scripting": 0,
    "Potential Cross-Site Scripting": 0,
    "Security Misconfiguration": 0,
    "Template Injection": 0
   },
   "a8-insecure-deserialization": {
    "Deserialization": 0
   },
   "a9-using components with known vulnerabilities": {
    "Denial of Service": 0,
    "Deprecated Function Use": 0,
    "Security Best Practices": 0,
    "Weak Random": 0
   }
  },
  "2021": {
   "uncategorized": {
    "Authentication Bypass": 0,
    "Cross-Site Request Forgery": 0,
    "Deprecated Function Use": 0,
    "Fingerprinting": 0,
    "Insecure Direct Object Reference": 0,
    "Invalid Certificate Validation": 0,
    "Open Redirect": 0,
    "Phishing": 0,
    "Potential Cross-Site Scripting": 0,
    "Potential NoSQL Injection": 0,
    "Potential Regex Injection": 0,
    "Potential Remote Code Execution": 0,
    "Potential Server-Side Request Forgery": 0,
    "Potential XML External Entities": 0,
    "Remote Code Execution": 0,
    "Security Misconfiguration": 0,
    "Server-Side Request Forgery": 0,
    "Weak Cipher": 0,
    "Weak Hash": 0,
    "Weak Random": 0,
    "Weak Secret Storage": 0
   },
   "a01-broken-access-control": {
    "Authentication Bypass": 0,
    "CRLF Injection": 0,
    "Directory Listing": 0,
    "Directory Traversal": 0,
    "HTTP to Model": 0,
    "Insecure Content Provider": 0,
    "Insecure Data Storage": 0,
    "Insecure File Provider Paths": 0,
    "Loose File Permissions": 0,
    "Race Condition": 0,
    "Security Misconfiguration": 0,
    "Session Injection": 0
   },
   "a02-cryptographic-failures": {
    "Denial of Service": 0,
    "Deprecated Function Use": 0,
    "Security Misconfiguration": 0,
    "Weak Random": 0
   },
   "a03-injection": {
    "Command Injection": 0,
    "Cross-Site Scripting": 0,
    "Deprecated Function Use": 0,
    "Deserialization": 0,
    "HTTP to Database": 0,
    "Header Injection": 0,
    "Improper Input Validation": 0,
    "JSON Injection": 0,
    "LDAP Injection": 0,
    "Log Forging": 0,
    "Mail Injection": 0,
    "NoSQL Injection": 0,
    "Open Redirect": 0,
    "Potential Cross-Site Scripting": 0,
    "Potential SQL Injection": 0,
    "Prototype Pollution": 0,
    "Regex Injection": 0,
    "Remote Code Execution": 0,
    "SQL Injection": 0,
    "Security Best Practices": 0,
    "Security Misconfiguration": 0,
    "Sensitive Data Leak": 0,
    "Server-Side Request Forgery": 0,
    "Template Injection": 0,
    "Unsafe Lambda Call": 0,
    "Unsafe Reflection": 0,
    "XML External Entities": 0,
    "XPath Injection": 0
   },
   "a04-insecure-design": {
    "Denial of Service": 0,
    "Security Best Practices": 0
   },
   "a05-security-misconfiguration": {
    "Cross-Site Request Forgery": 0,
    "Cross-Site Scripting": 0,
    "Crypto": 0,
    "Denial of Service": 0,
    "Error Handling": 0,
    "Hardcoded Credentials": 0,
    "Intent Redirection": 0,
    "Security Best Practices": 0,
    "Security Misconfiguration": 0,
    "Sensitive Data Exposure": 0,
    "Sensitive Data Leak": 0,
    "Sensitive Data Usage": 0,
    "Weak Cipher": 0,
    "Weak Hash": 0,
    "Weak Secret Storage": 0,
    "XML External Entities": 0
   },
   "a06-vulnerable-and-outdated-components": { },
   "a07-identification-and-authentication-failures": {
    "Hardcoded Credentials": 0,
    "Insecure Authentication": 0,
    "Security Misconfiguration": 0,
    "Session Injection": 0,
    "Timing Attack": 0
   },
   "a08-software-and-data-integrity-failures": {
    "Deserialization": 0
   },
   "a09-security-logging-and-monitoring-failures": { },
   "a10-server-side-request-forgery-(ssrf)": { }
  }
 }
}
```
```
{
 "ok": true,
 "response": [
  "teams:read",
  "apps:list",
  "github:install"
 ]
}
```
```
{
 "ok": true,
 "response": [
  "scans:read",
  "findings:list",
  "findings:read"
 ]
}
```
```
{
 "ok": true,
 "response": [
  "roles:read",
  "team:read",
  "team:update"
 ]
}
```
```
{
 "ok": true,
 "response": {
  "analysis_configuration": {
   "secrets": {
    "entropy": 0,
    "disable": true
   }
  }
 }
}
```
```
{
 "analysis_configuration": {
  "secrets": {
   "entropy": 0,
   "disable": true
  }
 }
}
```
```
{
 "ok": true,
 "response": [
  {
   "id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
   "label": "Jira plugin",
   "description": "This role grants the token permissions required for the Qwiet Jira Plugin.",
   "role_type": "managed"
  }
 ]
}
```
```
{
 "ok": true,
 "response": [
  {
   "id": "b7f521ca-d3f8-4a22-b7d9-8d12b1a7c1b7",
   "label": "Jira integration token",
   "description": "This token was generated to integrate the Qwiet Jira Plugin",
   "role_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
   "token_type": "integration"
  }
 ]
}
```
```
{
 "label": "On-prem Jira",
 "description": "Used by the on-prem Jira integration to communicate with Qwiet",
 "role_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b",
 "token_type": "integration",
 "valid_for_seconds": 600
}
```
```
{
 "ok": true,
 "response": {
  "value": "this_is_the_token_value_that_will_only_be_exposed_once",
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "label": "On-prem Jira",
  "token_type": "integration",
  "description": "Used by the on-prem Jira integration to communicate with Qwiet",
  "role_id": "5b588f3a-7fe0-444d-afbb-c0d5ee04139b"
 }
}
```
```perl
{
 "ok": true,
 "response": {
  "idv2": "c0da4f6a-7041-4fb3-850f-b89fcfaddf43",
  "idv1": "string",
  "name": "string",
  "email": "user@example.com",
  "emailVerified": true,
  "membership": [
   {
    "organization": "452c1a86-a0af-475b-b03f-724878b0f387",
    "organizationName": "string"
   }
  ],
  "invites": [
   {
    "organization": "452c1a86-a0af-475b-b03f-724878b0f387",
    "organizationName": "string",
    "inviteId": "14ca54c2-5d85-4c93-81b5-495a2e7e0ca4"
   }
  ],
  "lastLoginUTCTimestampHistory": [
   0
  ]
 }
}
```
```perl
{
 "ok": true,
 "response": [
  {
   "version": "0a907104bfe6175e3a3ea375e2cb7728",
   "scan": {
    "id": "1234",
    "app": "hello-qwiet",
    "version": "f348b507198fee7b6b57a460ef8a6c94783c59258f823dfcde41a2b5cb69765f",
    "successful": true,
    "is_default_branch": true,
    "started_at": "2019-08-24T14:15:22Z",
    "completed_at": "2019-08-24T14:15:22Z",
    "language": "javascript",
    "number_of_expressions": 10,
    "tags": { },
    "oss_info": {
     "enabled": true,
     "successful": true,
     "failure_reason": "string"
    },
    "counts": [
     {
      "key": "category",
      "value": "XSS",
      "finding_type": "vuln",
      "count": 42
     }
    ],
    "findings_summaries": [
     {
      "finding_type": "vuln",
      "total": 10,
      "total_reachable": 0,
      "total_ignored": 1,
      "total_fixed": 3,
      "by_severity": {
       "info": {
        "total": 6
       },
       "critical": {
        "total": 3,
        "total_fixed": 3
       },
       "moderate": {
        "total": 1,
        "total_ignored": 1
       }
      },
      "by_category": {
       "Sensitive Data Leak": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      },
      "by_assignee": {
       "test@qwiet.ai": {
        "total": 10,
        "total_fixed": 3,
        "total_ignored": 1
       }
      }
     }
    ],
    "total": 101,
    "total_fixed": 42,
    "total_ignored": 17
   },
   "findings_summaries": [
    {
     "finding_type": "vuln",
     "total": 10,
     "total_reachable": 0,
     "total_ignored": 1,
     "total_fixed": 3,
     "by_severity": {
      "info": {
       "total": 6
      },
      "critical": {
       "total": 3,
       "total_fixed": 3
      },
      "moderate": {
       "total": 1,
       "total_ignored": 1
      }
     },
     "by_category": {
      "Sensitive Data Leak": {
       "total": 10,
       "total_fixed": 3,
       "total_ignored": 1
      }
     },
     "by_assignee": {
      "test@qwiet.ai": {
       "total": 10,
       "total_fixed": 3,
       "total_ignored": 1
      }
     }
    }
   ],
   "total": 1489,
   "total_fixed": 131,
   "total_ignored": 197
  }
 ]
}
```
```
{
 "client_id": "string",
 "client_secret": "string",
 "auth_url": "string",
 "api_url": "string"
}
```
```
{
 "enrolled_for": [
  "string"
 ],
 "scope": "string",
 "is_enabled": true
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Download the [OpenAPI specification](https://docs.shiftleft.io/redocusaurus/plugin-redoc-0.yaml).

The Qwiet API allows you to programmatically interact with Qwiet. You can manage users and their roles and get scan-related information, such as which applications were scanned and what vulnerabilities were identified by Qwiet as being present. You can also compare scans to see changes to your applications over time.