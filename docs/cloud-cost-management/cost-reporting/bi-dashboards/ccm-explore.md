---
title: "ccm-explore"
path: /cloud-cost-management/cost-reporting/bi-dashboards/ccm-explore.md
depth: 3
in_degree: 2
out_degree: 5
images_b64: 0
---
## TroubleshootingDirect link to heading(troubleshooting)

### Field not appearing in ExploreDirect link to heading(field-not-appearing)

If a field listed in this reference does not appear in the Explore view, verify that the corresponding connector is enabled and that your cloud billing export is active. Fields from a specific provider only populate after cost data has been ingested.

### Data not refreshingDirect link to heading(data-not-refreshing)

Cloud billing data is typically available with a 24–72 hour delay depending on the provider. If data appears stale, check that your billing connector is healthy and that the export pipeline has run recently.

| [Previous Video Tutorials for Dashboards](../../../cloud-cost-management/cost-reporting/bi-dashboards/videos.md) | [Next Tutorials and Use Cases](../../../cloud-cost-management/cost-reporting/bi-dashboards/use-cases.md) |

Last updated 18 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

### Before you beginDirect link to heading(before-you-begin)
- Review the [Harness Dashboards documentation](../../../harness-platform/use-harness-platform/harness-dashboards.md) for general dashboard functionality
- Understand how to [Create Dashboards](../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-legacy/create-dashboards.md) in the Harness platform

### CACM exploreDirect link to heading(cacm-explore)

CACM provides different Explore options with dimensions and measures for each cloud provider. Below is a comprehensive list of available data fields for each provider.

Account-level tags \(AWS `accountTag/`, GCP `projectLabels/`, and Azure inherited subscription tags\) are also available as fields you can filter and group by in BI Dashboards. Go to [Account tags in CACM](../../../cloud-cost-management/use-cacm/account-level-tags.md) to understand how each provider surfaces them.

### AWS billing & transaction field referenceDirect link to heading(aws-billing-and-transaction-field-reference)

Below is a comprehensive reference for AWS Bill fields.

**Bill**

Field Group

Label Short

Name

Description
Bill Type

aws.billtype

The type of bill that this report covers. There are three bill types: Anniversary \(for services used during the month\), Purchase \(for upfront service fees\), and Refund \(for refunds\).
Billing Entity

aws.billingentity

Helps you identify whether your invoices or transactions are for AWS Marketplace or for purchases of other AWS services. Possible values include: AWS – Identifies a transaction for AWS services other than in AWS Marketplace. AWS Marketplace – Identifies a purchase in AWS Marketplace.
Invoice ID

aws.bill\_invoice\_id

The ID associated with a specific line item. Until the report is final, the InvoiceId is blank.
Payer Account ID

aws.awspayeraccountid

The account ID of the paying account. For an organization in AWS Organizations, this is the account ID of the management account.

Billing Period End / Date

aws.billingperiodenddate\_date

The end date of the billing period that is covered by this report. Note: the timezone is configurable in widget settings.

Billing Period End / Month

aws.billingperiodenddate\_month

Billing Period End / Month Name

aws.billingperiodenddate\_month\_name

Billing Period End / Quarter

aws.billingperiodenddate\_quarter

Billing Period End / Time

aws.billingperiodenddate\_time

Billing Period End / Week

aws.billingperiodenddate\_week

Billing Period End / Year

aws.billingperiodenddate\_year

Billing Period Start / Date

aws.billingperiodstartdate\_date

The start date of the billing period that is covered by this report. Note: the timezone is configurable in widget settings.

Billing Period Start / Month

aws.billingperiodstartdate\_month

Billing Period Start / Month Name

aws.billingperiodstartdate\_month\_name

Billing Period Start / Quarter

aws.billingperiodstartdate\_quarter

Billing Period Start / Time

aws.billingperiodstartdate\_time

Billing Period Start / Week

aws.billingperiodstartdate\_week

Billing Period Start / Year

aws.billingperiodstartdate\_year

**Identity**
Line Item ID

aws.lineitemid

This field is generated for each line item and is unique in a given partition. This does not guarantee that the field will be unique across an entire delivery \(that is, all partitions in an update\) of the AWS CUR. The line item ID is not consistent between different Cost and Usage Reports and cannot be used to identify the same line item across different reports.
Time Interval

aws.timeinterval

The time interval that this line item applies to, in the following format: YYYY-MM-DDTHH:flag\_mm:ssZ/YYYY-MM-DDTHH:flag\_mm:ssZ. The time interval is in UTC and can be either daily or hourly, depending on the granularity of the report.

**Line Item**
Blended Rate

aws.blendedrate

The average rate for each SKU across the entire organization. For example, for EC2 this is the average cost of Reserved Instances and On-Demand Instances. Blended rates are used to allocate costs to member accounts.
Currency Code

aws.currencycode

The ISO 4217 code for the currency used in AWS billing \(e.g., USD, EUR\).
Legal Entity

aws.legalentity

The Seller of Record of a specific product or service. In most cases, the invoicing entity and legal entity are the same. The values might differ for third-party AWS Marketplace transactions. Possible values include: Amazon Web Services, Inc. – The entity that sells AWS services. Amazon Web Services India Private Limited – The local Indian entity that acts as a reseller for AWS services in India.
Line Item Description

aws.lineitemdescription

The description of the line item type. For example, the description of a usage line item summarizes what type of usage you incurred during a specific time period.
Line Item Type

aws.lineitemtype

The type of charge covered by this line item. Possible values include: Credit, DiscountedUsage, Fee, Refund, RIFee, Tax, Usage, and SavingsPlanCoveredUsage.
Normalization Factor

