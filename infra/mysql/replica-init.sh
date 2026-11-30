#!/bin/bash
set -euo pipefail

if (( ${#MYSQL_REPLICATION_PASSWORD} > 32 )); then
  printf '%s\n' "MYSQL_REPLICATION_PASSWORD must be at most 32 characters." >&2
  exit 1
fi

mysql \
  --protocol=socket \
  --user=root \
  --password="${MYSQL_ROOT_PASSWORD}" <<SQL
SET GLOBAL super_read_only=OFF;
CHANGE REPLICATION SOURCE TO
  SOURCE_HOST='principal',
  SOURCE_PORT=3306,
  SOURCE_USER='${MYSQL_REPLICATION_USER}',
  SOURCE_PASSWORD='${MYSQL_REPLICATION_PASSWORD}',
  SOURCE_AUTO_POSITION=1,
  GET_SOURCE_PUBLIC_KEY=1;
START REPLICA;
SET PERSIST super_read_only=ON;
SQL
