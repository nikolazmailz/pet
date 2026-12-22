-- Read-only with respect to permanent tables: export exactly 100 requests
-- and all their delegations to local CSV files. Existing output files
-- with these names will be overwritten. Use absolute local paths.
-- Run against a fully loaded staging dataset (at least 100 requests).
-- Then load the exported CSVs into EMPTY staging tables in a test database.

\set ON_ERROR_STOP on
\timing on
\set migration_schema 'REPLACE_WITH_SERVICE_SCHEMA'

BEGIN ISOLATION LEVEL REPEATABLE READ;

SET LOCAL search_path TO :"migration_schema";

CREATE TEMP TABLE benchmark_request_sample ON COMMIT DROP AS
SELECT mandt, request_id, endda, begda, description,
       pernr, stat_id, cr_date, cr_time
FROM request_ext_tmp
WHERE request_id IS NOT NULL AND btrim(request_id) <> ''
ORDER BY request_id
LIMIT 100;

DO $$
BEGIN
    IF (SELECT count(*) FROM benchmark_request_sample) <> 100 THEN
        RAISE EXCEPTION 'Benchmark sample requires 100 requests';
    END IF;
    IF (SELECT count(DISTINCT request_id) FROM benchmark_request_sample) <> 100 THEN
        RAISE EXCEPTION 'Benchmark sample contains duplicate request IDs';
    END IF;
END $$;

SELECT count(*) AS sample_requests FROM benchmark_request_sample;

SELECT count(*) AS sample_delegations
FROM delegation_ext_tmp d
WHERE EXISTS (
    SELECT 1 FROM benchmark_request_sample r
    WHERE r.request_id = d.request_id
);

\copy (SELECT mandt, request_id, endda, begda, description, pernr, stat_id, cr_date, cr_time FROM benchmark_request_sample ORDER BY request_id) TO 'C:/migration/data/benchmark_requests.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8')
\copy (SELECT d.mandt, d.request_id, d.deleg_id, d.pernr, d.service_id, d.dep_id, d.dep_head, d.dep_hat, d.perm_id, d.type_dep, d.subsc_notif FROM delegation_ext_tmp d WHERE EXISTS (SELECT 1 FROM benchmark_request_sample r WHERE r.request_id = d.request_id) ORDER BY d.request_id, d.deleg_id) TO 'C:/migration/data/benchmark_delegations.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8')

COMMIT;
