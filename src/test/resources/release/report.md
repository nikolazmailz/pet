# Релиз `9.4.0`

## Services

| Сервис | Прошлый релиз | Коммитов | Задачи | Новые env | Изменённые env | Убранные env |
| --- | --- | --- | --- | --- | --- | --- |
| srhr-mod-commons | release/9.3.0 (2026-12-01) | 42 | SRHR-2215, SRHR-2371, SRHR-2374, SRHR-2376, SRHR-2377, SRHR-2381, SRHR-2384, SRHR-2394, SRHR-2438, SRHR-2445, SRHR-2446, SRHR-2447, SRHR-2448, SRHR-2449 (+29) | 0 | 0 | 0 |
| srhr-ms-delegation-management | вся история | 27 | SRHR-2371, SRHR-2376, SRHR-2384, SRHR-2438, SRHR-2462, SRHR-2463, SRHR-2464, SRHR-2465, SRHR-2469, SRHR-2473, SRHR-2474, SRHR-2478, SRHR-2480, SRHR-2482 (+14) | 73 | 0 | 0 |
| srhr-ms-delegation-management-rest | вся история | 25 | SRHR-2371, SRHR-2374, SRHR-2376, SRHR-2377, SRHR-2384, SRHR-2438, SRHR-2462, SRHR-2463, SRHR-2464, SRHR-2465, SRHR-2466, SRHR-2474, SRHR-2480, SRHR-3814 (+10) | 58 | 0 | 0 |
| srhr-ms-easup-integration | release/9.3.0 (2026-11-17) | 1 | SRHR-2215, SRHR-2486, SRHR-2487, SRHR-2488, SRHR-2489, SRHR-2490 | 0 | 0 | 0 |
| srhr-ms-filestorage | release/9.1.0 (2026-10-21) | 1 | SRHR-2515 | 3 | 0 | 0 |
| srhr-ms-master-data-integration | release/9.3.0 (2026-12-04) | 3 | SRHR-2445, SRHR-2446, SRHR-2447, SRHR-2448, SRHR-2449, SRHR-2450, SRHR-2451, SRHR-2480, SRHR-2516, SRHR-3893 | 6 | 0 | 0 |
| srhr-ms-notification-integration | вся история | 6 | SRHR-2397, SRHR-2400 | 71 | 0 | 0 |
| srhr-ms-salary-debt | master (2026-11-24) | 7 | SRHR-2445, SRHR-2446, SRHR-2447, SRHR-2448, SRHR-2449, SRHR-2450, SRHR-2451, SRHR-2516 | 0 | 0 | 0 |
| srhr-ms-salary-debt-rest | master (2026-11-24) | 9 | SRHR-2445, SRHR-2446, SRHR-2447, SRHR-2448, SRHR-2449, SRHR-2450, SRHR-2451, SRHR-2516 | 0 | 1 | 0 |
| srhr-ms-salarychange | release/9.3.0 (2026-11-18) | 2 | SRHR-2215, SRHR-2486, SRHR-2487, SRHR-2488, SRHR-2489, SRHR-2490 | 0 | 0 | 0 |
| srhr-ms-salarychange-rest | release/9.3.0 (2026-11-18) | 2 | SRHR-2215, SRHR-2486, SRHR-2487, SRHR-2488, SRHR-2489, SRHR-2490 | 0 | 0 | 0 |
| srhr-ms-sys-delegation | release/9.2.0 (2026-10-30) | 8 | SRHR-2482, SRHR-3833, SRHR-3855, SRHR-3859, SRHR-3888, SRHR-3897 | 34 | 0 | 0 |
| srhr-ms-sys-housekeep | release/8.2.0 (2026-09-03) | 2 | SRHR-2444 | 0 | 0 | 0 |
| srhr-ms-sys-org-structure | master (2026-10-28) | 6 | SRHR-2380, SRHR-2381, SRHR-2394, SRHR-2462, SRHR-2463 | 62 | 0 | 0 |
| srhr-ms-sys-staff-info | release/9.3.0 (2026-11-20) | 6 | SRHR-2433, SRHR-2438, SRHR-2445, SRHR-2464, SRHR-2465, SRHR-2466, SRHR-2474, SRHR-3879, SRHR-3882, SRHR-3889 | 0 | 0 | 0 |
| srhr-swaggers | release/9.3.0 (2026-11-19) | 9 | SRHR-2215, SRHR-2445, SRHR-2446, SRHR-2447, SRHR-2448, SRHR-2449, SRHR-2450, SRHR-2451, SRHR-2486, SRHR-2487, SRHR-2488, SRHR-2489, SRHR-2490, SRHR-2516 | 0 | 0 | 0 |

## Задачи по сервисам

