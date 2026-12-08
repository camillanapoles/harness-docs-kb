---
title: "segments"
path: /feature-management-experimentation/management-and-administration/api-best-practices/segments.md
depth: 3
in_degree: 2
out_degree: 5
images_b64: 2
---
## OverviewDirect link to heading(overview)

You can use the Admin API to create, edit, and delete segments programmatically using HTTP-based API calls. This allows you to manage your data from external systems instead of using the UI.

This approach is useful if you have a customer data platform that manages user segments, and you would like to use these segments for targeting in a feature flag.

## PrerequisitesDirect link to heading(prerequisites)
- Install [cURL](https://curl.se/). This application is a free HTTP API client that we will use to make API calls in this document. It should be installed already if you are on a Mac or a Linux machine. If you are more comfortable with other ways to call HTTP endpoints or other HTTP clients, you should be able to follow along. It is a command line tool, so you need to have basic familiarity with the CMD.exe command prompt on Windows or Terminal emulators on Mac or Linux machines.
- You need to create an Admin API key. You can create this by navigating to **Admin settings** and then **API keys**. Click the **Action** button and from the menu list, select **Create API key** in the top right.
The following page displays:
![][img-1]
Select **Admin** as this tutorial’s API key needs to be for the Admin API. Give it a name and optionally restrict it to environments and projects that you are using the API key for.
Once you click **Create**, an API key is available for use:
![][img-2]

This page uses `$apiKey` to replace the actual API key that we gathered previously. Replace this with what you have copied as the API key.

## Manage segmentsDirect link to heading(manage-segments)

One of the most important parts of experimentation is managing your segments. A segment is a list of keys for a traffic type, each key having certain attributes. For example, if your traffic type is account, then the segment would be a list of accounts. If the traffic type is user, it would be a list of users. Segments allow you to group users in order to perform experiments, they are used as part of targeting rules within a feature flag.

Now, let us say you want to create a segment. Segments live in individual workspaces, so you need to get the workspace Id of the workspace you want to create the segment in.

To do that, call the Workspaces API endpoint:

The response you get shows the workspaces and their workspace IDs.

Notice there is also an offset, limit, and totalCount, similar to the groups API endpoint, you can set a `?limit=<limit>` parameter up to 200 in order to get up to 200 workspaces in one API call, or you can set the `?offset=<offset>` parameter in order to offset the API call’s returned workspaces to skip the first certain number of workspaces.

Now that we have the workspace we want, we can create a segment in that workspace. We call it *friendly\_customers\_2* with a description `this is a segment that groups friendly customers`. It uses the account `trafficType`.

The response shows the successful segment creation.

To review the segment we created, we can call the GET method to list all of our segments in our workspace:

This returns the list of segments:

Again, similar to workspaces, we also have the `offset`, `limit`, and `totalCount` parameters available here. Take down the `trafficTypeid` value as this is necessary to populate the segment keys.

We can log into the Harness FME user interface to view this segment. However, segments are like feature flags. The segment exists at a workspace level, but the definition of the segment lives at the environment level.

To add keys to this segment, you first need to create the keys and their attributes. In Harness FME, these segment keys are also referred to as identities.

Creating identities first is only necessary if you have attributes that you need to associate to the identities in the segment, otherwise the segments can have keys created directly and you can skip this step.

To populate the segment in an environment, you need to get the environment ID values.

Use the HTTP GET method on the environments endpoint like the following:

The above returns a list of the environment ID values, such as below:

So let us say you have 2 friendly customers in our segment, with various attributes that you want to use for viewing within Harness FME. It is important to note that these are not used for targeting.

`Key`

`NumEmployees`

`HQState`

Annie’s Apples

350

PA

Bob’s Berries

200

CA

You need to create a JSON object with this data using the following format:

We have done so below, showing our data in this JSON format. Notice the escaped apostrophes. Escaping the apostrophe may be different depending on what tool or language you are using.

Now you need to send this to the identities endpoint to create these identities to be used in a segment, using the environment and trafficType IDs that have been gathered from earlier API calls:

The response returns the created identities:

We have to activate the segment definition in the environment in order to populate the segment.

The HTTP POST method to the endpoint of the segment in the environment activates the segment and makes it ready for use in the environment:

The return value below shows the segment, environment, and traffic type:

Now with the identities created and the segment activated, the segment can be populated with an array of the key values.

Here we have also added another key, *Carl's Craisins*. Even though the identity was not created previously, the call to the segment endpoint is successful and the segment is populated with all 3 keys.

Segments can at maximum only store 100,000 identities and JSON updates can only add 10,000 at one time. The CSV file-based approach can add up to 100,000 identities in a single upload.

We can also use an API call to confirm the segment keys are populated:

The above API call returns a list of segment keys:

Log in to the Harness FME user interface to view the segment that was populated.

Select **Bob’s Berries** and then the **Attributes** tab at the top to view the attributes associated for this environment.

Do the same for **Carl’s Craisins** and notice the attributes are blank.

These can be updated by sending another POST command to the identities endpoint.

If the data is:

Carl’s Craisins

400

OR

Then we can build a JSON object like the following:

And send across the identity like so:

We should get an affirmative response from the endpoint. Reviewing in the Harness FME user interface confirms it. The POST endpoint we used here for updating the identity is the same one used for creating an identity.

These three identities and this segment can now be used for experimentation and feature flag targeting. The attributes here are mostly for ease of use in the Harness FME user interface. The attributes sent here cannot be used for attribute-based targeting.

If you want to delete a key from a segment, say if they are no longer part of it for whatever reason, there is a removeKeys PUT endpoint that can be called with a comment to denote why it was deleted:

The endpoint has the ID of the environment but the name of the segment in it.

The value returned by the endpoint should show the confirmation message of the deleted key.

The comment sent shows up in the audit logs for the segment.

Finally, to remove this segment, you can call DELETE on the segments endpoint with our segment name as part of the API endpoint.

The endpoint returns true to denote a successful delete operation.

Deleting segments happens at the workspace level. It is possible to delete the segment definition for an environment individually \(i.e., deactivate it\), but to do that requires removing all keys to make the segment empty. The deactivate endpoint can be used if necessary.

If we list segments it in, our workspace should no longer show up:

Which returns the following list of workspace level segments:

You have completed this tutorial including the whole lifecycle of segments from creation to deletion.

## See alsoDirect link to heading(see-also)

Go to the following pages for more information:
- [API Reference Documentation](https://docs.split.io/reference/feature-flag-overview)
- [API Wrappers Examples](../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/index.md)
- [Postman API Collection](https://github.com/splitio/public-api-postman)

## Next stepsDirect link to heading(next-steps)
- Go to [Import thousands of customer keys to an existing segment](../../../feature-management-experimentation/management-and-administration/api-best-practices/examples/import-keys.md) to import thousands of customer keys into an existing segment.
- Go to [Creating, editing, and deleting feature flags](../../../feature-management-experimentation/management-and-administration/api-best-practices/feature-flags.md) to create, edit, and delete feature flags with the Admin API.

| [Previous Managing users and groups](../../../feature-management-experimentation/management-and-administration/api-best-practices/users-and-groups.md) | [Next Approval flows and change requests](../../../feature-management-experimentation/management-and-administration/api-best-practices/approvals.md) |

Last updated 4 days ago

Was this helpful?
```bash
curl --location --request GET 'https://api.split.io/internal/api/v2/workspaces' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey'
```
```
{
 "objects": [
  {
  "name": "Default",
  "type": "workspace",
  "id": "id-defaultWorkspace-UUID",
  "requiresTitleAndComments": false
  },
…….
],
 "offset": 0,
 "limit": 10,
 "totalCount": 3
}
```
```bash
curl --location --request POST 'https://api.split.io/internal/api/v2/segments/ws/id-defaultWorkspace-UUID/trafficTypes/account' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey' \
--data-raw '{
  "name":"friendly_customers_2",
  "description":"this is a segment that groups friendly customers"
}'
```
```
{
 "name": "friendly_customers_22",
 "description": "this is a segment that groups friendly customers",
 "trafficType": {
   "id": "id-accountTrafficType-UUID",
   "name": "account"
 },
 "creationTime": 1646087605575,
 "tags": null
}
```
```bash
curl --location --request GET 'https://api.split.io/internal/api/v2/segments/ws/id-defaultWorkspace-UUID' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey'
```
```
{
 "objects":
  {
   "name": "beta_accounts",
   "description": "",
   "trafficType": {
    "id": "id-accountTrafficType-UUID",
    "name": "account"
  },
  "creationTime": 1642939348450,
  "tags": null
  },
……..
  {
   "name": "friendly_customers_2",
   "description": "this is a segment that groups friendly customers",
   "trafficType": {
    "id": "id-accountTrafficType-UUID",
    "name": "account"
   },
   "creationTime": 1646087291578,
   "tags": null
  },
 …..
 ],
 "offset": 0,
 "limit": 20,
 "totalCount": 7
}
```
```bash
curl --location --request GET 'https://api.split.io/internal/api/v2/environments/ws/id-defaultWorkspace-UUID' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey'
```
```
[
 {
  "name": "Prod-Default",
  "id": "id-prodEnv-UUID",
  "production": true
 },
 {
  "name": "Staging-Default",
  "id": "id-stgEnv-UUID",
  "production": false
 }
]
```
```
[
 {
  "key":"<string: key>",
  "values":{
   "<string: attribute_id>":"<string: value>",
   "<string: attribute_id2>":"<string: value2>"
 }
 },
 {
 "key":"<string: key2>",
 "values":{
  "<string: attribute_id>":"<string: value>",
  "<string: attribute_id2>":"<string: value2>"
  }
 }
]
```
```
[
 {
  "key":"Annie\'s Apples",
  "values":{"NumEmployees":350, "HQState":"PA"}
 },
 {
  "key":"Bob\'s Berries",
  "values":{"NumEmployees":200, "HQState":"CA"}
  }
]
```
```bash
curl --location --request POST 'https://api.split.io/internal/api/v2/trafficTypes/id-accountTrafficType-UUID/environments/id-prodEnv-UUID/identities' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey' \
--data-raw '[
 {
  "key":"Annie'\''s Apples",
  "values":{"NumEmployees":350, "HQState":"PA"}
 },
 {
  "key":"Bob'\''s Berries",
  "values":{"NumEmployees":200, "HQState":"CA"}
 }
]
'
```
```
{
 "objects": [
  {
  "values": {
   "NumEmployees": "350",
   "HQState": "PA"
   },
   "key": "Annie's Apples",
…….
  },
  {
   "values": {
    "NumEmployees": "200",
    "HQState": "CA"
  },
  "key": "Bob's Berries",
……..
  }
 ],
 "failed": [],
 "metadata": null,
 "offset": null,
 "limit": null,
 "count": null,
 "total": null
}
```
```bash
curl --location --request POST 'https://api.split.io/internal/api/v2/segments/id-prodEnv-UUID/friendly_customers_22' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey'
```
```
{
 "name": "friendly_customers_22",
 "environment": {
  "id": "id-prodEnv-UUID",
  "name": "Production-Default"
 },
 "trafficType": {
 "id": "id-accountTrafficType-UUID",
 "name": "account"
 },
 "creationTime": 1646150507341
}
```
```bash
curl --location --request PUT 'https://api.split.io/internal/api/v2/segments/id-prodEnv-UUID/friendly_customers_2/upload' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey' \
--data-raw '["Annie'\''s Apples", "Bob'\''s Berries", "Carl'\''s Craisins"]'
```
```
{
 …….
 "environmentURN": {
  "type": "Environment",
  "id": "id-prodEnv-UUID",
  "name": "Prod-Default"
 },
 "name": "friendly_customers_2",
…….
  },
"description": "this is a segment that groups friendly customers",
…………
"status": "ACTIVE",
"creationTime": 1646134007733,
"lastUpdateTime": 1646134726088,
……..
"type": "Segment"
}
```
```bash
curl --location --request GET 'https://api.split.io/internal/api/v2/segments/id-prodEnv-UUID/friendly_customers_2/keys' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey'
```
```
{
 "keys": [
  {
  "key": "Annie's Apples"
  },
  {
  "key": "Bob's Berries"
  },
  {
  "key": "Carl's Craisins"
  }
 ],
 "openChangeRequestId": null,
 "count": 3,
 "offset": 0,
 "limit": 100
}
```
```
[
 {
"key":"Carl\'s Craisins",
"values":{"NumEmployees":400, "HQState":"OR"}
  }
]
```
```bash
curl --location --request POST 'https://api.split.io/internal/api/v2/trafficTypes/id-accounts-UUID/environments/id-prodEnv-UUID/identities' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey' \
--data-raw '[
 {
  "key":"Carl'\''s Craisins",
  "values":{"NumEmployees":400, "HQState":"OR"}
 }
]
'
```
```bash
curl --location --request PUT 'https://api.split.io/internal/api/v2/segments/id-prodEnv-UUID/friendly_customers_2/removeKeys' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey' \
--data-raw '{"keys": ["Annie'\''s Apples"], "comment": "deleted via API"}'
```
```
{
 "code": 200,
 "message": "Deleted 1 keys",
 "details": null,
 "transactionId": null
}
```
```bash
curl --location --request DELETE 'https://api.split.io/internal/api/v2/segments/ws/id-defaultWorkspace-UUID/friendly_customers_2' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer $apiKey'
```
```
{
 "objects": [
  {
   "name": "beta_accounts",
 …….
   "name": "beta_users",
 ……..
   "name": "employees",
 …….
   "name": "qa_teams",
 ……..
   "name": "strategic_accounts",
 ……
 ],
 "offset": 0,
 "limit": 20,
 "totalCount": 5
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
