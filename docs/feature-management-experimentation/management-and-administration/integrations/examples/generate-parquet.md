---
title: "converts dictionary type into proper structure that when saved to parquet will be interpreted as MapType"
path: /feature-management-experimentation/management-and-administration/integrations/examples/generate-parquet.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
# converts dictionary type into proper structure that when saved to parquet will be interpreted as MapType
def dict2keyvalue(dict):
keyvalues = []
for key in dict.keys():
keyvalues.append([("key", key), ("value", str(dict[key]))])
return keyvalues

properties_type = pa.map_(
pa.string(),
pa.string(),
)

schema = pa.schema(
[ pa.field("environmentId", pa.string()),
pa.field("trafficTypeId", pa.string()),
pa.field("eventTypeId", pa.string()),
pa.field("key", pa.string()),
pa.field("timestamp", pa.int64()),
pa.field("value", pa.float64()),
pa.field("properties", properties_type),
]
)

with open(input_file) as f:
js = ndjson.load(f)
data = pd.DataFrame(js)
data["properties"] = data["properties"].apply(lambda x: dict2keyvalue(x))
data = pa.Table.from_pandas(data, schema)

# Save to parquet file
pq.write_table(data, output_file)
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the following Python script to convert an NDJson file containing events into a Parquet file for use with the Amazon S3 integration with Harness FME.

## Before you beginDirect link to heading(before-you-begin)

The following environments:
- Python 3.7
- Pandas 1.2.2
- Pyarrow 3.0.0
- ndjson 0.3.1

## Prepare your event fileDirect link to heading(prepare-your-event-file)

The NDJSON file must contain a valid structure for Harness FME events.

For example:

```
{
"environmentId": "029bd160-7e36-11e8-9a1c-0acd31e5aef0",
"trafficTypeId": "e6910420-5c85-11e9-bbc9-12a5cc2af8fe",
"eventTypeId": "agus_event",
"key": "gDxEVkUsd3",
"timestamp": 1625088419634,
"value": 86.5588664346,
"properties": {
"age": "51",
"country": "argentina",
"tier": "basic"
}
}
```
1. Replace the file names and paths in the `input_file` and `output_file` variables in the script.
2. Replace the values for:
  - `key` \(Customer key\)
  - `value` \(Event value\)
  - Property names and values under `properties`
3. Make sure the timestamp field uses Epoch time in milliseconds.
4. To add more events, repeat the append line: `df = df.append(...)`.
5. The resulting Parquet file can be copied to the Amazon S3 bucket used for Harness FME event ingestion.

## Run the Python scriptDirect link to heading(run-the-python-script)

| [Previous Examples](../../../../feature-management-experimentation/management-and-administration/integrations/examples.md) | [Next Generating Parquet Files From NDJson Files](../../../../feature-management-experimentation/management-and-administration/integrations/examples/convert-ndjson.md) |

Last updated 1 month ago

Was this helpful?
```
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import ndjson

##################################
input_file = "sample_ndjson.json"
output_file = "event21.parquet"