aws.normalizationfactor

A factor that normalizes different instance sizes within the same instance family for comparison.
Product Code

aws.productcode

The code for the AWS product. For example, Amazon EC2 is represented as AmazonEC2.
Resource ID

aws.resourceid

Resource ID refers to a column that displays the unique identifier of a specific resource you provisioned within your AWS account, like an EC2 instance, S3 bucket, or RDS database, if you choose to include individual resource IDs in your report; essentially, it allows you to pinpoint exactly which resource is associated with a particular cost line item in your billing data.
Tax Type

aws.taxtype

The type of tax applied to AWS billing \(e.g., sales tax, VAT in CUR\).
Unblended Rate

aws.unblendedrate

The unblended rate is the rate associated with an individual account's service usage. For Amazon EC2 and Amazon RDS line items that have an RI discount applied to them, the UnblendedRate is zero. Line items with an RI discount have a LineItemType of DiscountedUsage.
Usage Account ID

aws.aws\_usageaccountid\_hidden

The account ID of the account that used this line item. For organizations, this can be either the management account or a member account. You can use this field to track costs or usage by account.
Usage Account Name

aws.aws\_usageaccountname

AWS account names.

Usage End Time Period / Date

aws.end\_date

The end date and time for the corresponding line item in UTC, exclusive. The format is YYYY-MM-DDTHH:flag\_mm:ssZ. Note: the time zone can be configured in widget settings.

Usage End Time Period / Month

aws.end\_month

Usage End Time Period / Month Name

aws.end\_month\_name

Usage End Time Period / Quarter

aws.end\_quarter

Usage End Time Period / Time

aws.end\_time

Usage End Time Period / Week

aws.end\_week

Usage End Time Period / Year

aws.end\_year

Usage Start Time Period / Date

aws.start\_date

The start date and time for the line item in UTC, inclusive. The format is YYYY-MM-DDTHH:flag\_mm:ssZ. Note: the time zone can be configured in widget settings.

Usage Start Time Period / Month

aws.start\_month

Usage Start Time Period / Month Name

aws.start\_month\_name

Usage Start Time Period / Quarter

aws.start\_quarter

Usage Start Time Period / Time

aws.start\_time

Usage Start Time Period / Week

aws.start\_week

Usage Start Time Period / Year

aws.start\_year
Usage Type

aws.usagetype

The usage details of the line item. For example, USW2-BoxUsage:m2.2xlarge describes an M2 High Memory Double Extra Large instance in the US West \(Oregon\) Region.

**Pricing**
Lease Contract Length

aws.leasecontractlength

The duration of a lease contract for a reserved AWS resource \(e.g., 1 year, 3 years for EC2, RDS\).
Public On-Demand Rate

aws.publicondemandrate

The public On-Demand Instance rate in this billing period for the specific line item of usage. If you have SKUs with multiple On-Demand public rates, the equivalent rate for the highest tier is displayed. For example, services offering free-tiers or tiered pricing.
Purchase Option

aws.purchase\_option

How you chose to pay for this line item. Valid values are All Upfront, Partial Upfront, and No Upfront.
Rate ID

aws.rateid

The unique identifier for an AWS pricing rate in billing \(e.g., for specific service SKUs\).
Term

aws.term

Specifies the billing term for an AWS resource, such as On-Demand, Reserved, or Savings Plan, indicating the commitment level and pricing model
Unit

aws.unit

The pricing unit that AWS used for calculating your usage cost. For example, the pricing unit for Amazon EC2 instance usage is in hours.

**Billing & Cost Management**

Billing & Cost Management

Capacity Status

aws.awscapacitystatus

Current status of an AWS resource's capacity \(e.g., active, scaling, exhausted\).

Counts Against Quota

aws.awscountsagainstquota

Indicates if the usage counts against a defined service quota \(e.g., 'Yes', 'No'\).

Data Transfer Quota

aws.awsdatatransferquota

The data transfer quota associated with the service or free tier.

Fee Code

aws.feecode

A unique code identifying a specific AWS service fee in billing.

Fee Description

aws.feedescription

A human-readable description of a specific AWS service fee in billing.

Free Overage

aws.awsfreeoverage

Indicates if usage is part of a free tier overage.

Free Query Types

aws.freequerytypes

Types of queries exempt from charges under AWS free tier or conditions \(e.g., Athena, CloudWatch queries\).

Free Tier

aws.awsfreetier

Describes the type of free tier usage \(e.g., '12 Months Free', 'Always Free'\).

Free Trial

aws.awsfreetrial

Indicates if the usage is part of a free trial for a service.

Free Usage Included

aws.freeusageincluded

The amount of free usage included in an AWS service offering \(e.g., GB, hours in free tier\).

Offer

aws.offer

The specific offer, promotion, or pricing plan applied to the usage.

Offering Class

aws.offeringclass

The class of AWS reservation offering \(e.g., standard, convertible for Reserved Instances\).

Overage Type

aws.overagetype

The type of overage charges incurred after exceeding a quota or free tier limit.

Pricing Unit

aws.pricingunit

The pricing unit that AWS used for calculating your usage cost.

Reserve Type

aws.reservetype

The type of reservation made.

Term Type

aws.termtype

The term type for a commitment, such as 'On-Demand' or 'Reserved'.

Trial Product

aws.trialproduct

Indicates if the product usage is part of a trial period.

Upfront Commitment

aws.upfrontcommitment

The upfront commitment made for a service or reservation \(e.g., 'Yes', 'No'\).

