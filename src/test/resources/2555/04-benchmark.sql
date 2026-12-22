-- Run on a DEDICATED TEST database with empty/known target tables.
-- Staging must contain exactly 100 requests and their delegations.
-- 05-migrate-data.sql (not yet supplied) must be placed next to this file.
-- It must be the real production transfer SQL, including its transaction commit.
-- Change migration_schema and set confirm_test_database to true ONLY on TEST.

\set ON_ERROR_STOP on
\timing on
\set migration_schema 'REPLACE_WITH_SERVICE_SCHEMA'
\set confirm_test_database false

\if :confirm_test_database
\else
    \echo 'STOP: verify test database and set confirm_test_database true.'
    \quit
\endif

SET search_path TO :"migration_schema";

DO $$
BEGIN
    IF (SELECT count(*) FROM request_ext_tmp) <> 100 THEN
        RAISE EXCEPTION 'Benchmark requires exactly 100 staging requests';
    END IF;

    IF (SELECT count(DISTINCT request_id) FROM request_ext_tmp
        WHERE btrim(request_id) <> '') <> 100 THEN
        RAISE EXCEPTION 'Benchmark requires 100 non-empty, unique request IDs';
    END IF;

    IF EXISTS (
        SELECT 1 FROM delegation_ext_tmp d
        WHERE NOT EXISTS (
            SELECT 1 FROM request_ext_tmp r
            WHERE r.request_id = d.request_id
        )
    ) THEN
        RAISE EXCEPTION 'Benchmark contains delegations without matching requests';
    END IF;
END $$;

SELECT count(*) AS request_count FROM request_ext_tmp
\gset
SELECT count(*) AS delegation_count FROM delegation_ext_tmp
\gset

-- Measure only the actual transfer, not CSV import or validation.
SELECT clock_timestamp() AS started_at
\gset

\ir 05-migrate-data.sql

WITH measurement AS (
    SELECT EXTRACT(EPOCH FROM (
        clock_timestamp() - :'started_at'::timestamptz
    ))::numeric AS duration_seconds
)
SELECT
    :request_count AS source_requests,
    :delegation_count AS source_delegations,
    round(duration_seconds, 3) AS elapsed_seconds,
    round(:request_count::numeric / NULLIF(duration_seconds, 0), 2)
        AS source_requests_per_second
FROM measurement;

-- Check final target record counts and integrity separately.
-- Source throughput is not proof that all rows were successfully migrated.
