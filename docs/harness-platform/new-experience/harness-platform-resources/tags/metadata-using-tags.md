---
title: "metadata-using-tags"
path: /harness-platform/new-experience/harness-platform-resources/tags/metadata-using-tags.md
depth: 4
in_degree: 1
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- Go to [Onboarding guide](../../../../harness-platform/new-to-harness-platform/get-started.md).
- Go to [Tags reference](../../../../harness-platform/new-experience/harness-platform-resources/tags/overview.md).

### Review: Tag guidelinesDirect link to heading(review-tag-guidelines)

Harness tags function like the tags on common cloud providers' platforms. They are arbitrary key-value pairs that you can apply to Harness applications and application components. As metadata, they enable you to organize, search, and filter Harness entities.

Using tags, you can overlay your organization’s structure onto Harness resources. Here are some sample use cases:
- Categorizing applications and components by team.
- Marking applications and components for reuse, preservation, or deletion.
- Allocating costs.

Some examples of tag keys, with representative values, are:
- `org: engineering`
- `owner: jenny`
- `validUntil: 1557444441`
- `do-not-delete`

The final tag example above is a key with no value. If assigned to a component, such a tag with no value simply acts like a flag.

#### Tag format restrictionsDirect link to heading(tag-format-restrictions)
- Tag names and values are restricted to the following format:
`^[/A-Za-z0-9 _-]+`
- Harness variable expressions cannot be used in tags.

#### Tag general restrictionsDirect link to heading(tag-general-restrictions)

**Tags** in Harness have these general restrictions:
- A Harness account can maintain a maximum of 500 tag names.
- Each application, or application component, can have a maximum of 50 tags applied.
- Each instance of a tag key can have only one value when applied to an application or component.
- The Tag-name prefix `harness.io/` is reserved for future use by Harness.

**Tag names** \(keys\) have the following restrictions:
- Length: 1 to 128 characters.
- Allowed characters: letters, numbers, spaces, `_,-,/`.
- Names: Must be unique across your Harness account.
- Names are case-sensitive.
- Names must not begin with the characters `_, -` or spaces.
- System tags will have the tag-name prefix `system/`.

**Tag values**, when applied to applications or components, have the following restrictions:
- Length: 0 to 256 characters. \(Entering a value is optional—unless the tag key imposes , in which case one of those values is required.\)
- Allowed characters: letters, numbers, spaces, `_,-,/`.
- Values are case-sensitive.
- Must not begin with the characters `_, -` or spaces.

### Review: Tag scopeDirect link to heading(review-tag-scope)

You can add tags to Harness applications and the following application components:
- Service
- Environment
- Workflow
- Pipeline
- Infrastructure Provisioner

### Step 1: Assign required permissionsDirect link to heading(step-1-assign-required-permissions)

Your options for interacting with tags depend on your Harness [User group permissions](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-user-groups.md), as follows:
- All users can view tags \(and values\) that have been applied to applications and their components.
- Users' [Application permissions](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/permissions-reference.md) determine their ability to apply, update, and remove tags on specific applications and application components.
- Users who have the [Account permission:](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/permissions-reference.md) **Manage Tags** can create tag keys, impose Allowed Values on keys, and edit and delete keys.

#### Applying tagsDirect link to heading(applying-tags)

Users who have appropriate [Application-level permissions](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/permissions-reference.md) can add and modify tags on the Harness Application components listed above under .

### Step 2: Add tagsDirect link to heading(step-2-add-tags)

To add a tag to an application or application component, do the following:
1. In Harness, go the application or component to display its Overview card: **Application Overview**, **Environment Overview**, **Workflow Overview**, **Services** etc.
2. In **Configuration**, select the **Tags** pencil icon.
3. In the field, type a tag name, and then press enter.
4. Select **Save** to add your tag.
Each applied tag's key and value will now appear on the application's or component's **Overview** card:

### Option 2: Remove tagsDirect link to heading(option-2-remove-tags)

You can remove tags from the same applications and components where you have Application permissions to add \(attach\) tags. Click the tag's **X** box, and then save the configuration.

There is no automatic undo. To restore a removed tag, you must manually re-enter it.

### Next StepsDirect link to heading(next-steps)
- [Apply filters using tags](../../../../harness-platform/new-experience/harness-platform-resources/tags/apply-filters-using-tags.md)

| [Previous Tags](../../../../harness-platform/new-experience/harness-platform-resources/tags.md) | [Next Apply filters using tags](../../../../harness-platform/new-experience/harness-platform-resources/tags/apply-filters-using-tags.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness enables you to provide metadata for organizing, searching, and filtering components. You add your metadata using Harness tags. This topic explains how to create tags, including guidelines and restrictions.