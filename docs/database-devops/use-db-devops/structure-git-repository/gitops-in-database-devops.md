---
title: "gitops-in-database-devops"
path: /database-devops/use-db-devops/structure-git-repository/gitops-in-database-devops.md
depth: 3
in_degree: 2
out_degree: 4
images_b64: 0
---
### Implementation approachesDirect link to heading(implementation-approaches)

When adopting GitOps for database management, two primary branching strategies are commonly used:
1. **Environment-by-Branch**: Each environment \(for example, dev, staging, prod\) has a dedicated Git branch. Changes are promoted by merging from lower to higher environments. Go to [Environment-by-branch development](../../../database-devops/use-db-devops/structure-git-repository/environment-by-branch.md) to learn how to configure this approach.
2. **Trunk-Based Development**: A single mainline branch \(for example, `main` or `trunk`\) is used, with pipelines or metadata controlling environment-specific behavior. Go to [Trunk-based development](../../../database-devops/use-db-devops/structure-git-repository/trunk-based-development.md) to learn how to configure this approach.

**TIP**

If you are not using a GitOps-based branching approach, Harness recommends adopting **trunk-based development**. It simplifies change management, accelerates delivery, and aligns well with modern CI/CD and database promotion workflows.

### Next stepsDirect link to heading(next-steps)
- Go to [Environment-by-branch development](../../../database-devops/use-db-devops/structure-git-repository/environment-by-branch.md) to set up branch-per-environment promotions.
- Go to [Trunk-based development](../../../database-devops/use-db-devops/structure-git-repository/trunk-based-development.md) to configure a single-branch pipeline strategy.
- Go to [Create a pipeline in Database DevOps](../../../database-devops/use-db-devops/deployment-pipeline-configuration/create-a-pipeline.md) to build your first GitOps-driven database pipeline.

| [Previous Structure Git Repository](../../../database-devops/use-db-devops/structure-git-repository.md) | [Next Trunk-Based Development](../../../database-devops/use-db-devops/structure-git-repository/trunk-based-development.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GitOps is an operational framework that brings DevOps best practices \(version control, collaboration, compliance, and CI/CD\) into the realm of infrastructure and database automation. In the context of Harness Database DevOps, GitOps enables teams to manage schema changes with the same rigor and scalability as application code. You can apply GitOps principles in several impactful ways:
- Store configurations, database schemas, and migration scripts in Git repositories
- Use pull requests and peer reviews to manage and approve changes
- Trigger automated deployments through changes committed to Git

By integrating GitOps into your database lifecycle, you gain traceability, auditability, and reliable deployment workflows across all environments.