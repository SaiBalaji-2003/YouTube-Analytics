
import argparse
from google.cloud import bigquery

def main(args):
    client = bigquery.Client()
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV, skip_leading_rows=1, autodetect=True,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE
    )
    with open(args.csv, "rb") as f:
        job = client.load_table_from_file(f, args.table, job_config=job_config)
    job.result()
    print(f"Loaded {args.csv} into {args.table}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--table", required=True, help="project.dataset.table")
    p.add_argument("--csv", required=True)
    main(p.parse_args())