### srhr-mod-commons

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2215` | feat | Предварительные согласующие в пересмотре ЗП | a84e579 |
| `SRHR-2371` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | 14de67e, d6387bc, 0efa0ca, 071c7cb |
| `SRHR-2374` | — | Реализация эндпоинта получения линейной структуры для делегирования | 478b0c2 |
| `SRHR-2376` | fix | Добавлены модели ответов эндпоинта получения справочников в сервисе делегирование | 891559d |
| `SRHR-2377` | — | Реализация эндпоинта получения функциональной структуры в сервисе делегирование | 4eba9e1 |
| `SRHR-2381` | feat | Получение линейной организационный структуры подразделений * Получение линейной организационный структуры подразделений | 3947d2d |
| `SRHR-2384` | — | основа сервисов делегирования | 4ccc733 |
| `SRHR-2394` | — | Реализация базового микросервиса srhr-ms-sys-org-structure и интерфейса | be73888 |
| `SRHR-2438` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | e18034f |
| `SRHR-2445` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 788aafe, 86b0a0a, 25ae5ce, 95beada, d184cc7, abbc063 |
| `SRHR-2446` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 86b0a0a, 25ae5ce, 95beada, d184cc7 |
| `SRHR-2447` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 86b0a0a, 25ae5ce, 95beada, d184cc7 |
| `SRHR-2448` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 86b0a0a, 25ae5ce, 95beada, d184cc7 |
| `SRHR-2449` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 86b0a0a, 25ae5ce, 95beada, d184cc7 |
| `SRHR-2450` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 86b0a0a, 25ae5ce, 95beada, d184cc7 |
| `SRHR-2451` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 86b0a0a, 25ae5ce, 95beada, d184cc7 |
| `SRHR-2462` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | bbd76a6 |
| `SRHR-2463` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | bbd76a6 |
| `SRHR-2466` | feat | Staff search | 320197f |
| `SRHR-2474` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | 87a8948, dad04ef |
| `SRHR-2480` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | d2d0392 |
| `SRHR-2486` | feat | Предварительные согласующие в пересмотре ЗП | a84e579 |
| `SRHR-2487` | feat | Предварительные согласующие в пересмотре ЗП | a84e579 |
| `SRHR-2488` | feat | Предварительные согласующие в пересмотре ЗП | a84e579 |
| `SRHR-2489` | feat | Предварительные согласующие в пересмотре ЗП | a84e579 |
| `SRHR-2490` | feat | Предварительные согласующие в пересмотре ЗП | a84e579 |
| `SRHR-2516` | feat | Задолженность по ЗП - Доработка получения списка заявок | 7119c1e |
| `SRHR-3814` | — | основа сервисов делегирования | 4ccc733 |
| `SRHR-3820` | feat | реализация эндпойнта поиска сотрудников в мс delegationManagement | 72792f8, f25ee69 |
| `SRHR-3821` | feat | Разработка rest составляющей эндпоинтов GET /request, GET /requests, POST /request, правки GET /delegations | 8f529d7, 7c70ecb, 3803679, 8f06382 |
| `SRHR-3833` | feat | Реализация структуры данных и миграция для микросервиса srhr-ms-sys-delegation | 58e3669 |
| `SRHR-3835` | feat | разработка логики выборки из бд и маппинга получения списка заявок на делегирование по сотруднику | 2214fe4, 8c80e30 |
| `SRHR-3836` | feat | ветка feature/SRHR-3836: ключ есть только в merge-коммитах | 29b12a1 |
| `SRHR-3837` | feat | разработка выборки из бд и маппинга данных для эндпоинта получения заявки на делегирование | 6238cdf |
| `SRHR-3855` | feat | Реализация получения делегирования в системном микросервисе | e6e408b, d03486f |
| `SRHR-3859` | feat | реализовать эндпойнт сохранения и редактирования делегирования | d6d459c |
| `SRHR-3868` | feat | доработка отправки делегирований в sys-delegation и правки маппинга согласно измененным контрактам | aec33db, bd6bd10 |
| `SRHR-3879` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | e18034f |
| `SRHR-3883` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | 14de67e, d6387bc, 0efa0ca, 071c7cb |
| `SRHR-3888` | feat | доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация | 387ba88 |
| `SRHR-3889` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | 87a8948, dad04ef |
| `SRHR-3893` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | d2d0392 |
| `SRHR-3894` | feat | разработка фукнционала бизнес-проверок в управлении делегированием | e21e81b |

### srhr-ms-delegation-management

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2371` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | f4622a1, 9a84cec |
| `SRHR-2376` | fix | Исправлено получение справочников после изменения таблицы service_permission | 41e76a1, 81ed6cb, 3be1df5 |
| `SRHR-2384` | — | основа сервисов делегирования | d2d73df, a683aa9 |
| `SRHR-2438` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | 7366394 |
| `SRHR-2462` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | 53069d0 |
| `SRHR-2463` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | 53069d0 |
| `SRHR-2464` | feat | Staff search | 338752f |
| `SRHR-2465` | — | Staff search | 338752f |
| `SRHR-2469` | feat | бизнес проверка при возврате данных сотрудника | a024d64 |
| `SRHR-2473` | — | Реализовать бизнес-проверки отображения орг-структуры | b82c1f9 |
| `SRHR-2474` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | 140102b |
| `SRHR-2478` | — | Реализация формирования идентификаторов заявок на Делегирование | 6e2d6da |
| `SRHR-2480` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | 6472dda |
| `SRHR-2482` | feat | Реализовать обработку кадровых событий | 58182bf |
| `SRHR-3814` | — | основа сервисов делегирования | d2d73df, a683aa9 |
| `SRHR-3815` | feat | Создание таблиц, ограничений и индексов для схемы srhr_delegation_management, согласно требованиям | fe02b06 |
| `SRHR-3835` | feat | разработка логики выборки из бд и маппинга получения списка заявок на делегирование по сотруднику | 88e96d0, 83d4113, 0998e8c |
| `SRHR-3836` | feat | ветка feature/SRHR-3836: ключ есть только в merge-коммитах | 839feb6, 09a5302 |
| `SRHR-3837` | feat | разработка выборки из бд и маппинга данных для эндпоинта получения заявки на делегирование | 9c0c7a8 |
| `SRHR-3868` | feat | доработка отправки делегирований в sys-delegation и правки маппинга согласно измененным контрактам | 5cc2256, 328dd4f |
| `SRHR-3879` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | 7366394 |
| `SRHR-3883` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | f4622a1, 9a84cec |
| `SRHR-3888` | feat | доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация | a35545f, 1e44ae8 |
| `SRHR-3889` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | 140102b |
| `SRHR-3892` | feat | бизнес проверка при возврате данных сотрудника | a024d64 |
| `SRHR-3893` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | 6472dda |
| `SRHR-3894` | feat | разработка фукнционала бизнес-проверок в управлении делегированием | ed7e74f, c5db30d |
| `SRHR-3897` | feat | Реализовать обработку кадровых событий | 58182bf |

### srhr-ms-delegation-management-rest

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2371` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | d2eeb78, c91c52a, 735b60b |
| `SRHR-2374` | — | Реализация эндпоинта получения линейной структуры для делегирования | 4a28cfe |
| `SRHR-2376` | fix | Исправлена сборка после изменений в srhr-mod-commons | b80b6e3, 30f2089 |
| `SRHR-2377` | — | Реализация эндпоинта получения функциональной структуры в сервисе делегирование | 37fdb2c |
| `SRHR-2384` | — | основа сервисов делегирования | d8c4d57, feb3df4 |
| `SRHR-2438` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | 3f138d6 |
| `SRHR-2462` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | 3837c68 |
| `SRHR-2463` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | 3837c68 |
| `SRHR-2464` | feat | Staff search | fe68229 |
| `SRHR-2465` | — | Staff search | fe68229 |
| `SRHR-2466` | feat | Staff search | fe68229 |
| `SRHR-2474` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | ae717f7 |
| `SRHR-2480` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | abb08d5 |
| `SRHR-3814` | — | основа сервисов делегирования | d8c4d57, feb3df4 |
| `SRHR-3820` | feat | реализация эндпойнта поиска сотрудников в мс delegationManagement | 4805c2c |
| `SRHR-3821` | feat | Разработка rest составляющей эндпоинтов GET /request, GET /requests, POST /request, правки GET /delegations | 1411df7, 8be22d8, 35be72e, 0c10922 |
| `SRHR-3835` | feat | разработка логики выборки из бд и маппинга получения списка заявок на делегирование по сотруднику | 6dd924f, 0af91d8 |
| `SRHR-3837` | feat | разработка выборки из бд и маппинга данных для эндпоинта получения заявки на делегирование | 7197ed2 |
| `SRHR-3868` | feat | разработка эндпоинта сохранение заявки на делегирование и связанных с ней делегирований | 1b64e64 |
| `SRHR-3879` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | 3f138d6 |
| `SRHR-3883` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | d2eeb78, c91c52a, 735b60b |
| `SRHR-3888` | feat | доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация | a0234a0 |
| `SRHR-3889` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | ae717f7 |
| `SRHR-3893` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | abb08d5 |

### srhr-ms-easup-integration

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2215` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 89931cb |
| `SRHR-2486` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 89931cb |
| `SRHR-2487` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 89931cb |
| `SRHR-2488` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 89931cb |
| `SRHR-2489` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 89931cb |
| `SRHR-2490` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 89931cb |

### srhr-ms-filestorage

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2515` | feat | Задолженность по ЗП - доработка СХК. в рамках сервиса по задолженности, необходимо доработать filestorage в части выбора специального ТУЗа … | b8d5f0d |

### srhr-ms-master-data-integration

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2445` | feat | бизнес слой по задаче "Задолженность по ЗП" | f8d9337 |
| `SRHR-2446` | feat | бизнес слой по задаче "Задолженность по ЗП" | f8d9337 |
| `SRHR-2447` | feat | бизнес слой по задаче "Задолженность по ЗП" | f8d9337 |
| `SRHR-2448` | feat | бизнес слой по задаче "Задолженность по ЗП" | f8d9337 |
| `SRHR-2449` | feat | бизнес слой по задаче "Задолженность по ЗП" | f8d9337 |
| `SRHR-2450` | feat | бизнес слой по задаче "Задолженность по ЗП" | f8d9337 |
| `SRHR-2451` | feat | бизнес слой по задаче "Задолженность по ЗП" | f8d9337 |
| `SRHR-2480` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | 238563a |
| `SRHR-2516` | feat | Задолженность по ЗП - Доработка получения списка заявок | 48c11ab |
| `SRHR-3893` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | 238563a |