**Compute & Instance Specifications**

Compute & Instance Specifications

Accelerator Size

aws.awsacceleratorsize

The size or capacity of the hardware accelerator associated with the resource.

Accelerator Type

aws.awsacceleratortype

The type of hardware accelerator used, such as GPU, FPGA, or AWS Inferentia.

CPU Type

aws.awscputype

The manufacturer or architecture of the CPU, such as 'Intel', 'AMD', or 'AWS Graviton'.

Clock Speed

aws.awsclockspeed

The clock speed of the processor for the compute resource, typically measured in GHz.

Compute Family

aws.awscomputefamily

The family of the compute resource, such as 'General Purpose' or 'Compute Optimized'.

Compute Type

aws.awscomputetype

The specific type of compute resource within a family, often indicating the processor generation or capabilities \(e.g., 'Standard', 'High-CPU'\).

Current Generation

aws.currentgeneration

Indicates whether an AWS resource or instance is of the current hardware generation \(e.g., Yes/No for EC2 m5 vs. m4\).

ECU

aws.ecu

Elastic Compute Unit \(ECU\), a measure of CPU capacity for AWS compute resources \(e.g., EC2, Lambda\).

Elastic Graphics Type

aws.awselasticgraphicstype

The type of Elastic Graphics accelerator attached to a Windows instance.

Engine

aws.engine

The core engine powering an AWS service \(e.g., EC2 compute, RDS database engine\).

Engine Code

aws.enginecode

A code representing the specific engine version or variant used by an AWS service.

GPU

aws.gpu

The number of GPUs on an instance. This field applies to services like Amazon EC2 and Amazon SageMaker when using GPU-accelerated instances.

GPU Memory

aws.gpumemory

The total amount of memory, measured in gigabytes \(GB\), available on the instance's GPU. This applies to services like Amazon EC2 and Amazon SageMaker. Common values include 16, 32, etc.

Instance

aws.instance

The specific instance identifier within AWS services.

Instance Family

aws.instancefamily

The family of instance types \(e.g., 'm' for general purpose, 'c' for compute optimized\).

Instance Function

aws.instancefunction

The role or purpose of an AWS instance \(e.g., compute-optimized, storage-optimized, web server\).

Instance SKU

aws.instancesku

The Stock Keeping Unit identifier for a specific AWS instance configuration.

**Compute & Instance Specifications \(continued\)**

Instance Type

aws.instancetype

The type of instance used \(e.g., t2.micro, m5.large\).

Instance Type Family

aws.instancetypefamily

The broader family grouping for AWS instance types.

Intel AVX Available

aws.intelavxavailable

Indicates if Intel Advanced Vector Extensions \(AVX\) are available on the instance.

Intel AVX2 Available

aws.intelavx2available

Indicates if Intel Advanced Vector Extensions 2 \(AVX2\) are available on the instance.

Intel Turbo Available

aws.intelturboavailable

Indicates if Intel Turbo Boost Technology is available on the instance.

Memory

aws.memory

The amount of memory associated with the resource, typically measured in GB.

Memory \(GiB\)

aws.memorygib

The amount of memory in gibibytes \(GiB\) associated with the resource.

Memory Type

aws.memorytype

The type of memory used by the resource \(e.g., DDR4, GDDR6\).

Network Performance

aws.networkperformance

The network performance capability of the resource \(e.g., 'High', 'Moderate', '25 Gigabit'\).

Physical CPU

aws.physicalcpu

The number of physical CPU cores available on the instance.

Physical GPU

aws.physicalgpu

The number of physical GPUs available on the instance.

Physical Processor

aws.physicalprocessor

The specific model of the physical processor used in the compute resource.

Processor Architecture

aws.processorarchitecture

The architecture of the processor \(e.g., 'x86\_64', 'arm64'\).

Processor Features

aws.processorfeatures

Special features or capabilities of the processor.

Tenancy

aws.tenancy

The tenancy option for an instance \(e.g., 'Shared', 'Dedicated', 'Host'\).

vCPU

aws.vcpu

The number of virtual CPUs associated with the resource.

**Database & Analytics**

Database & Analytics

Broker Engine

aws.awsbrokerengine

The message broker engine type for a service like Amazon MQ \(e.g., RabbitMQ, ActiveMQ\).

Cache Engine

aws.awscacheengine

The type of caching engine used \(e.g., Redis, Memcached\).

CloudSearch Version

aws.awscloudsearchversion

The API version of the Amazon CloudSearch domain.

Database Edition

aws.awsdatabaseedition

The edition of a database used in an AWS service \(e.g., SQL Server Enterprise, Oracle Standard, MySQL Community\).

Database Engine

aws.databaseengine

The database engine type used in an AWS service \(e.g., MySQL, PostgreSQL, Aurora\).

Directory Size

aws.directorysize

The size or edition of the AWS Directory, such as 'Standard', 'Enterprise', or 'Small', which often corresponds to the edition of AWS Managed Microsoft AD.

Directory Type

aws.directorytype

Identifies the specific type of AWS Directory Service deployed, such as 'Microsoft AD', 'Simple AD', or 'Shared Microsoft AD'.

Directory Type Description

aws.directorytypedescription

A detailed explanation of the resource type, such as compute or storage.

High Availability

aws.awshighavailability

Indicates if the resource is configured for high availability \(e.g., 'Multi-AZ'\).

Indexing Source

aws.awsindexingsource

The source for an indexing job, such as in Amazon Kendra.

Real-Time Operation

aws.realtimeoperation

Indicates if an AWS operation is real-time \(e.g., Yes/No for Kinesis, Lambda\) in billing.

