---
title: "grype-setup-in-airgapped"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/grype/grype-setup-in-airgapped.md
depth: 7
in_degree: 3
out_degree: 3
images_b64: 1
---
### Before you beginDirect link to heading(before-you-begin)

To run Grype scans in an air-gapped environment, you need do the following:
1. Set up a private registry or local file server in your air-gapped environment. You need for your Harness pipelines to access your local container images, Grype databases, support files, and other artifacts. You need a local web server so that the Grype step can request local artifacts via HTTP and HTTPS.

Documentation about setting up a private registry is outside the scope of this topic. For more information, go to the documentation for the artifact tool you want to use. One popular tool for air-gapped environments is JFrog Artifactory; [this blog post](https://jfrog.com/blog/using-artifactory-with-an-air-gap/) provides a comprehensive overview.
1. Load local copies of your Harness container images to your private registry. For more information, go to [Configure your pipeline to use STO images from private registry](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).
2. Install Grype and set it up to run in your air-gapped environment. For more information, go to the following sections in the Grype documentation:
  - [Installation](https://github.com/anchore/grype#installation)
  - [Offline and air-gapped environments](https://github.com/anchore/grype#offline-and-air-gapped-environments)

### Initial setupDirect link to heading(initial-setup)

Anchore maintains a Grype database of known vulnerabilities and updates it regularly. The Grype scanner uses this database to detect issues when it scans a target. By default, the scanner downloads the latest database from a public URL when it runs a scan. If the local database is stale, the scan fails.

The Grype container image provided by Harness includes the latest database at the time the image was built. As part of the initial setup, you will configure Grype to use the local database and override \(temporarily\) the default stale-database check.

To to verify that Grype runs as intended in your air-gapped environment, do the following:
1. Add a CI Build or Security stage to your Harness pipeline.
2. Set up a [Grype step](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/grype/grype-scanner-reference.md) in the stage.
3. Add the following settings to the Grype step:
  1. `GRYPE_DB_AUTO_UPDATE` = `FALSE` Disables downloading a new database.
  2. `GRYPE_DB_VALIDATE_AGE` = `FALSE` Disables the staleness check for the database.
![][img-1]
4. Run the pipeline and verify that the local Grype scanner runs correctly.

### Production setupDirect link to heading(production-setup)

To run Grype in a production environment, you need to set up a mechanism to transfer the latest Grype database to your local registry.

The following steps outline the basic workflow:
1. Add a copy of the latest Grype database to your local registry:
  1. Download a JSON of the latest databases from this URL:
Each database entry in the JSON includes the build date/time, version number, URL, and checksum.
  2. Download the latest database and upload it to your local registry.
  3. Set up a copy of `listing.json` in your local registry. This file specifies the local Grype databases available for running scans.
   1. Download a copy of the [`listing.json`](https://github.com/anchore/grype/blob/main/grype/db/test-fixtures/listing.json) file from the Grype repository.
   2. Edit the local file so that it has one entry with the `"built"`, `"version"`, `"url"`, and `"checksum"` values for the database you just uploaded.
Here's an example of a local `listing.json`. Note that the `url` now points to a local registry \(Artifactory in this example\), not the remote URL that you'd use in an online environment.
   3. Upload the updated `listing.json` to your local registry.
For more information about Grype databases, go to [Grype's databases](https://github.com/anchore/grype#grypes-database) in the Grype documentation.
  4. Add this setting to the Grype step in your Harness pipeline:
   - `GRYPE_DB_UPDATE_URL` The URL to the `listing.json` in your local registry. For example, `https://artifactory.myorg.internal/artifactory/example-repo-local/grype/listing.json`
  5. Run the pipeline again and verify that the Grype step runs as intended.
2. Before your Grype step is production-ready, you need to configure the Grype scanner to check the database build time and fail the scan if the database is stale. To enable the staleness check, set the following settings in the Grype step as follows:
  1. `GRYPE_DB_VALIDATE_AGE` Change this from `FALSE` to `TRUE` to enable the staleness check for the database. \(You added this setting as part of the .\)
  2. `GRYPE_DB_MAX_ALLOWED_BUILT_AGE` The maximum allowable age of a database before it is considered stale and the Grype scan fails. Specify the age using [golang's time duration syntax](https://pkg.go.dev/time#ParseDuration). Valid examples include `24h` \(one day\) and `120h` \(five days\).

### Update the database \(ongoing\)Direct link to heading(update-the-database-ongoing)

When you run Grype in an air-gapped environment, you must update the database regularly to ensure that your scans check for the latest vulnerabilities.

To update your system to use the latest database:
1. Add a copy of the latest Grype database to your local registry:
  1. Download a JSON of the latest databases from this URL:
  2. Download the latest archive and transfer it to your local registry.
2. Update the `listing.json` file in your local registry: add a new entry with the `"built"`, `"version"`, `"url"`, and `"checksum"` values for the database you just added. Make sure you update the `"url"` to point to your local registry.

| [Previous Grype step configuration](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/grype/grype-scanner-reference.md) | [Next HCL AppScan step configuration](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/hql-appscan-scanner-reference.md) |

Last updated 1 month ago

Was this helpful?
```
https://toolbox-data.anchore.io/grype/databases/listing.json
```
```
{
"available": {
  "1": [
   {
   "built": "2023-09-24T01:25:55Z",
   "checksum": "sha256:a676908681232596b549934651e65109b11dce1c6a86c034a32110653fd95e71",
   "url": "https://artifactory.myorg.internal/artifactory/example-repo-local/grype/vulnerability-db_v1_2023-09-24T01:25:55Z_c1e349e7e8023eb909f4.tar.gz",
   "version": 1
   }
   ]
  }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes how to set up Grype in an air-gapped environment. It is provided as a supplement to [Offline and air-gapped environments](https://github.com/anchore/grype#offline-and-air-gapped-environments) in the Grype documentation.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
