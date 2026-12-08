---
title: "ruby-sdk-example"
path: /feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/ruby-sdk-example.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

This example demonstrates a basic usage of the Ruby SDK integrated with a Rails application and Sidekiq background service to evaluate feature flags asynchronously.

This [example project](https://github.com/sanzmauro/poc-test-split-io/tree/split-with-sidekiq) requires an environment with Ruby 2.7.5.

## SetupDirect link to heading(setup)

Follow the README instructions in the repo for detailed setup steps.

Run Sidekiq:

```bash
bundle exec sidekiq -e ${RACK_ENV:-development} -r ./sidekiq/config/application.rb -C ./sidekiq/config/sidekiq.yml
```
Run the Rails server:

```
rails s
```
## Test the feature flag evaluationDirect link to heading(test-the-feature-flag-evaluation)

Send an HTTP request to the Rails server endpoint:

```
http://localhost/test_global_feature_flag?key=<SOME-VALUE>&split_name=<YOUR-SPLIT-NAME>
```
After sending the request, check the Sidekiq console logs to see the result of the feature flag evaluations.

This example illustrates how to combine the Harness FME Ruby SDK with Rails and Sidekiq to handle feature flag evaluations in a background job, enabling scalable and asynchronous flag checks.

## Next stepsDirect link to heading(next-steps)
- Go to [Ruby SDK](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/server-side-sdks/ruby-sdk.md) to review the Ruby SDK configuration and methods.
- Go to [Implement caching with the Ruby SDK](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/implement-caching-ruby.md) to cache Rails pages without serving stale treatments.

| [Previous Browser SDK Migration Guide](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/browser-sdk-migration.md) | [Next Deploy Node.js SDK in AWS Lambda](../../../../feature-management-experimentation/new-to-fme/sdks-and-customer-deployed-components/examples/nodejs-sdk-aws-lambda.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.