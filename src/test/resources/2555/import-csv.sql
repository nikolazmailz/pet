\set ON_ERROR_STOP on
\timing on
\set migration_schema 'REPLACE_WITH_SERVICE_SCHEMA'

BEGIN;

SET LOCAL search_path TO :"migration_schema";

\copy request_ext_tmp (mandt, request_id, endda, begda, description, pernr, stat_id, cr_date, cr_time) FROM 'C:/migration/data/zxss_0685_req.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8')
\copy delegation_ext_tmp (mandt, request_id, deleg_id, pernr, service_id, dep_id, dep_head, dep_hat, perm_id, type_dep, subsc_notif) FROM 'C:/migration/data/file.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8')

COMMIT;


\set ON_ERROR_STOP on
\timing on
\set migration_schema 'REPLACE_WITH_SERVICE_SCHEMA'

BEGIN;

SET LOCAL search_path TO :"migration_schema";
SET LOCAL DateStyle TO 'ISO, DMY';

\copy request_ext_tmp (mandt, request_id, endda, begda, description, pernr, stat_id, cr_date, cr_time) FROM 'C:/migration/data/zxss_0685_req.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';', ENCODING 'UTF8')

COMMIT;
