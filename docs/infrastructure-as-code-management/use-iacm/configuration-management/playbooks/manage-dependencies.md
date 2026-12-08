---
title: "manage-dependencies"
path: /infrastructure-as-code-management/use-iacm/configuration-management/playbooks/manage-dependencies.md
depth: 4
in_degree: 1
out_degree: 6
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Before you begin, make sure the following are in place:
- **Harness IaCM pipeline configured:** You need an existing pipeline with the `IACMAnsiblePlugin` step. Go to [Get started with Ansible](../../../../infrastructure-as-code-management/use-iacm/configuration-management/get-started.md) to configure your first Ansible pipeline.
- **Playbook repository with Git connector:** Your playbooks must be stored in a Git repository with a configured Harness connector. Go to [Connect to a code repository](../../../../harness-platform/use-harness-platform/connectors/code-repositories/connect-to-code-repo.md) to set up a Git connector.
- **Understanding of Python package names:** You should know which Python packages your playbooks require. Go to [PyPI](https://pypi.org/) to search for Python packages.
- **Container registry access \(for pre-built images only\):** If building custom images, you need push access to a container registry. Go to [Connect to an artifact registry](../../../../harness-platform/use-harness-platform/connectors/artifact-repositories/connect-to-harness-container-image-registry-using-docker-connector.md) to configure a Harness connector.
- **Docker installed locally \(for pre-built images only\):** If you want to test your custom image locally before using it in Harness, install Docker. Go to [Get Docker](https://docs.docker.com/get-docker/) to install Docker Desktop or Docker Engine.
* * *

## Choose a dependency strategyDirect link to heading(choose-a-dependency-strategy)

[Runtime Installation for Ansible](../../../../infrastructure-as-code-management/use-iacm/configuration-management/playbooks/manage-dependencies/runtime-installation.md)

Install Python packages at the start of each pipeline run using a `requirements.txt` file. Best for prototyping and frequently changing dependencies.

[Pre-built Images for Ansible](../../../../infrastructure-as-code-management/use-iacm/configuration-management/playbooks/manage-dependencies/pre-built-images.md)

Pre-install dependencies in a Docker image for faster execution. Best for production workloads and when you need system packages or Ansible collections.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

ModuleNotFoundError: No module named 'package\_name' in Harness IaCM Ansible pipeline

Verify the package is installed. For runtime installation, check that ANSIBLE\_REQUIREMENTS variable points to the correct file. For custom images, run: `docker run --rm your-image:tag python3.11 -c "import package_name; print(package_name.__version__)"`

pip install fails with permission denied when building custom Ansible image

Make sure you switch to USER harness before running pip install, and use the --user flag: RUN pip install --user package-name

Custom Ansible image not being pulled in Harness IaCM pipeline

Verify your connectorRef in the pipeline YAML matches a configured Docker connector with access to your registry, and confirm the image name and tag are correct.

Ansible playbook works locally but fails in Harness IaCM with missing Python package

For runtime installation, confirm the ANSIBLE\_REQUIREMENTS variable is set. For custom images, confirm the pipeline step references your custom image in the image field. Check the pipeline logs to see which image was actually pulled.

ANSIBLE\_REQUIREMENTS variable set but packages not installing in Harness IaCM pipeline

Verify the requirements.txt file exists at the path specified in the variable, relative to the repository root. Check the Debug file system section in the pipeline logs to confirm the file was cloned to the expected path.
* * *

## Next stepsDirect link to heading(next-steps)

You now understand how to provide dependencies to Ansible playbooks in Harness IaCM. You can install packages at runtime using requirements.txt for flexibility, or pre-install them in a custom image for faster execution.
- Go to [Example Ansible use cases](../../../../infrastructure-as-code-management/use-iacm/configuration-management/example-use-cases.md) to apply these patterns to web fleets, rolling patches, and multi-environment configurations.
- Go to [Managing large outputs](../../../../infrastructure-as-code-management/use-iacm/configuration-management/managing-large-outputs.md) to handle verbose Ansible output.
- Go to [Variable files](../../../../infrastructure-as-code-management/use-iacm/configuration-management/variable-files.md) to organize configuration by environment, host group, or role.

| [Previous Authenticate Private Ansible Galaxy Content](../../../../infrastructure-as-code-management/use-iacm/configuration-management/playbooks/authenticate-private-collections.md) | [Next Runtime Installation for Ansible](../../../../infrastructure-as-code-management/use-iacm/configuration-management/playbooks/manage-dependencies/runtime-installation.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Many Ansible playbooks require dependencies beyond what the default Harness Ansible image provides. Python packages like `tabulate`, `netaddr`, and `jmespath` are common needs, but you may also need system tools \(`sshpass`, `rsync`, `jq`\), Ansible collections, or custom roles. You can provide these dependencies in two ways: install them at runtime using a `requirements.txt` file, or pre-build a custom Docker image with everything pre-installed.

Choose **runtime installation** for quick prototyping and frequently changing Python packages. Choose **pre-built images** for production workloads requiring faster execution, strict reproducibility, or non-Python dependencies like system packages and Ansible collections.