### srhr-ms-notification-integration

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2397` | — | Реализация базового микросервиса srhr-ms-notification-integration | 2670560 |
| `SRHR-2400` | — | Передача путей keystore и truststore в Kafka без префикса file: | 79bc2a7, 474931c, e6615de, d20e0e5 |

### srhr-ms-salary-debt

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2445` | feat | добавил env по задаче "Задолженность по ЗП" | f7e2eab, b8567bf, 197a4eb, 0353021, 06d2f4e, 65270f5 |
| `SRHR-2446` | feat | добавил env по задаче "Задолженность по ЗП" | f7e2eab, b8567bf, 197a4eb, 0353021 |
| `SRHR-2447` | feat | добавил env по задаче "Задолженность по ЗП" | f7e2eab, b8567bf, 197a4eb, 0353021 |
| `SRHR-2448` | feat | добавил env по задаче "Задолженность по ЗП" | f7e2eab, b8567bf, 197a4eb, 0353021 |
| `SRHR-2449` | feat | добавил env по задаче "Задолженность по ЗП" | f7e2eab, b8567bf, 197a4eb, 0353021 |
| `SRHR-2450` | feat | добавил env по задаче "Задолженность по ЗП" | f7e2eab, b8567bf, 197a4eb, 0353021 |
| `SRHR-2451` | feat | добавил env по задаче "Задолженность по ЗП" | f7e2eab, b8567bf, 197a4eb, 0353021 |
| `SRHR-2516` | feat | Задолженность по ЗП - Доработка получения списка заявок | 50d13bc |

### srhr-ms-salary-debt-rest

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2445` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | 5d70755, af38d6b, bca6cfd, 4c3c355, 8376b33, 5165eca, 74b74a1, a12d2ee |
| `SRHR-2446` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | af38d6b, bca6cfd, 4c3c355, 8376b33, 5165eca |
| `SRHR-2447` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | af38d6b, bca6cfd, 4c3c355, 8376b33, 5165eca |
| `SRHR-2448` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | af38d6b, bca6cfd, 4c3c355, 8376b33, 5165eca |
| `SRHR-2449` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | af38d6b, bca6cfd, 4c3c355, 8376b33, 5165eca |
| `SRHR-2450` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | af38d6b, bca6cfd, 4c3c355, 8376b33, 5165eca |
| `SRHR-2451` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | af38d6b, bca6cfd, 4c3c355, 8376b33, 5165eca |
| `SRHR-2516` | feat | Задолженность по ЗП - Доработка получения списка заявок | 782ea68 |

### srhr-ms-salarychange

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2215` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | f25080f, a85ce1d |
| `SRHR-2486` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | f25080f, a85ce1d |
| `SRHR-2487` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | f25080f, a85ce1d |
| `SRHR-2488` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | f25080f, a85ce1d |
| `SRHR-2489` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | f25080f, a85ce1d |
| `SRHR-2490` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | f25080f, a85ce1d |

### srhr-ms-salarychange-rest

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2215` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 2df66c6, b3458c0 |
| `SRHR-2486` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 2df66c6, b3458c0 |
| `SRHR-2487` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 2df66c6, b3458c0 |
| `SRHR-2488` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 2df66c6, b3458c0 |
| `SRHR-2489` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 2df66c6, b3458c0 |
| `SRHR-2490` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 2df66c6, b3458c0 |

### srhr-ms-sys-delegation

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2482` | feat | Реализовать обработку кадровых событий | fe8063e |
| `SRHR-3833` | feat | Реализация структуры данных и миграция для микросервиса srhr-ms-sys-delegation | 46f094e, 9ebb310 |
| `SRHR-3855` | feat | Реализация получения делегирования в системном микросервисе | 3e59a0d, d8b557a |
| `SRHR-3859` | feat | реализовать эндпойнт сохранения и редактирования делегирования | 6755245 |
| `SRHR-3888` | feat | доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация | 7091f8d |
| `SRHR-3897` | feat | Реализовать обработку кадровых событий | fe8063e |

### srhr-ms-sys-housekeep

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2444` | feat | srhr-ms-salary-debt Подключить хаускипинг | c2698cc, 8f2ec6c |

### srhr-ms-sys-org-structure

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2380` | — | Реализовать получение организационной структуры в srhr-ms-sys-org-structure | 000b3ae |
| `SRHR-2381` | feat | Получение линейной организационный структуры подразделений | 92a2f30, 65ad282 |
| `SRHR-2394` | — | Реализация базового микросервиса srhr-ms-sys-org-structure и интерфейса | 304dcef, 0fc199f |
| `SRHR-2462` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | c01428d |
| `SRHR-2463` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | c01428d |

