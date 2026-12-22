-- Run via DBeaver: Tools -> Execute script (local PostgreSQL psql).
-- Specify the real schema and absolute LOCAL file paths.
-- Each \copy command must be on a single line.
-- The two input layouts are documented in SRHR-2555.
-- The request delimiter/header were verified against zxss_0685_req.csv.
-- Check the real delegation CSV header, separator, and filename before execution.
-- Import is append-only; do NOT rerun without deciding how to handle duplicates.
-- For a requests-only smoke test, comment out the delegation command.

\set ON_ERROR_STOP on
\timing on
\set migration_schema 'REPLACE_WITH_SERVICE_SCHEMA'

BEGIN;

SET LOCAL search_path TO :"migration_schema";

\copy request_ext_tmp (mandt, request_id, endda, begda, description, pernr, stat_id, cr_date, cr_time) FROM 'C:/migration/data/zxss_0685_req.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8')
\copy delegation_ext_tmp (mandt, request_id, deleg_id, pernr, service_id, dep_id, dep_head, dep_hat, perm_id, type_dep, subsc_notif) FROM 'C:/migration/data/REPLACE_WITH_DELEGATIONS_FILE.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8')

COMMIT;

SELECT count(*) AS request_count FROM :"migration_schema".request_ext_tmp;
SELECT count(*) AS delegation_count FROM :"migration_schema".delegation_ext_tmp;