Supported Modes

aws.supportedmodes

The operational modes supported by an AWS service \(e.g., On-Demand, Provisioned for Lambda\).

**Deployment & Architecture**

Deployment & Architecture

Architectural Review

aws.architecturalreview

Indicates whether an architectural review was conducted for an AWS resource or service.

Architecture Support

aws.architecturesupport

Level of support provided for a specific AWS architecture \(e.g., basic, premium\).

Availability Zone

aws.availabilityZone

Specifies the geographical location of the AWS resources, indicating the specific data center within a region where the resource is deployed \(e.g., us-east-1a\)

Deployment Location

aws.awsdeploymentlocation

The location where the application or resource is deployed \(e.g., 'Edge', 'Region'\).

Deployment Model

aws.awsdeploymentmodel

The deployment model used, such as 'Single-AZ' or 'Multi-AZ'.

Deployment Option

aws.deploymentoption

The deployment model for an AWS service \(e.g., On-Demand, Reserved, Spot, Dedicated Host\) affecting cost or usage.

Maximum Capacity

aws.awsmaximumcapacity

The maximum capacity of a provisioned resource.

Running Mode

aws.runningmode

The operational mode of an AWS resource \(e.g., active, standby for RDS, ELB\).

Server Location

aws.awsserverlocation

The physical location of the server, often more specific than a region.

Snowball Type

aws.awssnowballtype

The type of AWS Snowball device used \(e.g., 'Snowball Edge', 'Snowcone'\).

**Geographic & Location**

Geographic & Location

Country

aws.awscountry

The country where the resource or service is located or where usage originated.

From Location

aws.fromlocation

The physical or virtual location from which an AWS service is accessed \(e.g., region, edge location\).

From Location Type

aws.fromlocationtype

The type of location from which an AWS service is accessed \(e.g., region, availability zone, edge location\).

Geo Region Code

aws.georegioncode

The geographic region code for AWS services \(e.g., US, EU, APAC\).

Location

aws.location

The geographical location of an AWS resource or usage \(e.g., us-east-1, global\).

Location Type

aws.locationtype

The type of location for an AWS resource \(e.g., region, availability zone, edge location\).

To Country

aws.awstocountry

The destination country for data transfer.

To Location

aws.awstolocation

The destination location for data transfer, such as a specific AWS Region or 'Internet'.

To Location Type

aws.awstolocationtype

The type of the destination location for data transfer, such as 'AWS Region' or 'AWS Edge Location'.

Transfer Type

aws.transfertype

The direction or nature of data transfer, such as inbound or outbound.

**Instance Capacity**

Instance Capacity

Awsinstancecapacity10xlarge

aws.awsinstancecapacity10xlarge

The compute capacity status or allocation for 10xlarge instances.

Awsinstancecapacity16xlarge

aws.awsinstancecapacity16xlarge

The compute capacity status or allocation for 16xlarge instances.

aws.awsinstancecapacity18xlarge

The compute capacity status or allocation for 18xlarge instances.

aws.awsinstancecapacity24xlarge

The compute capacity status or allocation for 24xlarge instances.

Awsinstancecapacity2xlarge

aws.awsinstancecapacity2xlarge

The compute capacity status or allocation for 2xlarge instances.

Awsinstancecapacity32xlarge

aws.awsinstancecapacity32xlarge

The compute capacity status or allocation for 32xlarge instances.

Instancecapacity12xlarge

aws.instancecapacity12xlarge

The compute capacity status or allocation for 12xlarge AWS instances \(e.g., vCPUs, availability\) for usage tracking.

Instancecapacity18xlarge

aws.instancecapacity18xlarge

The compute capacity status or allocation for 18xlarge AWS instances \(e.g., vCPUs, availability\) for usage tracking.

Instancecapacity24xlarge

aws.instancecapacity24xlarge

The compute capacity status or allocation for 24xlarge AWS instances \(e.g., vCPUs, availability\) for usage tracking.

Instancecapacity4xlarge

aws.instancecapacity4xlarge

The compute capacity status or allocation for 4xlarge AWS instances \(e.g., vCPUs, availability\) for usage tracking.

Instancecapacity8xlarge

aws.instancecapacity8xlarge

The compute capacity status or allocation for 8xlarge AWS instances \(e.g., vCPUs, availability\) for usage tracking.

Instancecapacity9xlarge

aws.instancecapacity9xlarge

The compute capacity status or allocation for 9xlarge AWS instances \(e.g., vCPUs, availability\) for usage tracking.

### Azure billing & transaction field referenceDirect link to heading(azure-billing-and-transaction-field-reference)

Below is a concise, collapsible reference. Click a group to expand its table.

### Transaction and billingDirect link to heading(billing-and-transaction)

**Account**

Azure Name

Account ID

azure.account\_id

The primary identifier for the account. Displays the EA Account ID if available, otherwise falls back to the Subscription ID.

Account Name

azure.account\_name

The primary name for the account. Displays the EA Account Name if available, otherwise falls back to the Subscription Name.

Account Owner ID

azure.azure\_account\_owner\_id

The email ID of the EA enrollment account owner.

Azure Cloud Provider Entity Id

azure.azure\_cloudprovider\_entity\_id

azure.azure\_billing\_account\_id

Unique identifier for the root billing account.

Billing Account Name

azure.azure\_billing\_account\_name

Name of the billing account.

Billing Profile ID

azure.azure\_billing\_profile\_id

Unique identifier of the EA enrollment, pay-as-you-go subscription or MCA billing profile.

Billing Profile Name