### srhr-ms-sys-staff-info

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2433` | feat | Использование справочника альтернативных значений UnitTypeDesc в srhr-ms-sys-staff-info | 27573dc |
| `SRHR-2438` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | d6d71d4 |
| `SRHR-2445` | feat | Получение данных о сотруднике и фиксы | 8f55a5a |
| `SRHR-2464` | feat | Staff search | 7468687 |
| `SRHR-2465` | — | Staff search | 7468687 |
| `SRHR-2466` | feat | Staff search | 7468687 |
| `SRHR-2474` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | 5e49ba0 |
| `SRHR-3879` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | d6d71d4 |
| `SRHR-3882` | feat | Использование справочника альтернативных значений UnitTypeDesc в srhr-ms-sys-staff-info | 27573dc |
| `SRHR-3889` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | 5e49ba0 |

### srhr-swaggers

| Задача | Тип | Описание | Коммиты |
| --- | --- | --- | --- |
| `SRHR-2215` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 9de0797, 9d6557e |
| `SRHR-2445` | feat | srhr-ms-salary-debt поправил спеку | 67a988a, be29e9e, 5d4fd68, dfb5740, 834d439, 7c66e89 |
| `SRHR-2446` | feat | спека по Задолженность по ЗП | 5d4fd68, dfb5740, 834d439, 7c66e89 |
| `SRHR-2447` | feat | спека по Задолженность по ЗП | 5d4fd68, dfb5740, 834d439, 7c66e89 |
| `SRHR-2448` | feat | спека по Задолженность по ЗП | 5d4fd68, dfb5740, 834d439, 7c66e89 |
| `SRHR-2449` | feat | спека по Задолженность по ЗП | 5d4fd68, dfb5740, 834d439, 7c66e89 |
| `SRHR-2450` | feat | спека по Задолженность по ЗП | 5d4fd68, dfb5740, 834d439, 7c66e89 |
| `SRHR-2451` | feat | спека по Задолженность по ЗП | 5d4fd68, dfb5740, 834d439, 7c66e89 |
| `SRHR-2486` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 9de0797, 9d6557e |
| `SRHR-2487` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 9de0797, 9d6557e |
| `SRHR-2488` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 9de0797, 9d6557e |
| `SRHR-2489` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 9de0797, 9d6557e |
| `SRHR-2490` | feat | Предварительные согласующие в пересмотре ЗП , : DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры … | 9de0797, 9d6557e |
| `SRHR-2516` | feat | Задолженность по ЗП - Доработка получения списка заявок | 491155d |

## Одна задача в нескольких репозиториях

| Задача | Тип | Описание | Сервисы |
| --- | --- | --- | --- |
| `SRHR-2215` | feat | Предварительные согласующие в пересмотре ЗП | srhr-mod-commons, srhr-ms-easup-integration, srhr-ms-salarychange, srhr-ms-salarychange-rest, srhr-swaggers |
| `SRHR-2371` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-2374` | — | Реализация эндпоинта получения линейной структуры для делегирования | srhr-mod-commons, srhr-ms-delegation-management-rest |
| `SRHR-2376` | fix | Добавлены модели ответов эндпоинта получения справочников в сервисе делегирование | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-2377` | — | Реализация эндпоинта получения функциональной структуры в сервисе делегирование | srhr-mod-commons, srhr-ms-delegation-management-rest |
| `SRHR-2381` | feat | Получение линейной организационный структуры подразделений * Получение линейной организационный структуры подразделений | srhr-mod-commons, srhr-ms-sys-org-structure |
| `SRHR-2384` | — | основа сервисов делегирования | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-2394` | — | Реализация базового микросервиса srhr-ms-sys-org-structure и интерфейса | srhr-mod-commons, srhr-ms-sys-org-structure |
| `SRHR-2438` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-staff-info |
| `SRHR-2445` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-ms-sys-staff-info, srhr-swaggers |
| `SRHR-2446` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| `SRHR-2447` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| `SRHR-2448` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| `SRHR-2449` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| `SRHR-2450` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| `SRHR-2451` | feat | Ресты и mod-commons по задаче "Задолженность по ЗП" | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| `SRHR-2462` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-org-structure |
| `SRHR-2463` | — | Реализовать получение линейной/функциональной организационной структуры подразделений | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-org-structure |
| `SRHR-2464` | feat | Staff search | srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-staff-info |
| `SRHR-2465` | — | Staff search | srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-staff-info |
| `SRHR-2466` | feat | Staff search | srhr-mod-commons, srhr-ms-delegation-management-rest, srhr-ms-sys-staff-info |
| `SRHR-2474` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-staff-info |
| `SRHR-2480` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-master-data-integration |
| `SRHR-2482` | feat | Реализовать обработку кадровых событий | srhr-ms-delegation-management, srhr-ms-sys-delegation |
| `SRHR-2486` | feat | Предварительные согласующие в пересмотре ЗП | srhr-mod-commons, srhr-ms-easup-integration, srhr-ms-salarychange, srhr-ms-salarychange-rest, srhr-swaggers |
| `SRHR-2487` | feat | Предварительные согласующие в пересмотре ЗП | srhr-mod-commons, srhr-ms-easup-integration, srhr-ms-salarychange, srhr-ms-salarychange-rest, srhr-swaggers |
| `SRHR-2488` | feat | Предварительные согласующие в пересмотре ЗП | srhr-mod-commons, srhr-ms-easup-integration, srhr-ms-salarychange, srhr-ms-salarychange-rest, srhr-swaggers |
| `SRHR-2489` | feat | Предварительные согласующие в пересмотре ЗП | srhr-mod-commons, srhr-ms-easup-integration, srhr-ms-salarychange, srhr-ms-salarychange-rest, srhr-swaggers |
| `SRHR-2490` | feat | Предварительные согласующие в пересмотре ЗП | srhr-mod-commons, srhr-ms-easup-integration, srhr-ms-salarychange, srhr-ms-salarychange-rest, srhr-swaggers |
| `SRHR-2516` | feat | Задолженность по ЗП - Доработка получения списка заявок | srhr-mod-commons, srhr-ms-master-data-integration, srhr-ms-salary-debt, srhr-ms-salary-debt-rest, srhr-swaggers |
| `SRHR-3814` | — | основа сервисов делегирования | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-3820` | feat | реализация эндпойнта поиска сотрудников в мс delegationManagement | srhr-mod-commons, srhr-ms-delegation-management-rest |
| `SRHR-3821` | feat | Разработка rest составляющей эндпоинтов GET /request, GET /requests, POST /request, правки GET /delegations | srhr-mod-commons, srhr-ms-delegation-management-rest |
| `SRHR-3833` | feat | Реализация структуры данных и миграция для микросервиса srhr-ms-sys-delegation | srhr-mod-commons, srhr-ms-sys-delegation |
| `SRHR-3835` | feat | разработка логики выборки из бд и маппинга получения списка заявок на делегирование по сотруднику | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-3836` | feat | ветка feature/SRHR-3836: ключ есть только в merge-коммитах | srhr-mod-commons, srhr-ms-delegation-management |
| `SRHR-3837` | feat | разработка выборки из бд и маппинга данных для эндпоинта получения заявки на делегирование | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-3855` | feat | Реализация получения делегирования в системном микросервисе | srhr-mod-commons, srhr-ms-sys-delegation |
| `SRHR-3859` | feat | реализовать эндпойнт сохранения и редактирования делегирования | srhr-mod-commons, srhr-ms-sys-delegation |
| `SRHR-3868` | feat | доработка отправки делегирований в sys-delegation и правки маппинга согласно измененным контрактам | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-3879` | feat | Новый эндпойнт в мс Управление делегированием - Получение данных юзера | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-staff-info |
| `SRHR-3883` | feat | Правка дто и свггера делегирования при сверке контрактов с фронтом | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest |
| `SRHR-3888` | feat | доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-delegation |
| `SRHR-3889` | feat | Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-sys-staff-info |
| `SRHR-3893` | feat | Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП | srhr-mod-commons, srhr-ms-delegation-management, srhr-ms-delegation-management-rest, srhr-ms-master-data-integration |
| `SRHR-3894` | feat | разработка фукнционала бизнес-проверок в управлении делегированием | srhr-mod-commons, srhr-ms-delegation-management |
| `SRHR-3897` | feat | Реализовать обработку кадровых событий | srhr-ms-delegation-management, srhr-ms-sys-delegation |

## ENV

