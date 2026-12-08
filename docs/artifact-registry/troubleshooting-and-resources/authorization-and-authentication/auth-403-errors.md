---
title: "auth-403-errors"
path: /artifact-registry/troubleshooting-and-resources/authorization-and-authentication/auth-403-errors.md
depth: 3
in_degree: 1
out_degree: 4
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- [401 authorization errors](../../../artifact-registry/troubleshooting-and-resources/authorization-and-authentication/auth-401-errors.md)
- [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md)
- [Artifact Registry security](../../../artifact-registry/use-artifact-registry/platform-integrations/security-integrations/ar-security.md)

[Previous Issues Pulling Images](../../../artifact-registry/troubleshooting-and-resources/authorization-and-authentication/auth-401-errors.md)

Last updated 11 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document helps you troubleshoot 403 errors encountered during pipeline execution.

### 403 Errors in pipeline executionDirect link to heading(understanding-403-errors-in-pipeline-execution)

403 errors typically indicate a permissions or access-related issue in your pipeline setup. They may arise due to configuration changes or mismatched access credentials. Go to [role-based access control \(RBAC\)](../../../harness-platform/use-harness-platform/platform-access-control.md) to find out how to manage pipeline permissions.

**ACCOUNT LEVEL ACCESS**

Check if any recent changes to account-level flags or permissions may have impacted the pipeline.

Go to the [permission reference](../../../harness-platform/use-harness-platform/platform-access-control/permissions-reference.md) to review the specific permissions required for your pipeline execution.

### Push to an existing file returns 403Direct link to heading(push-to-an-existing-file-returns-403)

A push that replaces a file already stored at that path returns HTTP 403 when the caller has the **Upload** permission and not the **Overwrite Artifact** permission:

```
{
 "message": "Not enough permissions to overwrite file a/b/c/readme.md (needs artifact:overwrite permission)."
}
```
Grant **Overwrite Artifact** on the role bound to the pipeline identity, or publish to a new path. **Delete Artifact** does not allow the replacement. A push to a path that does not exist yet needs **Upload** only. Go to to grant the permission.