azure.azure\_billing\_profile\_name

Name of the EA enrollment, pay-as-you-go subscription or MCA billing profile.

**Billing Period End / Date**

azure.azure\_billing\_period\_end\_date

The end date of the billing period.

azure.azure\_billing\_period\_end\_month

azure.azure\_billing\_period\_end\_month\_name

azure.azure\_billing\_period\_end\_quarter

azure.azure\_billing\_period\_end\_time

azure.azure\_billing\_period\_end\_week

azure.azure\_billing\_period\_end\_year

**Billing Period Start / Date**

azure.azure\_billing\_period\_start\_date

The start date of the billing period.

azure.azure\_billing\_period\_start\_month

azure.azure\_billing\_period\_start\_month\_name

azure.azure\_billing\_period\_start\_quarter

azure.azure\_billing\_period\_start\_time

azure.azure\_billing\_period\_start\_week

azure.azure\_billing\_period\_start\_year

**Commitments & Benefits**

Benefit ID

azure.azure\_benefit\_id

Unique identifier for the purchased savings plan instance.

Benefit Name

azure.azure\_benefit\_name

Reservation ID

azure.azure\_reservation\_id

Unique identifier for the purchased reservation instance.

Reservation Name

azure.azure\_reservation\_name

Name of the purchased reservation instance.

**Cost Allocation**

Cost Allocation Rule Name

azure.azure\_cost\_allocation\_rule\_name

Name of the Cost Allocation rule that is applicable to the record.

Cost Center

azure.azure\_cost\_center

The cost center defined for the subscription for tracking costs.

**Currency**

Billing Currency Code

azure.azure\_billing\_currency\_code

Currency associated with the billing account.

**Customer**

Customer Name

azure.azure\_customer\_name

Name of the Microsoft Entra tenant for the customer's subscription.

Customer Tenant ID

azure.azure\_customer\_tenant\_id

Identifier of the Microsoft Entra tenant of the customer's subscription.

**End Time Period / Date**

End Time Period / Date

azure.end\_date

The usage or purchase date of the charge. Specifies the unit of time for the visualizations.

End Time Period / Month

azure.end\_month

End Time Period / Month Name

azure.end\_month\_name

End Time Period / Quarter

azure.end\_quarter

End Time Period / Time

azure.end\_time

End Time Period / Week

azure.end\_week

End Time Period / Year

azure.end\_year

**Invoice**

azure.azure\_invoice\_id

The unique document ID listed on the invoice PDF.

Invoice Section ID

azure.azure\_invoice\_section\_id

Unique identifier for the EA department or MCA invoice section.

Invoice Section Name

azure.azure\_invoice\_section\_name

Name of the EA department or MCA invoice section.

Previous Invoice ID

azure.azure\_previous\_invoice\_id

Reference to an original invoice if the line item is a refund.

**Partner**

Reseller MPN ID

azure.azure\_reseller\_mpn\_id

ID for the reseller associated with the subscription.

Reseller Name

azure.azure\_reseller\_name

The name of the reseller associated with the subscription.

**Start Time Period / Date**

Start Time Period / Date

azure.start\_date

Start Time Period / Month

azure.start\_month

Start Time Period / Month Name

azure.start\_month\_name

Start Time Period / Quarter

azure.start\_quarter

Start Time Period / Time

azure.start\_time

Start Time Period / Week

azure.start\_week

Start Time Period / Year

azure.start\_year

**Subscription**

Subscription ID

azure.azure\_subscription\_id

Unique identifier for the Azure subscription.

Subscription Name

azure.azure\_subscription\_name

Name of the Azure subscription.

**Transaction Details**

Frequency

azure.azure\_frequency

Indicates whether a charge is expected to repeat. Charges can either happen once \(OneTime\), repeat on a monthly or yearly basis \(Recurring\), or be based on usage \(UsageBased\).

Transaction Type

azure.azure\_charge\_type

Indicates whether the charge represents usage \(Usage\), a purchase \(Purchase\), or a refund \(Refund\).

**Usage Date**

Usage Date

azure.usage\_date

The usage date of the charge in yyyy-mm-dd format.

Usage Month

azure.usage\_month

Usage Month Name

azure.usage\_month\_name

Usage Quarter

azure.usage\_quarter

Usage Time

azure.usage\_time

Usage Week

azure.usage\_week

Usage Year

azure.usage\_year

### LocationDirect link to heading(location)

Location \(Normalized\)

azure.azure\_location

The normalized location used to resolve inconsistencies in region names. For example, US East.

Meter Region

azure.azure\_meter\_region

The name of the Azure region associated with the meter. It generally aligns with the resource location, except for certain global meters.

Region

azure.region

The geographic area where Azure hosts your resources.

Keys

azure\_tags.key

Master list of all keys. Tag Key that you can use to track costs associated with specific areas/entities within your business.

Values

azure\_tags.value

Master list of all values. Tag Value that you can use to track costs associated with specific areas/entities within your business.

### Usage and pricingDirect link to heading(pricing-and-usage)

**Credit Eligibility**

Is Azure Credit Eligible \(Yes / No\)

azure.azure\_is\_azure\_credit\_eligible

Indicates if the charge is eligible to be paid for using Azure credits.

**Pricing**

Currency

azure.azure\_pricing\_currency

Currency associated with the pricing unit.

Effective Price \(Resource Rate\)

azure.azure\_resource\_rate

The price for a given product or service that represents the actual rate that you end up paying per unit.

Pay-As-You-Go Price

azure.azure\_pay\_g\_price

The market price, also referred to as retail or list price, for a given product or service.