### srhr-ms-delegation-management

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `TASK_SCHEDULER_CORE_POOL_SIZE` | новая | `5` | application.yml |
| `TASK_SCHEDULER_MAX_POOL_SIZE` | новая | `10` | application.yml |
| `TASK_SCHEDULER_QUEUE_CAPACITY` | новая | `500` | application.yml |
| `MASTER_DATA_DELEGATION_SYNC_TASK_SCHEDULER_CORE_POOL_SIZE` | новая | `5` | application.yml |
| `MASTER_DATA_DELEGATION_SYNC_TASK_SCHEDULER_MAX_POOL_SIZE` | новая | `5` | application.yml |
| `MASTER_DATA_DELEGATION_SYNC_TASK_SCHEDULER_QUEUE_CAPACITY` | новая | `1000` | application.yml |
| `KAFKA_SYNC_DELEGATION_INTEGRATION_DELAY_MS` | новая | `30000` | application.yml |
| `JACKSON_MAX_STRING_VALUE_LIMIT` | новая | `999999999` | application.yml |
| `SRHR_POSTGRESQL_HOST` | новая, дефолт localhost | `localhost` | application.yml |
| `SRHR_POSTGRESQL_PORT` | новая | `5432` | application.yml |
| `SRHR_POSTGRESQL_DATABASE_NAME` | новая | `local` | application.yml |
| `SRHR_POSTGRESQL_SSL_ENABLED` | новая | `true` | application.yml |
| `SRHR_POSTGRESQL_SSL_MODE` | новая | `disable` | application.yml |
| `SRHR_POSTGRESQL_SSL_ROOT_CERT` | новая | `certs/root.crt` | application.yml |
| `SRHR_POSTGRESQL_SSL_CLIENT_CERT` | новая | `certs/pg_client.crt` | application.yml |
| `SRHR_POSTGRESQL_SSL_KEY` | новая | (скрыто) | application.yml |
| `SRHR_POSTGRESQL_USERNAME` | новая | `postgres` | application.yml |
| `SRHR_POSTGRESQL_PASSWORD` | новая | (скрыто) | application.yml |
| `LIQUIBASE_ENABLED` | новая | `true` | application.yml |
| `SRHR_POSTGRESQL_DEFAULT_DATABASE_SCHEMA` | новая | `srhr_delegation_management` | application.yml |
| `SRHR_POSTGRESQL_DATABASE_SCHEMA` | новая | `srhr_delegation_management` | application.yml |
| `REDIS_DATABASE` | новая | `0` | application.yml |
| `REDIS_HOST` | новая, дефолт localhost | `localhost` | application.yml |
| `REDIS_PORT` | новая | `12000` | application.yml |
| `REDIS_ENABLED` | новая | `true` | application.yml |
| `REDIS_USERNAME` | новая | (пустая строка) | application.yml |
| `REDIS_PASSWORD` | новая | (скрыто) | application.yml |
| `REDIS_TIMEOUT` | новая | `60s` | application.yml |
| `REDIS_SENTINEL_MASTER` | новая | (пустая строка) | application.yml |
| `REDIS_SENTINEL_NODES` | новая | (пустая строка) | application.yml |
| `REDIS_SENTINEL_PASSWORD` | новая | (скрыто) | application.yml |
| `REDIS_TTL_STAFF_INFO_SEC` | новая | `600` | application.yml |
| `REDIS_SAP_SYNC_DELEGATION_QUEUE` | новая | `sap_sync_queue` | application.yml |
| `KAFKA_CONSUMER_GROUP_ID` | новая | `srhr_delegation_management_consumer` | application.yml |
| `KAFKA_CONSUMER_AUTO_OFFSET_RESET` | новая | `earliest` | application.yml |
| `KAFKA_CONSUMER_PARTITION_ASSIGNMENT` | новая | `org.apache.kafka.clients.consumer.RoundRobinAssignor` | application.yml |
| `KAFKA_CONSUMER_FETCH_MAX_BYTES` | новая | `10048576` | application.yml |
| `KAFKA_BOOTSTRAP_SERVERS` | новая, дефолт localhost | `localhost:9092` | application.yml |
| `KAFKA_PRODUCER_CLIENT_ID` | новая | `srhr_delegation_management_client` | application.yml |
| `KAFKA_PRODUCER_ENABLE_IDEMPOTENCE` | новая | `true` | application.yml |
| `KAFKA_PRODUCER_MAX_IN_FLIGHT_REQUESTS` | новая | `5` | application.yml |
| `KAFKA_PRODUCER_ACKS` | новая | `all` | application.yml |
| `KAFKA_PRODUCER_MAX_REQUEST_SIZE` | новая | `10048576` | application.yml |
| `KAFKA_PRODUCER_MAX_INNER_MESSAGE_SIZE_KB` | новая | `1000` | application.yml |
| `KAFKA_TASK_PARTITION_NUMBER` | новая | `4` | application.yml |
| `KAFKA_LISTENER_PARTITION_NUMBER` | новая | `4` | application.yml |
| `KAFKA_SYNC_DELEGATION_LISTENER_ID` | новая | `sync_delegation_listener` | application.yml |
| `KAFKA_SYNC_DELEGATION_LISTENER_GROUP_ID` | новая | `sync_delegation_listener` | application.yml |
| `KAFKA_TIMEOUT_LIMIT` | новая | `300` | application.yml |
| `KAFKA_TOPIC_NAME_TO_EASUP` | новая | `srhr.delegation_management.to.easup` | application.yml |
| `KAFKA_TOPIC_NAME_FROM_EASUP` | новая | `srhr.delegation_management.from.easup` | application.yml |
| `KAFKA_TOPIC_NAME_FROM_SYS_DELEGATION` | новая | `srhr-delegation-s2b` | application.yml |
| `KAFKA_SSL_ENABLED` | новая | `false` | application.yml |
| `KAFKA_KEY_STORE` | новая | `/path/to/store` | application.yml |
| `KAFKA_KEY_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_TRUST_STORE` | новая | `/path/to/store` | application.yml |
| `KAFKA_TRUST_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_KEY_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_TRUST_STORE_TYPE` | новая | `password` | application.yml |
| `KAFKA_KEY_STORE_TYPE` | новая | `password` | application.yml |
| `MS_SERVICE_CODE` | новая | `DELEGMANAGEMENT` | application.yml |
| `MASTER_DATA_INTEGRATION_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8110` | application.yml |
| `BSCS_SEARCH_PAGE_SIZE` | новая | `10` | application.yml |
| `BSCS_INTEGRATION_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8084` | application.yml |
| `SYS_DELEGATION_REST_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8097` | application.yml |
| `SYS_STAFF_INFO_REST_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8122` | application.yml |
| `TSRM_INTEGRATION_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8087` | application.yml |
| `FILESTORAGE_REST_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8100` | application.yml |
| `FILESTORAGE_DTO_STORAGE` | новая | `true` | application.yml |
| `SYS_ORG_STRUCTURE_URL` | новая, дефолт localhost | `http://localhost:8080` | application.yml |
| `LOGGING_LEVEL` | новая | `info` | application.yml |
| `LOGGING_LEVEL_ROOT` | новая | `warn` | application.yml |
| `LOGGING_LEVEL_KAFKA_METRICS` | новая | `error` | application.yml |

