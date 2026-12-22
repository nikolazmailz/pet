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
