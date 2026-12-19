#!/bin/sh
# Download the Census Bureau's Business Formation Statistics monthly file into archive/raw/ (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" \
  -o archive/raw/bfs_monthly.csv https://www.census.gov/econ/bfs/csv/bfs_monthly.csv