### srhr-ms-delegation-management-rest

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `TASK_SCHEDULER_CORE_POOL_SIZE` | новая | `5` | application.yml |
| `TASK_SCHEDULER_MAX_POOL_SIZE` | новая | `10` | application.yml |
| `TASK_SCHEDULER_QUEUE_CAPACITY` | новая | `500` | application.yml |
| `SRHR_JWT_DEFAULT_SUB` | новая | `DEFAULT` | application.yml |
| `SRHR_JWT_DISABLE` | новая | `true` | application.yml |
| `SRHR_ANTIREPLAY_ENABLE` | новая | `true` | application.yml |
| `SRHR_JWT_ANTIREPLAY_URL` | новая | `https://certauth.cryptomix.com/json/` | application.yml |
| `SRHR_JWT_CERTIFICATE_PATH` | новая | (пустая строка) | application.yml |
| `SRHR_JWT_CERTIFICATE_PASSWORD` | новая | (скрыто) | application.yml |
| `SRHR_JWT_KEYS_URL` | новая, дефолт localhost | `https://localhost/passport/oauth2/jwks` | application.yml |
| `SRHR_JWT_LOCAL_SUB` | новая | `VTBXXXX1`;<br>`VTBXXXX1@test.vtb.ru` | application.yml |
| `SRHR_JWT_LOCAL_SESSION_ID` | новая | `test` | application.yml |
| `SRHR_LOCAL_CHANNEL` | новая | `public` | application.yml |
| `SRHR_JWT_LOCAL_CLIENT_IP` | новая | `192.168.1.1` | application.yml |
| `SRHR_JWT_LOCAL_REALM` | новая | `/staff` | application.yml |
| `KAFKA_CONSUMER_GROUP_ID` | новая | `delegation_management_rest_consumer` | application.yml |
| `KAFKA_CONSUMER_AUTO_OFFSET_RESET` | новая | `earliest` | application.yml |
| `KAFKA_CONSUMER_PARTITION_ASSIGNMENT` | новая | `org.apache.kafka.clients.consumer.RoundRobinAssignor` | application.yml |
| `KAFKA_CONSUMER_FETCH_MAX_BYTES` | новая | `10048576` | application.yml |
| `KAFKA_BOOTSTRAP_SERVERS` | новая, дефолт localhost | `localhost:9092` | application.yml |
| `KAFKA_PRODUCER_CLIENT_ID` | новая | `delegation_management_rest_client` | application.yml |
| `KAFKA_PRODUCER_ENABLE_IDEMPOTENCE` | новая | `true` | application.yml |
| `KAFKA_PRODUCER_MAX_IN_FLIGHT_REQUESTS` | новая | `5` | application.yml |
| `KAFKA_PRODUCER_ACKS` | новая | `all` | application.yml |
| `KAFKA_PRODUCER_MAX_REQUEST_SIZE` | новая | `10048576` | application.yml |
| `KAFKA_PRODUCER_MAX_INNER_MESSAGE_SIZE_KB` | новая | `1000` | application.yml |
| `KAFKA_TIMEOUT_LIMIT` | новая | `300` | application.yml |
| `KAFKA_SSL_ENABLED` | новая | `false` | application.yml |
| `KAFKA_KEY_STORE` | новая | `/path/to/store` | application.yml |
| `KAFKA_KEY_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_TRUST_STORE` | новая | `/path/to/store` | application.yml |
| `KAFKA_TRUST_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_KEY_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_TRUST_STORE_TYPE` | новая | `password` | application.yml |
| `KAFKA_KEY_STORE_TYPE` | новая | `password` | application.yml |
| `KAFKA_LISTENER_PARTITION_NUMBER` | новая | `4` | application.yml |
| `KAFKA_LISTENER_ID` | новая | `delegation_management_rest_listener` | application.yml |
| `KAFKA_LISTENER_GROUP_ID` | новая | `delegation_management_rest_listener` | application.yml |
| `KAFKA_TOPIC_NAME_TO_EASUP` | новая | `srhr.delegation_management.to.easup` | application.yml |
| `KAFKA_TOPIC_NAME_FROM_EASUP` | новая | `srhr.delegation_management.from.easup` | application.yml |
| `REDIS_DATABASE` | новая | `0` | application.yml |
| `REDIS_HOST` | новая, дефолт localhost | `localhost` | application.yml |
| `REDIS_PORT` | новая | `12000` | application.yml |
| `REDIS_ENABLED` | новая | `true` | application.yml |
| `REDIS_USERNAME` | новая | (пустая строка) | application.yml |
| `REDIS_PASSWORD` | новая | (скрыто) | application.yml |
| `REDIS_TIMEOUT` | новая | `60s` | application.yml |
| `REDIS_SENTINEL_MASTER` | новая | (пустая строка) | application.yml |
| `REDIS_SENTINEL_NODES` | новая | (пустая строка) | application.yml |
| `REDIS_SENTINEL_PASSWORD` | новая | (скрыто) | application.yml |
| `REDIS_QUEUE_NAME` | новая | `DelegationManagementRequestQueue` | application.yml |
| `JACKSON_MAX_STRING_VALUE_LIMIT` | новая | `999999999` | application.yml |
| `LOGGING_LEVEL` | новая | `info` | application.yml |
| `LOGGING_LEVEL_ROOT` | новая | `warn` | application.yml |
| `LOGGING_LEVEL_KAFKA_METRICS` | новая | `error` | application.yml |
| `FILESTORAGE_REST_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8100` | application.yml |
| `FILESTORAGE_DTO_STORAGE` | новая | `true` | application.yml |
| `METRIC_REST_SERVICE_URL` | новая, дефолт localhost | `http://localhost:8097` | application.yml |

### srhr-ms-filestorage

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `EPA_DUO_CLIENT` | новая | (пустая строка) | application.yml |
| `EPA_DUO_PASSWORD` | новая | (скрыто) | application.yml |
| `SHK_TUZ_DUO_SERVICES_WHITELIST` | новая | `SALARYDEBT` | application.yml |

### srhr-ms-master-data-integration

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `SALARYDEBT_REF_URI` | новая | `/spo/moneydebt/v1/IHelps` | easup-urls.yml |
| `SALARYDEBT_DEBT_URI` | новая | `/spo/moneydebt/v1/IDebtInfo` | easup-urls.yml |
| `SALARYDEBT_INFO_TEXT_URI` | новая | `/spo/moneydebt/v1/IInfoText` | easup-urls.yml |
| `SALARYDEBT_REQUEST_URI` | новая | `/spo/moneydebt/v1/IHeader` | easup-urls.yml |
| `SALARYDEBT_REQUESTS_URI` | новая | `/spo/moneydebt/v1/IReqList` | easup-urls.yml |
| `DELEGATION_MANAGEMENT_POST_DELEGATION_REQUEST` | новая | `/spo/Delegation/v1/delegation/request` | easup-urls.yml |