Pricing Model

azure.azure\_pricing\_model

Identifier that indicates how the meter is priced. \(Values: OnDemand, Reservation, Spot, and SavingsPlan\)

azure.azure\_term

Displays the term for the validity of the offer. For example: For reserved instances, it displays 12 months. Not applicable for Azure consumption.

Unit Price

azure.azure\_unit\_price\_hub

The price for a given Azure product or service inclusive of any negotiated discount on top of the market price.

**Usage**

Unit Of Measure

azure.azure\_unit\_of\_measure

The unit of measure for billing for the service. For example, compute services are billed per hour.

### Resource & service detailsDirect link to heading(resource-and-service-details)

**Account**

Tenant ID

azure.azure\_tenant\_id

A globally unique identifier \(GUID\) that identifies your organization's instance of Azure Active Directory \(Azure AD\), also known as Microsoft Entra ID.

**Compute Instance**

Instance Category

azure.instance\_category

The functional category of the instance \(e.g., General Purpose\), derived from its family.

azure.instance\_family

The family of the Compute Engine VM \(e.g., Dv3 Series\), extracted from the meter name.

Instance Size

azure.instance\_size

An abstract 'T-shirt' size \(e.g., Small, Medium, Large\) derived from the instance type's vCPU count.

azure.instance\_type

The specific VM size \(e.g., Standard\_D2s\_v3\), extracted from service metadata.

Operating System

azure.operating\_system

Operating system, extracted from the Meter Name. Best effort, may not apply to all services.

VM Scale Set Name

azure.vm\_scale\_set\_name

The name of the Virtual Machine Scale Set the resource belongs to, if applicable.

**Database**

DB Engine

azure.db\_engine

Database engine, extracted from the Meter Name for database services.

**Meter**

Meter Category

azure.azure\_meter\_category

Name of the classification category for the meter. For example, Cloud services and Networking.

Meter ID

azure.azure\_meter\_id

The unique identifier for the meter.

Meter Name

azure.azure\_meter\_name

The name of the meter. Meters are used to track a resource's usage for billing.

Meter Sub-Category

azure.azure\_meter\_sub\_category

Name of the meter subclassification category.

**Product**

Offer ID

azure.azure\_offer\_id

Name of the Azure offer, which is the type of Azure subscription that you have.

Product Name

azure.azure\_product\_name

Name of the product.

Product Order ID

azure.azure\_product\_order\_id

Unique identifier for the product order.

Product Order Name

azure.azure\_product\_order\_name

Unique name for the product order.

**Publisher**

Plan Name

azure.azure\_plan\_name

Marketplace plan name.

Publisher Name

azure.azure\_publisher\_name

The name of the publisher. For first-party services, this is typically 'Microsoft' or 'Microsoft Corporation'.

Publisher Type

azure.azure\_publisher\_type

Supported values: Microsoft, Azure, Marketplace.

**Resource**

Instance ID \(Resource ID\)

azure.azure\_instance\_id

Unique identifier of the Azure Resource Manager resource. Formed using subscription ID, resource group, providers, resource name, etc.

Item Description

azure.item\_description

A cleaned-up, human-readable version of the Meter Name, with common clutter removed.

Resource Group

azure.azure\_resource\_group

Name of the resource group the resource is in. A container that holds related resources for management.

Resource Name \(Friendly\)

azure.resource\_name\_friendly

A user-friendly resource name, prioritized to use the 'Name' tag, then the parsed name from the ID, then the raw name.

Resource Name \(Raw\)

azure.azure\_resource\_name

Name of the resource. Not all charges come from deployed resources.

Resource Name \(from ID\)

azure.resource\_name\_from\_id

The resource name parsed from the end of the full Resource ID path.

Resource Type

azure.azure\_resource\_type

Type of resource instance, e.g., Microsoft.Compute/virtualMachines. Not all charges come from deployed resources.

**Service**

Additional Info

azure.azure\_additional\_info

Service-specific metadata. For example, an image type for a virtual machine.

Consumed Service

azure.azure\_consumed\_service

Name of the service the charge is associated with.

Operation

azure.operation

A standardized operation derived from the Meter Category to align with concepts from other cloud providers \(e.g., Run Instance, Data Transfer, Storage\).

Product Family

azure.azure\_product\_family

Product family that the service belongs to.

Service Family

azure.azure\_service\_family

Service family that the service belongs to.

Service Name

azure.azure\_service\_name

The service family that the service belongs to \(e.g., Virtual Machines, Storage\).

Service Tier

azure.azure\_service\_tier

Name of the service subclassification category.

azure.usage\_type

A high-level categorization of the usage \(e.g., Compute, Storage, Networking\).

### Transaction and billingDirect link to heading(billing-and-transaction-1)

**Account**

GCP Name

Billing ID

billing\_account\_id

The unique identifier of the Cloud Billing account associated with the usage.

cloud\_provider\_entity\_id

The identifier for the specific cloud provider entity.

**Adjustment Info**

Adjustment Description

adjustment\_info\_description

A description of any billing adjustments, if applicable.

Adjustment ID

adjustment\_info\_id

The unique ID for the billing adjustment.

Adjustment Mode

adjustment\_info\_mode

The mode of the adjustment \(e.g., "MANUAL"\).

Adjustment Type

adjustment\_info\_type

The type of adjustment \(e.g., "CORRECTION", "GOODWILL"\).

**Currency**

Conversion Rate

currency\_conversion\_rate

The conversion rate used to translate the original cost into USD.

Original Currency

The currency used for the original cost, specified in ISO 4217 format.

