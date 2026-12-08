---
title: "send-events"
path: /feature-management-experimentation/management-and-administration/integrations/guides/send-events.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Verifying Segment Events in FME](../../../../feature-management-experimentation/management-and-administration/integrations/guides/verify-events.md) to confirm that Segment events reach FME.
- Go to [Segment](../../../../feature-management-experimentation/management-and-administration/integrations/segment.md) to set up the Segment integration that these guides build on.

| [Previous Verifying Segment Impressions](../../../../feature-management-experimentation/management-and-administration/integrations/guides/verify-impressions.md) | [Next Targeting Feature Flags Using Segment Personas](../../../../feature-management-experimentation/management-and-administration/integrations/guides/target-feature-flags.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

When you configure Harness FME as a Segment destination, you map Segment identity types \(`userId` and `anonymousId`\) to Harness FME traffic types. This allows Segment events to feed metrics for feature flags when those IDs are passed to `getTreatment`.

To support measuring feature flags for other traffic types, such as `account` or `job`, the Segment integration includes a feature that lets you create Harness FME events of an additional traffic type by adding a special property to the Segment event.

This page presumes you have already configured the Segment integration to define . Typically in such a configuration, you will map the Segment userId to the Harness FME user traffic type and the Segment anonymousId to the traffic type you use for anonymous users.

Now, what do you do if you want to use events from Segment in a metric for a feature flag that is not one of those two traffic types? For instance, consider an auction site that tests a new minimum bid algorithm with a feature flag that randomly assigns one of two algorithms to each auction.

The traffic type in this case is auction, because we are passing the auction id to getTreatment to determine which algorithm should be assigned. To measure the results we need events of auction traffic type where the id in the event is the auction id to which that action applied \(these events might include bid-placed and auction-settled\). How do we pass that information \(traffic type and id\) to Segment's track method?

The Segment integration allows you to pass that information in the properties of a tracked event, with a property named split. The value of that property should be an array of key-value pairs, where they key is the name of the traffic type and the value of the key is the id to be associated with the traffic type. So, a Segment call to register an event for the completion of an auction, where the auction id is "abcd-1234" would be

```
analytics.track("Auction_complete", {closingPrice: 550.00, split: [{auction: "abcd-1234"}]});
```
If the integration was configured to map both userId and anonymousId from Segment to Harness FME traffic types and both identities were known at the time of the track call \(i.e. analytics.identify had been called\), then this event would show up three times in Harness FME: once with traffic type user, once with traffic type anonymous, and once with traffic type auction. For traffic type auction, the id associated with the event would be "abcd-1234".

If for some reason, you had more than one additional traffic type for the event, you would pass each traffic type/id pair as a separate element in the array for the feature flag property, like

```
analytics.track("Auction_complete", {closingPrice: 450.00, split: [{auction: "abcd-1234"}, {partner: "Auc-5678"}]});
```
This form would create two extra events in Harness FME: one with traffic type auction and one with traffic type partner. While the ids associated with the traffic types are shown in the examples as literals, in your code, they most likely would appear as variables holding the appropriate values.