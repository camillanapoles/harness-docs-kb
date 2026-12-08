---
title: "sei-jira-datasheet"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/sei-jira-datasheet.md
depth: 5
in_degree: 8
out_degree: 2
images_b64: 0
---
#### Jira issuesDirect link to heading(jira-issues)

Metadata
- id
- key
- changelog
- issuetype
- project
- fixVersions
- resolution
- resolutiondate
- created
- priority
- labels
- versions
- issuelinks
- assignee
- updated
- status
- components
- description
- summary
- creator
- duedate
- progress
- total
- votes
- comment
- comments
- description\_length
- description\_text
- statuscategorychangedate
- watches
- issuerestriction
- aggregateprogress
- timetracking
- workratio
- worklog

#### Jira sprintsDirect link to heading(jira-sprints)
- id
- state
- name
- startDate
- endDate
- completeDate
- activateDate
- originBoardId
- goal

#### Jira statusesDirect link to heading(jira-statuses)
- description
- name
- id
- statusCategory

#### Jira projectsDirect link to heading(jira-projects)
- id
- key
- description
- lead
- components
- issueTypes
- assigneeType
- versions
- name
- roles
- projectTypeKey
- simplified
- style
- isPrivate
- projectKeys
- priority\_scheme
- default\_priorities

#### Jira usersDirect link to heading(jira-users)
- accountId
- accountType
- name \(Jira connect app\)
- key
- displayName
- active
- emailAddress \(Jira connect app\)

#### Jira custom fieldsDirect link to heading(jira-custom-fields)

The system ingests all the custom fields as specified by the user.

| [Previous Jira Use Cases](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/jira-recommendations.md) | [Next Jira Cloud](../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/jira/index.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness SEI connects to Jira via REST APIs, that is used for ingesting metadata for Jira Issues, Projects, Users, Statuses, and Sprints. By default, Harness SEI captures all standard fields across these entities, and users can also specify custom fields for ingestion.