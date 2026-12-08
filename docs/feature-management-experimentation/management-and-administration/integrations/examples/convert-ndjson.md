---
title: "convert-ndjson"
path: /feature-management-experimentation/management-and-administration/integrations/examples/convert-ndjson.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

The following environments:
- Python 3.7
- Pandas 1.2.2
- Pyarrow 3.0.0
- ndjson 0.3.1

## Prepare your event fileDirect link to heading(prepare-your-event-file)

Complete the following steps to prepare your event file:
1. Ensure your NDJSON file follows the correct Harness FME event structure.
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
2. Update the file paths in the `input_file` and `output_file` variables.
3. The script assumes that all values in the properties object are strings.

## Run the Python scriptDirect link to heading(run-the-python-script)

| [Previous Generating Parquet Files](../../../../feature-management-experimentation/management-and-administration/integrations/examples/generate-parquet.md) | [Next FullStory](../../../../feature-management-experimentation/management-and-administration/integrations/fullstory.md) |

Last updated 25 days ago

Was this helpful?
```
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import ndjson

##################################
input_file = "sample_ndjson.json"
output_file = "event21.parquet"
##################################

def dict2keyvalue(dict):
  keyvalues = []
  for key in dict.keys():
    keyvalues.append([("key", key), ("value", str(dict[key]))])
  return keyvalues

properties_type = pa.map_(
  pa.string(),
  pa.string(),
)

schema = pa.schema([
  pa.field("environmentId", pa.string()),
  pa.field("trafficTypeId", pa.string()),
  pa.field("eventTypeId", pa.string()),
  pa.field("key", pa.string()),
  pa.field("timestamp", pa.int64()),
  pa.field("value", pa.float64()),
  pa.field("properties", properties_type),
])

with open(input_file) as f:
  js = ndjson.load(f)
data = pd.DataFrame(js)
data["properties"] = data["properties"].apply(lambda x: dict2keyvalue(x))
data = pa.Table.from_pandas(data, schema)

pq.write_table(data, output_file)
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the following Python script to convert an NDJSON file containing events into a Parquet file for use with the Amazon S3 integration with Harness FME.