**End Time Period / Date**

Date

end\_date

End of the usage window \(date\).

Hour

end\_hour

End time at hour granularity.

Month

End month.

Month Name

end\_month\_name

Quarter

End quarter.

Time

end\_time

End timestamp with time.

Week

End week.

Year

End year.

**Export Time Period / Date**

export\_date

Export timestamp \(date\).

Export month.

Export time.

Export week.

Export year.

**Invoice**

invoice\_month

Invoice month \(YYYYMM\).

invoice\_publisher\_type

Indicates whether the publisher is Google or a third-party marketplace.

**Start Time Period / Date**

start\_date

Start of the usage window \(date\).

start\_hour

Start time at hour granularity.

start\_time

Start timestamp with time.

Start month.

start\_month\_name

Start quarter.

Start week.

Start year.

**Transaction**

cost\_type

Indicates the type of cost \(regular, tax, rounding\_error, adjustment\).

seller\_name

The seller of the service, for example, Google Cloud or a Marketplace seller.

subscription\_instance\_id

The unique Subscription Instance ID associated with the cost.

Type

The transaction category, such as Usage, Credit, or Tax.

### CreditsDirect link to heading(credits)

**Credits**

Credit Full Name

gcp\_credits.gcp\_credit\_full\_name

The fully qualified resource name of the credit being applied.

Credit ID

gcp\_credits.gcp\_credit\_id

The unique identifier for the specific credit being applied.

Credit Name

gcp\_credits.gcp\_credit\_name

Display name of the credit.

Credit Type

gcp\_credits.gcp\_credit\_type

Category of credit \(e.g., PROMOTION, USAGE\_DISCOUNT\).

### LocationDirect link to heading(location-1)

**Location**

gcp.country

The country where the resource is hosted, derived from the location.

gcp.location

The specific location of the service, which can be a region or multi-region \(e.g., 'us'\).

gcp.region

The geographic region where the resource is hosted \(e.g., us-central1\).

Zone

gcp.zone

The zone where the resource is hosted \(e.g., us-central1-a\). Not all resources have a zone.

### ProjectDirect link to heading(project)

**Project**

Ancestors

Ancestor Display Name

gcp\_project\_ancestors.display\_name

The user-created name for the ancestor resource \(e.g., 'My Production Folder'\).

Ancestor Resource Name

gcp\_project\_ancestors.resource\_name

The relative resource name for each ancestor in the format 'resourceType/resourceNumber'.

Project Ancestry Numbers

gcp.gcp\_project\_ancestry\_numbers

The ancestors in the resource hierarchy for the project, shown as a path of numbers.
Project ID

gcp.gcp\_project\_id

The ID of the Google Cloud project that generated the cost.
Project Name

gcp.gcp\_project\_name

The user-assigned display name of the Google Cloud project.
Project Number

gcp.gcp\_project\_number

The unique, Google-assigned number of the Google Cloud project.

### Service & SKUDirect link to heading(service-and-sku)

**Service & SKU**

Categorization

Usage Family

gcp.usage\_family

A consolidated version of the GCP Product to align with the 'Usage Family' concept.

gcp.usage\_type

A high-level category derived from the SKU Description to simplify reporting \(e.g., Compute, Storage, Networking\).

Compute

gcp.instance\_category

The functional category of the instance, derived from its family \(e.g., General Purpose, Compute Optimized\).

gcp.instance\_family

The family of the Compute Engine VM \(e.g., E2, N2, C3\), displayed in uppercase to match standard Google Cloud convention.

Instance Size \(Abstract\)

gcp.instance\_size\_abstract

An abstract 'T-shirt' size \(e.g., Micro, Small, Medium, Large\) derived from the instance's vCPU count or name.

gcp.gcp\_instance\_type

The machine type of the Compute Engine VM \(e.g., n1-standard-32\).

gcp.operating\_system

Operating system, extracted from the SKU description. Best effort, may not apply to all services.

Database

gcp.db\_engine

Database engine, extracted from the SKU description for database services.

Kubernetes

GKE Cluster Name

gcp.gke\_cluster\_name

The name of the GKE cluster, extracted from a prioritized list of common resource labels.

GKE Namespace

gcp.gke\_namespace

The name of the GKE namespace. Translates special Google-provided values into human-readable categories.

Pricing

Effective Price

gcp.gcp\_price\_effective\_price

The effective price per pricing unit, after applying discounts.

Pricing Tier Start Amount

gcp.pricing\_tier\_start\_amount

The usage tier at which this price becomes effective.

gcp.pricing\_unit

The unit of measure for the price \(e.g., 'gibibyte month'\).

Pricing Unit Quantity

gcp.pricing\_unit\_quantity

The number of units that the price is based on.

Resource

Global Resource Name

gcp.globalResourceName

The globally unique, persistent name of the resource.

Resource Name

gcp.resourceName

The user-provided name of the resource.

SKU

SKU Description

gcp.gcp\_sku\_description

A human-readable description of the Stock Keeping Unit \(SKU\).

SKU ID

gcp.gcp\_sku\_id

The unique identifier for the Stock Keeping Unit \(SKU\).
Product

gcp.gcp\_product

The Google Cloud service that generated the cost, such as Compute Engine or BigQuery.

### UsageDirect link to heading(usage-1)

**Usage**
Usage Amount

gcp.gcp\_usage\_amount\_in\_pricing\_units

The quantity of usage converted to the standard pricing unit.
Usage Pricing Unit

gcp.gcp\_usage\_pricing\_unit

The standard unit used for pricing this usage \(e.g., 'gibibyte month'\).
Usage Unit

