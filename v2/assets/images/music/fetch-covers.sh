#!/bin/sh
# Pulls the six album covers from Unsplash into this folder.
# Run once from your own terminal:   sh assets/images/music/fetch-covers.sh
set -e
cd "$(dirname "$0")"

Q='?w=320&h=320&fit=crop&crop=entropy&q=75&auto=format'
i=1
for id in \
  1511367461989-f85a21fda167 \
  1509114397022-ed747cca3f65 \
  1664111544499-aa9a6c7de16f \
  1500530855697-b586d89ba3ee \
  1520262494112-9fe481d36ec3 \
  1651443039959-582bbea6be6a
do
  curl -fsSL "https://images.unsplash.com/photo-${id}${Q}" -o "cover-${i}.jpg"
  echo "saved cover-${i}.jpg"
  i=$((i + 1))
done
