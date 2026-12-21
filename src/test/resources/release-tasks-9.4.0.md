# Проверка изменений релиза 9.4.0

Период сравнения отчётов: 15.12.2026 — 21.12.2026. Только изменения, появившиеся в новом отчёте.

## Задачи по сервисам

| Сервис | Номера задач |
|---|---|
| srhr-mod-commons | CCSR-2951, CSSR-2951, SRHR-2557, SRHR-2572, SRHR-2573, SRHR-2575, SRHR-2583, SRHR-2588, SRHR-3934, SRHR-3938, SRHR-3943 |
| srhr-ms-delegation-management | SRHR-2540, SRHR-2572, SRHR-2575, SRHR-2576, SRHR-2577, SRHR-2578, SRHR-2579, SRHR-2580, SRHR-2581, SRHR-2584, SRHR-2588, SRHR-3929, SRHR-3930, SRHR-3933, SRHR-3934, SRHR-3937, SRHR-3938, SRHR-3939, SRHR-3940, SRHR-3943; bugfix-2554, bugfix-2561, bugfix-2565, bugfix-2574 (без префикса проекта) |
| srhr-ms-delegation-management-rest | SRHR-2572, SRHR-2573, SRHR-2575, SRHR-3934, SRHR-3938 |
| srhr-ms-easup-integration | SRHR-2582 |
| srhr-ms-filestorage | SRHR-2583 |
| srhr-ms-master-data-integration | CCSR-2951, CSSR-2951, SRHR-2545, SRHR-2557 |
| srhr-ms-salary-debt | CCSR-2951, CSSR-2951, SRHR-2557, SRHR-2567, SRHR-2583 |
| srhr-ms-salary-debt-rest | CCSR-2951, CSSR-2951, SRHR-2557, SRHR-2583 |
| srhr-ms-sys-delegation | SRHR-2586, SRHR-3935, SRHR-3941; bugfix-2571 (без префикса проекта) |
| srhr-ms-sys-staff-info | SRHR-2579 |
| srhr-swaggers | SRHR-2557, SRHR-2573 |

## Коммиты без номера задачи

| Сервис | SHA | Описание |
|---|---|---|
| srhr-ms-master-data-integration | `1ea1f8743e3a` | bugfix: добавил infoText параметр для sapUrlSalarychangeStaffDependencyExp (avkornilov, 2026-12-15) |
| srhr-swaggers | `adce5c520f3b` | fix: обновил спеку (avkornilov, 2026-12-16) |
| srhr-swaggers | `5fdc2c3519f4` | fix: обновил спеку (avkornilov, 2026-12-16) |

## Требует уточнения

- **srhr-ms-notification-integration** — SHA ветки изменился, но список коммитов отсутствует в обоих отчётах. Нужна проверка по Git.
- В сообщениях коммитов встречается `CCSR-2951`, а в названиях веток при merge — `CSSR-2951`. Оба варианта сохранены; уточнить правильный номер задачи.
- Номера вида `bugfix-2554` указаны в исходных сообщениях без префикса проекта. Они сохранены как есть, без предположений о принадлежности к SRHR.

Номера задач внутри каждого сервиса приведены один раз, включая номера из сообщений merge-коммитов. Репозитории без изменений не включены.
