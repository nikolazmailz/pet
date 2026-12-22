--liquibase formatted sql

--changeset srhr:2555-create-staging-tables
-- Run in the actual srhr-ms-delegation-managment database schema.
-- For DBeaver native execution, verify the connection's current_schema()
-- before executing. For Liquibase, configure the service schema/search_path.
-- Ordinary tables, not TEMP: import and migration use different sessions.

CREATE TABLE request_ext_tmp (
    mandt       TEXT,
    request_id  TEXT,
    endda       TEXT,
    begda       TEXT,
    description TEXT,
    pernr       TEXT,
    stat_id     TEXT,
    cr_date     TEXT,
    cr_time     TEXT
);

CREATE TABLE delegation_ext_tmp (
    mandt      TEXT,
    request_id TEXT,
    deleg_id   TEXT,
    pernr      TEXT,
    service_id TEXT,
    dep_id     TEXT,
    dep_head   TEXT,
    dep_hat    TEXT,
    perm_id    TEXT,
    type_dep   TEXT,
    subsc_notif TEXT
);

--rollback DROP TABLE delegation_ext_tmp;
--rollback DROP TABLE request_ext_tmp;