### srhr-ms-notification-integration

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `SERVER_PORT` | новая | `8080` | service/application.yml |
| `TOMCAT_ACCEPT_COUNT` | новая | `3000` | service/application.yml |
| `TOMCAT_MAX_CONNECTIONS` | новая | `3000` | service/application.yml |
| `VALIDATION_EMAIL_BATCH_MAX_SIZE` | новая | `1000` | service/application.yml |
| `JACKSON_MAX_STRING_VALUE_LIMIT` | новая | `999999999` | service/application.yml |
| `SRHR_POSTGRESQL_HOST` | новая, дефолт localhost | `localhost` | service/application.yml |
| `SRHR_POSTGRESQL_PORT` | новая | `5432` | service/application.yml |
| `SRHR_POSTGRESQL_DATABASE_NAME` | новая | `postgres` | service/application.yml |
| `SRHR_POSTGRESQL_USERNAME` | новая | `postgres` | service/application.yml |
| `SRHR_POSTGRESQL_PASSWORD` | новая | (скрыто) | service/application.yml |
| `SRHR_POSTGRESQL_POOL_MAXIMUM_SIZE` | новая | `10` | service/application.yml |
| `SRHR_POSTGRESQL_POOL_MINIMUM_IDLE` | новая | `10` | service/application.yml |
| `SRHR_POSTGRESQL_POOL_CONNECTION_TIMEOUT_MS` | новая | `30000` | service/application.yml |
| `SRHR_POSTGRESQL_POOL_MAX_LIFETIME_MS` | новая | `1800000` | service/application.yml |
| `SRHR_POSTGRESQL_DATABASE_SCHEMA` | новая | `srhr_notification` | service/application.yml |
| `SRHR_POSTGRESQL_SSL_MODE` | новая | `disable` | service/application.yml |
| `SRHR_POSTGRESQL_SSL_ROOT_CERT` | новая | `certs/root.crt` | service/application.yml |
| `SRHR_POSTGRESQL_SSL_CLIENT_CERT` | новая | `certs/pg_client.crt` | service/application.yml |
| `SRHR_POSTGRESQL_SSL_KEY` | новая | (скрыто) | service/application.yml |
| `LIQUIBASE_ENABLED` | новая | `true` | service/application.yml |
| `UNP_KAFKA_BOOTSTRAP_SERVERS` | новая, дефолт localhost | `localhost:9092` | service/application.yml |
| `UNP_KAFKA_SECURITY_PROTOCOL` | новая | `PLAINTEXT` | service/application.yml |
| `KAFKA_KEY_STORE_PASSWORD` | новая | (скрыто) | service/application.yml |
| `UNP_KAFKA_KEY_STORE_TYPE` | новая | `JKS` | service/application.yml |
| `KAFKA_KEY_PASSWORD` | новая | (скрыто) | service/application.yml |
| `KAFKA_TRUST_STORE_PASSWORD` | новая | (скрыто) | service/application.yml |
| `UNP_KAFKA_TRUST_STORE_TYPE` | новая | `JKS` | service/application.yml |
| `KAFKA_KEY_STORE` | новая | (пустая строка) | service/application.yml |
| `KAFKA_TRUST_STORE` | новая | (пустая строка) | service/application.yml |
| `UNP_KAFKA_SSL_ENDPOINT_IDENTIFICATION_ALGORITHM` | новая | `https` | service/application.yml |
| `UNP_KAFKA_SASL_MECHANISM` | новая | (пустая строка) | service/application.yml |
| `UNP_KAFKA_SASL_JAAS_CONFIG` | новая | (пустая строка) | service/application.yml |
| `UNP_KAFKA_PRODUCER_CLIENT_ID` | новая | `srhr_notification_integration_producer` | service/application.yml |
| `UNP_KAFKA_PRODUCER_ACKS` | новая | `all` | service/application.yml |
| `UNP_KAFKA_PRODUCER_ENABLE_IDEMPOTENCE` | новая | `true` | service/application.yml |
| `UNP_KAFKA_PRODUCER_MAX_IN_FLIGHT_REQUESTS` | новая | `5` | service/application.yml |
| `UNP_KAFKA_PRODUCER_MAX_REQUEST_SIZE` | новая | `10048576` | service/application.yml |
| `UNP_KAFKA_PRODUCER_DELIVERY_TIMEOUT_MS` | новая | `120000` | service/application.yml |
| `UNP_KAFKA_PRODUCER_MAX_BLOCK_MS` | новая | `10000` | service/application.yml |
| `UNP_KAFKA_CONSUMER_GROUP_ID` | новая | `srhr_notification_integration_consumer` | service/application.yml |
| `UNP_KAFKA_CONSUMER_AUTO_OFFSET_RESET` | новая | `earliest` | service/application.yml |
| `UNP_KAFKA_CONSUMER_MAX_POLL_RECORDS` | новая | `100` | service/application.yml |
| `UNP_KAFKA_CONSUMER_FETCH_MAX_BYTES` | новая | `10048576` | service/application.yml |
| `UNP_KAFKA_CONSUMER_CONCURRENCY` | новая | `3` | service/application.yml |
| `UNP_KAFKA_CONSUMER_POLL_TIMEOUT_MS` | новая | `3000` | service/application.yml |
| `UNP_KAFKA_CONSUMER_AUTO_STARTUP` | новая | `true` | service/application.yml |
| `UNP_KAFKA_TOPIC_NAME_MESSAGE` | новая | `unp-gateway-message-topic` | service/application.yml |
| `UNP_KAFKA_TOPIC_NAME_BROADCAST` | новая | `unp-gateway-broadcast-topic` | service/application.yml |
| `UNP_KAFKA_TOPIC_NAME_STATUSES` | новая | `unp-statuses-topic` | service/application.yml |
| `UNP_KAFKA_CONSUMER_RETRY_INTERVAL_MS` | новая | `1000` | service/application.yml |
| `UNP_KAFKA_CONSUMER_RETRY_MAX_ATTEMPTS` | новая | `3` | service/application.yml |
| `NOTIFICATION_SENDING_ENABLED` | новая | `true` | service/application.yml |
| `NOTIFICATION_SENDING_CRON` | новая | `*/30 * * * * *` | service/application.yml |
| `NOTIFICATION_SENDING_BATCH_SIZE` | новая | `100` | service/application.yml |
| `NOTIFICATION_SENDING_MAX_ATTEMPTS` | новая | `10` | service/application.yml |
| `NOTIFICATION_SENDING_SOURCE` | новая | `SRHR` | service/application.yml |
| `NOTIFICATION_SENDING_SENDER` | новая | `VTB` | service/application.yml |
| `NOTIFICATION_SENDING_SENDER_EMAIL` | новая | (пустая строка) | service/application.yml |
| `NOTIFICATION_SENDING_SENDER_NAME` | новая | (пустая строка) | service/application.yml |
| `NOTIFICATION_SENDING_API_VERSION` | новая | `v3` | service/application.yml |
| `NOTIFICATION_SENDING_API_KEY` | новая | (скрыто) | service/application.yml |
| `NOTIFICATION_SENDING_PROCESS_GBL` | новая | `RB` | service/application.yml |
| `NOTIFICATION_SENDING_INITIATOR_SERVICE` | новая | `SRHR` | service/application.yml |
| `NOTIFICATION_SENDING_INITIATOR_HOST` | новая | `${HOSTNAME:srhr-ms-notification-integration}` | service/application.yml |
| `NOTIFICATION_SENDING_OWNER_RIS_CODE` | новая | `2020` | service/application.yml |
| `NOTIFICATION_SENDING_LOCAL_USER_ID` | новая | `2020` | service/application.yml |
| `NOTIFICATION_SENDING_LOCAL_SYSTEM_CODE` | новая | `2020` | service/application.yml |
| `LOGGING_LEVEL` | новая | `info` | service/application.yml |
| `LOGGING_LEVEL_ROOT` | новая | `warn` | service/application.yml |
| `LOGGING_LEVEL_HIBERNATE_SQL` | новая | `info` | service/application.yml |
| `LOGGING_LEVEL_KAFKA_METRICS` | новая | `error` | service/application.yml |

### srhr-ms-salary-debt-rest

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `REDIS_QUEUE_NAME` | изменила дефолт; было `TimesheetRequestQueue` | `SalaryDebtRequestQueue` | application.yml |

### srhr-ms-sys-delegation

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `TASK_SCHEDULER_CORE_POOL_SIZE` | новая | `5` | application.yml |
| `TASK_SCHEDULER_MAX_POOL_SIZE` | новая | `10` | application.yml |
| `TASK_SCHEDULER_QUEUE_CAPACITY` | новая | `500` | application.yml |
| `DELEGATION_MANAGEMENT_SYNC_TASK_SCHEDULER_CORE_POOL_SIZE` | новая | `5` | application.yml |
| `DELEGATION_MANAGEMENT_SYNC_TASK_SCHEDULER_MAX_POOL_SIZE` | новая | `5` | application.yml |
| `DELEGATION_MANAGEMENT_SYNC_TASK_SCHEDULER_QUEUE_CAPACITY` | новая | `1000` | application.yml |
| `KAFKA_SYNC_DELEGATION_MANAGEMENT_DELAY_MS` | новая | `30000` | application.yml |
| `REDIS_SYNC_DELEGATION_MANAGEMENT_QUEUE` | новая | `srhr_sync_delegation_management_queue` | application.yml |
| `KAFKA_CONSUMER_GROUP_ID` | новая | `srhr_sys_delegation_consumer` | application.yml |
| `KAFKA_CONSUMER_AUTO_OFFSET_RESET` | новая | `earliest` | application.yml |
| `KAFKA_CONSUMER_PARTITION_ASSIGNMENT` | новая | `org.apache.kafka.clients.consumer.RoundRobinAssignor` | application.yml |
| `KAFKA_CONSUMER_FETCH_MAX_BYTES` | новая | `10048576` | application.yml |
| `KAFKA_BOOTSTRAP_SERVERS` | новая, дефолт localhost | `localhost:9092` | application.yml |
| `KAFKA_PRODUCER_CLIENT_ID` | новая | `srhr_sys_delegation_client` | application.yml |
| `KAFKA_PRODUCER_ENABLE_IDEMPOTENCE` | новая | `true` | application.yml |
| `KAFKA_PRODUCER_MAX_IN_FLIGHT_REQUESTS` | новая | `5` | application.yml |
| `KAFKA_PRODUCER_ACKS` | новая | `all` | application.yml |
| `KAFKA_PRODUCER_MAX_REQUEST_SIZE` | новая | `10048576` | application.yml |
| `KAFKA_PRODUCER_MAX_INNER_MESSAGE_SIZE_KB` | новая | `1000` | application.yml |
| `KAFKA_TASK_PARTITION_NUMBER` | новая | `4` | application.yml |
| `KAFKA_LISTENER_PARTITION_NUMBER` | новая | `4` | application.yml |
| `KAFKA_EXTERNAL_STAFF_EVENT_LISTENER_ID` | новая | `external_staff_event_listener` | application.yml |
| `KAFKA_EXTERNAL_STAFF_EVENT_LISTENER_GROUP_ID` | новая | `external_staff_event_listener` | application.yml |
| `KAFKA_TIMEOUT_LIMIT` | новая | `300` | application.yml |
| `KAFKA_TOPIC_NAME_TO_DELEGATION_MANAGEMENT` | новая | `srhr-delegation-s2b` | application.yml |
| `KAFKA_TOPIC_NAME_EXTERNAL_STAFF_EVENT` | новая | `srhr_ext_staff` | application.yml |
| `KAFKA_SSL_ENABLED` | новая | `false` | application.yml |
| `KAFKA_KEY_STORE` | новая | `/path/to/store` | application.yml |
| `KAFKA_KEY_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_TRUST_STORE` | новая | `/path/to/store` | application.yml |
| `KAFKA_TRUST_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_KEY_PASSWORD` | новая | (скрыто) | application.yml |
| `KAFKA_TRUST_STORE_TYPE` | новая | `password` | application.yml |
| `KAFKA_KEY_STORE_TYPE` | новая | `password` | application.yml |

