# Общий список задач релиза 9.4.0

Изменения между отчётами от 15.12.2026 и 21.12.2026. Каждый номер задачи указан один раз; напротив — все репозитории, в которых номер встречается в новых коммитах.

## Задачи

| Задача | Сервисы |
|---|---|
| SRHR-2540 | srhr-ms-delegation-management |
| SRHR-2545 | srhr-ms-master-data-integration |
| SRHR-2557 | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| SRHR-2567 | srhr-ms-salary-debt |
| SRHR-2572 | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| SRHR-2573 | srhr-mod-commons, srhr-ms-delegation-management-rest, srhr-swaggers |
| SRHR-2575 | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| SRHR-2576 | srhr-ms-delegation-management |
| SRHR-2577 | srhr-ms-delegation-management |
| SRHR-2578 | srhr-ms-delegation-management |
| SRHR-2579 | srhr-ms-delegation-management, srhr-ms-sys-staff-info |
| SRHR-2580 | srhr-ms-delegation-management |
| SRHR-2581 | srhr-ms-delegation-management |
| SRHR-2582 | srhr-ms-easup-integration |
| SRHR-2583 | srhr-mod-commons, srhr-ms-filestorage, srhr-ms-salary-debt, srhr-ms-salary-debt-rest |
| SRHR-2584 | srhr-ms-delegation-management |
| SRHR-2586 | srhr-ms-sys-delegation |
| SRHR-2588 | srhr-mod-commons, srhr-ms-delegation-management |
| SRHR-3929 | srhr-ms-delegation-management |
| SRHR-3930 | srhr-ms-delegation-management |
| SRHR-3933 | srhr-ms-delegation-management |
| SRHR-3934 | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| SRHR-3935 | srhr-ms-sys-delegation |
| SRHR-3937 | srhr-ms-delegation-management |
| SRHR-3938 | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| SRHR-3939 | srhr-ms-delegation-management |
| SRHR-3940 | srhr-ms-delegation-management |
| SRHR-3941 | srhr-ms-sys-delegation |
| SRHR-3943 | srhr-mod-commons, srhr-ms-delegation-management |
| CCSR-2951 | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest |
| CSSR-2951 | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest |

## Номера без префикса проекта

| Номер из коммита | Сервисы |
|---|---|
| bugfix-2554 | srhr-ms-delegation-management |
| bugfix-2561 | srhr-ms-delegation-management |
| bugfix-2565 | srhr-ms-delegation-management |
| bugfix-2571 | srhr-ms-sys-delegation |
| bugfix-2574 | srhr-ms-delegation-management |

## Коммиты без номера задачи

| Сервис | SHA | Описание |
|---|---|---|
| srhr-ms-master-data-integration | `1ea1f8743e3a` | bugfix: добавил infoText параметр для sapUrlSalarychangeStaffDependencyExp (avkornilov, 2026-12-15) |
| srhr-swaggers | `adce5c520f3b` | fix: обновил спеку (avkornilov, 2026-12-16) |
| srhr-swaggers | `5fdc2c3519f4` | fix: обновил спеку (avkornilov, 2026-12-16) |

## Требует уточнения

- `CCSR-2951` и `CSSR-2951` встречаются в одних и тех же репозиториях. Оба варианта сохранены отдельно, так как правильный префикс не подтверждён.
- Номера вида `bugfix-2554` оставлены без предположений о префиксе проекта.
- `srhr-ms-notification-integration`: SHA ветки изменился, но список коммитов отсутствует; необходимо проверить историю Git.
