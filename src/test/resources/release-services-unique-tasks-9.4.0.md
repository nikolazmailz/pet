# Сервисы и задачи релиза 9.4.0

Новые изменения между отчётами от 15.12.2026 и 21.12.2026. Номер каждой задачи встречается в таблице однократно. Если изменения по задаче есть в нескольких сервисах, сервисы перечислены вместе. Задачи с одинаковым набором сервисов объединены в одну строку.

| Сервис(ы) | Задачи |
|---|---|
| srhr-ms-delegation-management | SRHR-2540, SRHR-2576, SRHR-2577, SRHR-2578, SRHR-2580, SRHR-2581, SRHR-2584, SRHR-3929, SRHR-3930, SRHR-3933, SRHR-3937, SRHR-3939, SRHR-3940, bugfix-2554, bugfix-2561, bugfix-2565, bugfix-2574 |
| srhr-ms-easup-integration | SRHR-2582 |
| srhr-ms-master-data-integration | SRHR-2545 |
| srhr-ms-salary-debt | SRHR-2567 |
| srhr-ms-sys-delegation | SRHR-2586, SRHR-3935, SRHR-3941, bugfix-2571 |
| srhr-mod-commons, srhr-ms-delegation-management | SRHR-2588, SRHR-3943 |
| srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest | SRHR-2572, SRHR-2575, SRHR-3934, SRHR-3938 |
| srhr-mod-commons, srhr-ms-delegation-management-rest, srhr-swaggers | SRHR-2573 |
| srhr-mod-commons, srhr-ms-filestorage, srhr-ms-salary-debt, srhr-ms-salary-debt-rest | SRHR-2583 |
| srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest | CCSR-2951, CSSR-2951 |
| srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers | SRHR-2557 |
| srhr-ms-delegation-management, srhr-ms-sys-staff-info | SRHR-2579 |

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
