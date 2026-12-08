---
title: "manage-signing-keys"
path: /artifact-registry/use-artifact-registry/signing-keys/manage-signing-keys.md
depth: 3
in_degree: 1
out_degree: 3
images_b64: 0
---
## View signing keysDirect link to heading(view-signing-keys)

To view signing keys for your current scope \(account, organization, or project\), navigate to **Registries Settings** > **Signing Keys**.

The table lists the following columns for each key:

Column

Description

**Key Name**

Unique identifier

**Type**

GPG \(Debian\) or RSA \(Alpine and Wolfi\)

**Algorithm**

RSA or Ed25519 \(GPG only\)

**Status**

Active, Inactive, or Revoked

**Expiration**

Expiry date or Never

**Referenced By**

Count of registries using this key

Use the filters above the keys list to narrow results by **Key Type** \(GPG or RSA\) or **Status** \(Active, Inactive, or Revoked\).
* * *

## View key detailsDirect link to heading(view-key-details)

To open key details, select the specific key name. You can also click **Show more actions** \(**⋮**\) next to the key, then select **View Details**.

### Summary tabDirect link to heading(summary-tab)

The Summary tab shows an Overview with the following key properties:
- **Fingerprint \(short\):** Short fingerprint for quick identification
- **Fingerprint \(long\):** Longer fingerprint value
- **Fingerprint \(full\):** Full fingerprint value
- **Key type:** RSA or GPG
- **Source:** How the key was created, such as GENERATED
- **UID:** Unique identifier for the key
- **Expiry:** Expiration date, or Never

The key name and status \(Active, Inactive, or Revoked\) appear in the page header above the tabs.

### Referenced By tabDirect link to heading(referenced-by-tab)

The Referenced By tab lists the registries that use this key. Each row includes the following columns:
- **Name:** Registry name
- **Package Type:** Debian, Alpine, or Wolfi
- **Type:** Registry type, such as Artifact Registry
- **Updated:** Time since the registry was last updated

To detach the key from individual registries, use this view.
* * *

## Change key statusDirect link to heading(change-key-status)

Status controls whether a key signs metadata. To review status definitions and behavior, go to .

To change status, perform the following steps:
1. Navigate to **Registries Settings** > **Signing Keys**.
2. Click **Show more actions** \(**⋮**\) next to the key.
3. Select **Edit**.
4. Select the new **Status** \(Active, Inactive, or Revoked\).
5. Click **Update**.

### Status transitionsDirect link to heading(status-transitions)

The following table lists the status changes that are allowed for each key status:

From Status

Can Change To

Cannot Change To

**Active**
**Inactive**

Active \(if not expired\), Revoked
**Revoked**
Active, Inactive \(terminal\)

### Impact on registriesDirect link to heading(impact-on-registries)

When you change a key status, the change takes effect immediately on every registry that uses the key. The following table lists how each status change affects uploads, metadata, and clients:

Status Change

Upload Behavior

Metadata State

Client Impact

**Active → Inactive**

Uploads continue

Becomes unsigned

Verification warnings

**Active → Revoked**

**Inactive → Active**

Becomes signed

Normal operation

**Inactive → Revoked**

Remains unsigned

Permanent unsigned state

**Revoked is permanent**

Revoked status cannot be reversed. Use Revoked when a key is compromised. For a temporary disable, use Inactive.
* * *

## Detach a keyDirect link to heading(detach-a-key)

Detaching a key removes the signing association without deleting the key. Uploads continue to work; repository metadata is no longer signed.

### From the registry configurationDirect link to heading(from-the-registry-configuration)

To detach a signing key from a registry, perform the following steps:
1. Select the registry in the **Artifact Registry** module.
2. Select the **Configuration** tab.
3. In the **Signing keys** section, select **Edit**.
4. Clear **Signing enabled**.
5. Click **Update**.

### After detachmentDirect link to heading(after-detachment)

Detaching a key has the following effects on the registry:
- New package uploads continue to work.
- Existing packages remain available.
- No new signed metadata is generated.

**Differences between Detach and Inactive**

Detach removes the key from the registry. Inactive keeps the key attached but stops using it for signing. Both leave uploads working with unsigned metadata.
* * *

## Delete a keyDirect link to heading(delete-a-key)

Delete marks the key as deleted. After deletion, the key cannot be used for any operations.

**Requirements:** The key must be detached from all registries first \(**Referenced By** count is 0\).

To delete a signing key, perform the following steps:
1. Navigate to **Registries Settings** > **Signing Keys**.
2. Verify the **Referenced By** count is 0.
3. Click **Show more actions** \(**⋮**\) next to the key.
4. Select **Delete**.
5. Enter the key name to confirm.
6. Select **Confirm**.

**Deletion blocked**

If deletion is blocked, detach the key from all registries first.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Cannot delete a signing key that is still attached to registries

The error `This key is attached to one or more registries and cannot be deleted` indicates that the key is still in use.

To resolve the error, do the following:
1. Open the key details.
2. Select the **Referenced By** tab.
3. Detach the key from all registries.
4. Retry deletion.

Cannot change a signing key status from Inactive to Active

The key has expired. Create a new key, attach it to the affected registries, and update client configurations.

Registries show unsigned metadata after a status change

The key status is Inactive or Revoked.
- **Temporary:** Change the status back to Active.
- **Permanent:** Attach a new Active key.

Cannot detach a signing key from a registry

Verify you have signing key permissions at the relevant scope \(account, organization, or project\) and registry-level configuration permissions. Contact your Account Administrator if you need access.
* * *

## Next stepsDirect link to heading(next-steps)
- [Set up signing keys](../../../artifact-registry/use-artifact-registry/signing-keys/setup-signing.md): Create a key, attach it to a registry, and configure clients.
- [Signing Keys](../../../artifact-registry/use-artifact-registry/signing-keys.md): Review concepts and status definitions.
- : Set up expiration alerts.

| [Previous Set up signing keys](../../../artifact-registry/use-artifact-registry/signing-keys/setup-signing.md) | [Next Artifact Registry CLI](../../../artifact-registry/use-artifact-registry/artifact-registry-cli.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Signing keys enable cryptographic verification of repository metadata for Debian, Alpine, and Wolfi virtual registries in Harness Artifact Registry. Harness signs metadata so package managers can verify the integrity and authenticity of repository contents before installing packages.

Use this guide to view and manage signing keys at the account, organization, or project level. You can change key status, see which registries use each key, and remove keys that are no longer in use.

To review concepts, prerequisites, and status definitions, go to [Signing Keys](../../../artifact-registry/use-artifact-registry/signing-keys.md).