# Reframe benchmarks visualisation

An attempt at visualising the json reports from reframe in a dashboard for data exploration.

## Running the app

Set the AWS secret and access key environment variable required to access the S3 bucket.
Then run

```bash
cd basic-app
shiny run --reload app.py
```

## Adding data

Add data to the s3 bucket

```bash
python data.py --upload report.json
```

The above command will create a `<datetime>/report.json` file in the bucket, which can be accessed by the shiny app.
