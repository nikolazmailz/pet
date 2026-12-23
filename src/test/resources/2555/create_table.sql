
CREATE TABLE request_ext_tmp (
    mandt       TEXT,
    request_id  TEXT,
    endda       TIMESTAMP WITHOUT TIME ZONE,
    begda       TIMESTAMP WITHOUT TIME ZONE,
    description TEXT,
    pernr       VARCHAR(20),
    stat_id     VARCHAR(20),
    cr_date     DATE,
    cr_time     TIME WITHOUT TIME ZONE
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
