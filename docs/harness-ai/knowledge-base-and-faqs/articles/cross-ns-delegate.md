---
title: "cross-ns-delegate"
path: /harness-ai/knowledge-base-and-faqs/articles/cross-ns-delegate.md
depth: 3
in_degree: 3
out_degree: 2
images_b64: 0
---
### Install delegateDirect link to heading(install-delegate)

into your kubernetes cluster using helm.

The service account created via the delegate helm chart has the same as the delegate.

### Create RoleDirect link to heading(create-role)

Create a Role in the target namespace with the necessary permissions launch container based steps:

```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
 name: harness-container-steps
 namespace: target
rules:
 - apiGroups: [""]
  resources: ["pods", "secrets"]
  verbs: ["get", "list", "watch", "create", "update", "delete"]
 - apiGroups: [""]
  resources: ["events"]
  verbs: ["list", "watch"]
```
### Create RoleBindingDirect link to heading(create-rolebinding)

Create a RoleBinding object in the target namespace to bind the Role to the delegate service account:

### ConclusionDirect link to heading(conclusion)

Now the delegate service account has access to create pods for Harness CI/IacM/Container Steps in the target namespace.

| [Previous CI Cloud Windows VM image updates for eMudhra](../../../harness-ai/knowledge-base-and-faqs/articles/ci-cloud-windows-vm-image-updates-for-emudhra.md) | [Next Docker 29 Compatibility Notice](../../../harness-ai/knowledge-base-and-faqs/articles/docker-29-version-compatibility.md) |

Last updated 1 month ago

Was this helpful?
```
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
 name: harness-container-steps
 namespace: target
subjects:
 - kind: ServiceAccount
  name: <delegate service account name>
  namespace: <delegate namespace>
roleRef:
 kind: Role
 name: harness-container-steps
 apiGroup: rbac.authorization.k8s.io
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.