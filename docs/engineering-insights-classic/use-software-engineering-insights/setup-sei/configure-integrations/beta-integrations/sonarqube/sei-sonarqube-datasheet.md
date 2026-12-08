---
title: "sei-sonarqube-datasheet"
path: /engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/sonarqube/sei-sonarqube-datasheet.md
depth: 6
in_degree: 3
out_degree: 2
images_b64: 0
---
#### Sonar analysesDirect link to heading(sonar-analyses)

Metadata
- key
- data
- projectVersion
- buildString
- manualNewCodePeriodBaseline
- revision
- events

#### Sonar branchesDirect link to heading(sonar-branches)
- name
- isMain
- type
- analysisDate
- excludedFromPurge
- status
- measures

#### Sonar pull request and issuesDirect link to heading(sonar-pull-request-and-issues)
- key
- title
- branch
- base
- status
- analysisDate
- url
- target
- measures
- issues
- analyses

#### Sonar projectsDirect link to heading(sonar-projects)
- organization
- key
- name
- qualifier
- visibility
- lastAnalysisDate
- revision
- uuid
- path
- longName
- enabled
- measures
- branches
- pullRequests
- analyses

#### Sonar quality gatesDirect link to heading(sonar-quality-gates)
- id
- name
- isDefault
- isBuiltIn
- actions
- status
- statusFailing
- failing

| [Previous Connect with SonarQube Server](../../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/sonarqube/sei-sonar-self-managed.md) | [Next SonarQube](../../../../../../engineering-insights-classic/use-software-engineering-insights/setup-sei/configure-integrations/beta-integrations/sonarqube/index.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

SEI uses Rest APIs to connect to SonarQube. Using these API calls SEI, which ingests metadata for SonarQube issues, analyses, projects, and quality gates. This metadata is used to generate engineering metrics and insights in Harness SEI.