### srhr-ms-sys-org-structure

| Переменная | Статус | Дефолт в application.yml | Файл |
| --- | --- | --- | --- |
| `SERVER_PORT` | новая | `8080` | application.yml |
| `MASTER_DATA_REST_READ_TIMEOUT_MS` | новая | `300000` | application.yml |
| `MASTER_DATA_REST_CONNECT_TIMEOUT_MS` | новая | `300000` | application.yml |
| `JACKSON_MAX_STRING_VALUE_LIMIT` | новая | `999999999` | application.yml |
| `OPENTRACING_JAGGER_ENABLED` | новая | `false` | application.yml |
| `OPENTRACING_JAEGER_LOG_SPANS` | новая | `false` | application.yml |
| `OPENTRACING_JAEGER_SERVICENAME` | новая | `2020.srhr.srhr-ms-sys-org-structure` | application.yml |
| `OPENTRACING_SPRING_CLOUD_SCHEDULED_ENABLED` | новая | `false` | application.yml |
| `OPENTRACING_UDP_SENDER_HOST` | новая, дефолт localhost | `localhost` | application.yml |
| `SERVICE_LOCAL_MODE` | новая | `false` | application.yml |
| `EPA_SDK_ENABLE` | новая | `true` | application.yml |
| `EPA_SDK_HOSTNAME` | новая | `https://epa-ig-if-lb.test.vtb.ru` | application.yml |
| `EPA_SDK_SSL_ENABLED` | новая | `false` | application.yml |
| `EPA_SDK_KEYSTORE_PATH` | новая | `\keystore.p12` | application.yml |
| `EPA_SDK_KEYSTORE_PASS` | новая | (скрыто) | application.yml |
| `EPA_SDK_KEYSTORE_TYPE` | новая | `JKS` | application.yml |
| `EPA_SDK_TRUSTSTORE_PATH` | новая | `\keystore.p12` | application.yml |
| `EPA_SDK_TRUSTSTORE_PASS` | новая | (скрыто) | application.yml |
| `EPA_SDK_TRUSTSTORE_TYPE` | новая | `JKS` | application.yml |
| `EPA_SDK_JWT_CLAIMS_HOSTNAME` | новая | `api_hostname` | application.yml |
| `EPA_SDK_JWT_VALIDATION_CLOCK_SKEW` | новая | `0` | application.yml |
| `EPA_SDK_BASEPATH` | новая | `/passport` | application.yml |
| `EPA_SDK_JWKS_RETRY_MAX_ATTEMPTS` | новая | `1` | application.yml |
| `EPA_SDK_JWKS_RETRY_DELAY` | новая | `1` | application.yml |
| `EPA_SDK_JWKS_CACHE_LIFESPAN` | новая | `15` | application.yml |
| `EPA_SDK_JWKS_CACHE_REFRESHTIME` | новая | `5` | application.yml |
| `EPA_SDK_JWKS_CONNECT_TIMEOUT` | новая | `500` | application.yml |
| `EPA_SDK_JWKS_READ_TIMEOUT` | новая | `500` | application.yml |
| `EPA_SDK_ANTIREPLAY_ENABLED` | новая | `false` | application.yml |
| `EPA_SDK_ANTIREPLAY_RETRY_MAX_ATTEMPTS` | новая | `1` | application.yml |
| `EPA_SDK_ANTIREPLAY_RETRY_DELAY` | новая | `1` | application.yml |
| `EPA_SDK_ANTIREPLAY_GET_HOSTNAME_FROM_JWT` | новая | `false` | application.yml |
| `EPA_SDK_UPDATE_TOKEN_BEFORE_EXPIRATION` | новая | (скрыто) | application.yml |
| `EPA_SDK_TOKEN_HOSTNAME` | новая | (скрыто) | application.yml |
| `EPA_SDK_TOKEN_ENDPOINT` | новая | (скрыто) | application.yml |
| `EPA_SDK_CACHE_ENABLED` | новая | `true` | application.yml |
| `EPA_SDK_CLIENT_ID` | новая | `client_epa@vtb.ru` | application.yml |
| `EPA_SDK_CLIENT_SECRET` | новая | (скрыто) | application.yml |
| `EPA_SDK_TOKEN_CONNECTION_TIMEOUT` | новая | (скрыто) | application.yml |
| `EPA_SDK_TOKEN_SOCKET_TIMEOUT` | новая | (скрыто) | application.yml |
| `EPA_SDK_HTTP_CONNECTION_POOL_SIZE` | новая | `2147483647` | application.yml |
| `EPA_SDK_CONNECT_TIMEOUT` | новая | `3000` | application.yml |
| `EPA_SDK_READ_TIMEOUT` | новая | `5000` | application.yml |
| `EPA_SDK_CONNECT_REQUEST_TIMEOUT` | новая | `3000` | application.yml |
| `MASTER_DATA_SSL_KEY_STORE` | новая | `keystore.jks` | application.yml |
| `MASTER_DATA_SSL_KEY_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `MASTER_DATA_SSL_TRUST_STORE` | новая | `truststore.jks` | application.yml |
| `MASTER_DATA_SSL_TRUST_STORE_PASSWORD` | новая | (скрыто) | application.yml |
| `MASTER_DATA_SSL_KEY_STORE_TYPE` | новая | `JKS` | application.yml |
| `MASTER_DATA_SSL_TRUST_STORE_TYPE` | новая | `PKCS12` | application.yml |
| `MASTER_DATA_SERVICE_ID_HEADER_NAME` | новая | `sessionservice` | application.yml |
| `MASTER_DATA_SERVICE_ID_HEADER_STAFF_VALUE` | новая | `if-iprt-service@test.vtb.ru` | application.yml |
| `MASTER_DATA_SERVICE_ID_HEADER_STAFF_MOBILE_VALUE` | новая | `msse-facade-ift@test.vtb.ru` | application.yml |
| `TYK_HOST` | новая, дефолт localhost | `http://localhost:8080` | application.yml |
| `ORG_STRUCTURE_URL` | новая | `/org-structure` | application.yml |
| `SAP_LOCAL_MODE` | новая | `false` | application.yml |
| `ORG_STRUCTURE_SERVICE_ID` | новая | `org_structure_service_id` | application.yml |
| `LOG_REQUEST_HEADERS_TO_SHOW` | новая | `Accept,pernr,sessionId,Roles,logId,sessionservice` | application.yml |
| `LOG_RESPONSE_HEADERS_TO_HIDE` | новая | `set-cookie,x-csrf-token` | application.yml |
| `LOGGING_LEVEL` | новая | `info` | application.yml |
| `LOGGING_LEVEL_ROOT` | новая | `warn` | application.yml |
| `LOGGING_LEVEL_KAFKA_METRICS` | новая | `error` | application.yml |