gcp.gcp\_usage\_unit

The unit in which usage is measured \(e.g., 'gibibyte'\).

### AccountDirect link to heading(account-3)

**Account**

Field

Unique identifier for the billing account.

Human-readable name of the billing account.

Sub-Account ID

Identifier for a sub-account or cloud project under the billing account.

Sub-Account Name

Name of the sub-account or cloud project.

### Account and billingDirect link to heading(billing)

**Billing**

**Dimensions**

Billing Currency

Currency in which the bill is presented and paid.

Billing Source

Cloud provider that generated the cost record \(AWS, Azure, GCP, or Cluster\).

Consumed Unit

Unit of measure for the usage quantity \(e.g., hours, GiB, requests\).

**Measures**

Measure

Consumed Quantity \(Hours\)

Total resource usage measured in hours.

Contracted Unit Price

Unit price agreed under a commitment \(Reserved Instances, Savings Plans, etc.\).

Total Billed Cost

Cost actually billed on the invoice \(post-discount\).

Total Consumed Quantity

Aggregate usage across all line items, expressed in the Consumed Unit.

Total Contracted Cost

Cost associated with reserved or committed usage.

Total Effective Cost

Net cost after discounts, credits, and amortization.

Total List Cost

Public list-price cost before any discounts or credits.

### Capacity reservationDirect link to heading(capacity-reservation)

**Capacity Reservation**

Capacity Reservation ID

Unique identifier for the capacity reservation.

Capacity Reservation Status

Current status of the capacity reservation \(e.g., active, expired\).

### ChargeDirect link to heading(charge)

**Charge**

Charge Category

Classification of the charge \(e.g., Usage, Tax, Credit\).

Charge Class

Further classification of the charge type.

Charge Description

Detailed description of what the charge represents.

Charge Frequency

How often the charge is applied \(e.g., one-time, recurring\).

Invoice Issuer

Entity that issued the invoice containing this charge.

Provider

Service provider responsible for the charge.

Publisher

Entity that published the service or product.

### Charge originationDirect link to heading(charge-origination)

**Charge Origination**

Unique identifier for the invoice associated with the charge.

### ClusterDirect link to heading(cluster)

**Cluster**

Application Name

Name of the application running in the cluster.

Cluster Entity Selection

Type of entity selected for analysis.

Cluster Name

Name of the Kubernetes or ECS cluster.

Cluster Type

Type of cluster \(e.g., Kubernetes, ECS\).

ECS service name

Name of the ECS service if applicable.

Environment Name

Environment where the cluster is deployed \(e.g., Production, Staging\).

Instance Type filter \[Node\]

Whether instance type filtering is applied at the node level.

Instance Type filter \[Pod\]

Whether instance type filtering is applied at the pod level.

Namespace

Kubernetes namespace.

Workload Name

Name of the workload running in the cluster.

EfficiencyScore

Score indicating the resource utilization efficiency.

Idle Cost

Cost of resources that are provisioned but not utilized.

Network Cost

Cost associated with network traffic.

System Cost

Cost of system components and overhead.

Unallocated Cost

Cost that cannot be attributed to specific workloads.

Utilised Cost

Cost of resources that are actively utilized.

### Commitment discountDirect link to heading(commitment-discount)

**Commitment Discount**

Commitment Discount Category

Category of the commitment discount \(e.g., Reserved Instance, Savings Plan\).

Commitment Discount ID

Unique identifier for the commitment discount.

Commitment Discount Name

Name of the commitment discount.

Commitment Discount Type

Type of commitment discount \(e.g., RI, SP, CUD\).

### External dataDirect link to heading(external-data)

**External Data**

Category of the charge \(e.g., Usage, Tax\).

Cloud Provider Entity Name

Name of the cloud provider entity.

Consumed Quantity

Amount of resource consumed.

Provider Name

Name of the service provider.

Unique identifier for the resource.

Stock keeping unit identifier.

### LocationDirect link to heading(location-3)

**Location**

Specific availability zone where the resource is deployed.

Region ID

Identifier for the geographic region.

Region Name

Name of the geographic region.

### Cost and pricingDirect link to heading(pricing-2)

**Pricing**

Pricing Category

Category of pricing \(e.g., On-Demand, Reserved\).

Pricing Quantity

Quantity used for pricing calculations.

Unit of measure for pricing \(e.g., GB-month, hour\).

### ResourceDirect link to heading(resource-1)

**Resource**

Name of the resource.

Type of the resource \(e.g., VM, Storage, Database\).

### ServiceDirect link to heading(service-1)

**Service**

Service Category

High-level category of the service \(e.g., Compute, Storage, Database\).

Name of the service \(e.g., EC2, S3, RDS\).

Service Subcategory

Subcategory of the service for more specific classification.

### SKUDirect link to heading(sku)

**SKU**

Unique identifier for the stock keeping unit.

SKU Meter

Metering information for the SKU.

SKU Price ID

Identifier for the price of the SKU.

### TimeframeDirect link to heading(timeframe)

**Timeframe**

End date of the billing period.

Specific date for the cost data.

Month number for the cost data.

Name of the month for the cost data.

Quarter of the year for the cost data.

Specific time for the cost data.

Week number for the cost data.

Year for the cost data.

### Charge periodDirect link to heading(charge-period)

**Charge Period**

Charge Period End Date

End date of the charge period.

Start date of the billing period.

Specific date for the charge data.

Month number for the charge data.

Name of the month for the charge data.

Quarter of the year for the charge data.

Specific time for the charge data.

Week number for the charge data.

Year for the charge data.