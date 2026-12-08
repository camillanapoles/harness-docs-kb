---
title: "about-policies"
path: /sast-and-sca/prezero/customization/policies/about-policies.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Policy file locationsDirect link to heading(policy-file-locations)

Qwiet AI by Harness policies are located in the Qwiet repository; using Qwiet's CLI, you can:
- View a policy
- Upload a custom policy you've written
- Manage default policies

The namespace information informs the name of the policy. For example, a policy you'd use whenever your application calls the **java.io.ObjectInputStream** class from the Java Standard Library is available in Qwiet's repository as **java.io/ObjectInputStream**.

| [Previous Policies](../../../../sast-and-sca/prezero/customization/policies.md) | [Next Create a custom policy](../../../../sast-and-sca/prezero/customization/policies/custom-policies.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Policies allow you to describe the data and methods in your application and how they relate to each other. This information is helpful to Qwiet AI by Harness because it enhances the code property graph generated, allowing you to generate higher-level conclusions and relevant security findings.

More specifically, Qwiet AI by Harness uses policies to gain insight into:
- How your application communicates with other applications, APIs, services, etc.
- The transformations that exist on your data
- The information flows that should be considered as security violations

Qwiet AI by Harness includes default application policies that define patterns; data flows that match the established patterns typically lead to security violations or data transformations.

The included policies define the most commonly found patterns. You can create custom policies to provide additional knowledge regarding your app and exclude parts of a default policy that don't apply to your app.

You can use custom policies instead of or in conjunction with the Qwiet AI by Harness default policies.