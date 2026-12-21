# Release Audit

Сформировано: 2026-12-21T15:57:13+00:00

| Сервис | Предыдущий релиз | Новый релиз | Maven version | srhr-mod-commons.version | Новые коммиты | В предыдущем, но не в новом | Статус |
|---|---|---|---|---|---:|---:|---|
| srhr-mod-commons | release/9.3.0 | release/9.4.0 | 9.4.0-SNAPSHOT | 9.4.0-SNAPSHOT | 104 | 0 | OK |
| srhr-ms-delegation-management | master | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 110 | 2 | WARNING |
| srhr-ms-delegation-management-rest | master | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 59 | 2 | WARNING |
| srhr-ms-easup-integration | release/9.3.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 12 | 0 | OK |
| srhr-ms-filestorage | release/9.1.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 5 | 0 | OK |
| srhr-ms-master-data-integration | release/9.3.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 25 | 0 | OK |
| srhr-ms-notification-integration | — | release/9.4.0 | 9.4.0-SNAPSHOT | 9.4.0-SNAPSHOT | — | — | NO_BASELINE |
| srhr-ms-requisition | release/9.2.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 3 | 0 | OK |
| srhr-ms-salary-debt | master | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 24 | 0 | OK |
| srhr-ms-salary-debt-rest | master | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 27 | 1 | CHECK_HISTORY |
| srhr-ms-salarychange | release/9.3.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 9 | 0 | OK |
| srhr-ms-salarychange-rest | release/9.3.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 12 | 0 | OK |
| srhr-ms-sys-delegation | release/9.2.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 29 | 0 | OK |
| srhr-ms-sys-housekeep | release/8.2.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 5 | 0 | OK |
| srhr-ms-sys-org-structure | master | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 12 | 0 | OK |
| srhr-ms-sys-staff-info | release/9.3.0 | release/9.4.0 | 9.4.0 | 9.4.0-SNAPSHOT | 20 | 0 | OK |
| srhr-swaggers | release/9.3.0 | release/9.4.0 | — | — | 23 | 0 | OK |

Статусы: `OK` — все коммиты предыдущей версии достижимы из новой; `WARNING` — возможны не перенесённые изменения; `CHECK_HISTORY` — история отличается, но неповторяющихся патчей (без merge) не найдено; `NO_BASELINE` — предыдущая версия неизвестна; `SKIPPED` — запрошенная ветка отсутствует; `ERROR` — ошибка проверки.

## srhr-mod-commons

- Новый: `release/9.4.0` (`6f4e58da91c2`)
- Предыдущий: `release/9.3.0` (`121ee1ba3913`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0-SNAPSHOT`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 104.

<details>
<summary>Все коммиты нового релиза (104)</summary>

<ul>
<li><code>4ccc73313ab09301eb4d8acd0b6a5e39f30c7239</code> — [SRHR-3814/SRHR-2384] - основа сервисов делегирования (Болонкин Денис Николаевич (4112287), 2026-10-23)</li>
<li><code>478b0c2b4d19421c3025126cd7fb20114ed6d196</code> — SRHR-2374 Реализация эндпоинта получения линейной структуры для делегирования (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-10-26)</li>
<li><code>8f063820a78008807e470c2afc68968c4a62756d</code> — [feature-2372/SRHR-3821] Дто для эндпоинта сервиса delegation-management-rest GET /delegations (Гущина Анна Михайловна, 2026-10-27)</li>
<li><code>4eba9e1ccc078e808136854efaacd57af20fb9c8</code> — SRHR-2377 Реализация эндпоинта получения функциональной структуры в сервисе делегирование (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-10-27)</li>
<li><code>38036794c04e1f155e1b0345245f3c6eefef3c2f</code> — [feature-2372/SRHR-3821] Эндпоинт сервиса delegation-management-rest GET /delegations (Гущина Анна Михайловна, 2026-10-28)</li>
<li><code>f25ee695adc81c0fa0a89da9097225bbe6ef2730</code> — [SRHR-3820/2371] - реализация эндпойнта поиска сотрудников в мс delegationManagement (Болонкин Денис Николаевич (4112287), 2026-10-29)</li>
<li><code>72792f8864a2ab1430ced2680cfd14b39ceaaa5c</code> — [SRHR-3820/2371] - реализация эндпойнта поиска сотрудников в мс delegationManagement (Болонкин Денис Николаевич (4112287), 2026-10-29)</li>
<li><code>73a427eb695ae1b848dd0f40f9e6646e3cd9ea51</code> — Merge pull request #2851600 from &quot;feature/SRHR-3820&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-10-29)</li>
<li><code>7c70ecba55d7c74bddfb5ffdb5ab80e38d28a580</code> — [feature-2372, 2373, 2375, 2378/SRHR-3821] Разработка rest составляющей эндпоинтов GET /request, GET /requests, POST /request, правки GET /delegations (Гущина Анна Михайловна, 2026-10-30)</li>
<li><code>ba1de8c8478d21336f529836f9667eaef87fe2b0</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3821 (Гущина Анна Михайловна, 2026-10-30)</li>
<li><code>8f529d75788bed655d3a471012f2840d680fc41a</code> — [feature-2372, 2373, 2375, 2378/SRHR-3821] правка ошибок в дто (Гущина Анна Михайловна, 2026-10-30)</li>
<li><code>d331fbc03e0f5b0c1e17fcca84bed7e21693fb7d</code> — Merge pull request #2855560 from &quot;feature/SRHR-3821&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-10-30)</li>
<li><code>891559dac9a428b541435701aff3e88fec5e4092</code> — [SRHR-2376] Добавлены модели ответов эндпоинта получения справочников в сервисе делегирование (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-11-02)</li>
<li><code>15e03e788723f1bf0d3ccd235980e829f40ea41b</code> — Merge branch &#x27;release/9.2.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-11-02)</li>
<li><code>58e36699fbad9114a162ff7d82283e1382d835ab</code> — [SRHR-3833/2393] - Реализация структуры данных и миграция для микросервиса srhr-ms-sys-delegation (Болонкин Денис Николаевич (4112287), 2026-11-02)</li>
<li><code>fccab030764ce95da6bc2a736cea100d0dbdc653</code> — Merge pull request #2862530 from &quot;feature/SRHR-3833&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-02)</li>
<li><code>4e3218d6c098809ea930a7a9d4bdbd2119ccd860</code> — Merge branch &#x27;release/9.2.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-11-03)</li>
<li><code>82957f3edd5027eabee34876664f7602f4cf49ff</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-11-03)</li>
<li><code>d03486f9ca613a869835ed1086396e89fcc5b88e</code> — [SRHR-3855/2379] - Реализация получения делегирования в системном микросервисе (Болонкин Денис Николаевич (4112287), 2026-11-05)</li>
<li><code>e6e408bd1a82a5500bf14cd86dcbc8c4bf3a7b44</code> — [SRHR-3855/2379] - Правки по замечаниям на ревью (Болонкин Денис Николаевич (4112287), 2026-11-06)</li>
<li><code>6494c6ca7a24cc7a36486a479788371566097095</code> — Merge pull request #2872414 from &quot;feature/SRHR-3855&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-06)</li>
<li><code>3947d2d36c678b14491e5011a1ecf91b266e9347</code> — * SRHR-2381 Получение линейной организационный структуры подразделений * SRHR-2381 Получение линейной организационный структуры подразделений (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-11-06)</li>
<li><code>d6d459c46ebceeab17a2d8d5bf5b08602a971775</code> — [SRHR-3859/2382] - реализовать эндпойнт сохранения и редактирования делегирования (Болонкин Денис Николаевич (4112287), 2026-11-06)</li>
<li><code>8c80e30cb6c3693437bcc2a57a02a93cf85501d9</code> — [feature-2403/SRHR-3835] разработка логики выборки из бд и маппинга получения делегирований по сотруднику (Гущина Анна Михайловна, 2026-11-10)</li>
<li><code>a39c5077e8318ec846e66e81dc0980151c3a0b5b</code> — Merge pull request #2878236 from &quot;feature/SRHR-3859&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-10)</li>
<li><code>987703b039ca6bd5cf223f10fb54a64d34a06962</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3835 (Гущина Анна Михайловна, 2026-11-10)</li>
<li><code>7deb017db5e26e83ce27f45ca268b5fff38f7b1c</code> — Merge pull request #2885559 from &quot;feature/SRHR-3835&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-10)</li>
<li><code>2214fe4babe26fe8e37110f76f5d1afe25531105</code> — [feature-2404/SRHR-3835] разработка логики выборки из бд и маппинга получения списка заявок на делегирование по сотруднику (Гущина Анна Михайловна, 2026-11-11)</li>
<li><code>29b12a1245685882b386f5c00a91aa13ed182660</code> — Merge pull request #2894270 from &quot;feature/SRHR-3836&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-12)</li>
<li><code>6238cdff66bd6a89b3b6a3e0eaf153ceafdf48f6</code> — [feature-2405/SRHR-3837] разработка выборки из бд и маппинга данных для эндпоинта получения заявки на делегирование (Гущина Анна Михайловна, 2026-11-12)</li>
<li><code>38abd0470a776c7ff985d52ce55b1636e4acbbee</code> — Merge pull request #2899565 from &quot;feature/SRHR-3837&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-13)</li>
<li><code>708f24ae83d31bd59f3216fc039df22f3a3faa74</code> — Merge branch &#x27;release/9.3.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-11-18)</li>
<li><code>e18034f487c250a4c0e2f3b2f3e13f527c2eede6</code> — [SRHR-3879/SRHR-2438] - Новый эндпойнт в мс Управление делегированием - Получение данных юзера (Болонкин Денис Николаевич (4112287), 2026-11-20)</li>
<li><code>82fea144d5d996b88ea3a702b7e749b6278ce97c</code> — Merge pull request #2928866 from &quot;feature/SRHR-3879&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>071c7cbe341a40f41b55b54a9fac497a91f95f29</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-20)</li>
<li><code>88985a86754f9fbde2660f944b710d2d11850bab</code> — Merge pull request #2931437 from &quot;feature/SRHR-3883&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>bd6bd10e76e14b76536167497ff1bc4aa76841c8</code> — [feature-2406/SRHR-3868] разработка эндпоинта сохранение заявки на делегирование и связанных с ней делегирований (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>0eaf941e115649f4ad1d6d0e9afa7e6a99ff20b2</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3868 (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>0efa0cabe59ac06308b48a889448d9d7a94aec6f</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-23)</li>
<li><code>d6387bcee3ac35dc67c4389398d722dd89755cbd</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-23)</li>
<li><code>14de67e32d02ed7f8a12b38d5c2b6fb9a3af3fa7</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-23)</li>
<li><code>34819bebad07f62beba20b10bd0d426f5ccb218b</code> — Merge pull request #2935633 from &quot;feature/SRHR-3883-2&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-23)</li>
<li><code>aec33dbd5b7175c8d98e53afba0307710132562a</code> — [feature-2406/SRHR-3868] доработка отправки делегирований в sys-delegation и правки маппинга согласно измененным контрактам (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>1762797ab454627526c42c6b31d57bfec04b2fba</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3868 (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>72a31362f73aef7ca824b47d1da3ea6e5f1787c5</code> — Merge pull request #2938367 from &quot;feature/SRHR-3868&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-23)</li>
<li><code>abbc063a58b83d4be334181dd3a3af60607fe544</code> — feat: SRHR-2445 Получение данных о сотруднике и фиксы (avkornilov, 2026-11-24)</li>
<li><code>3e592d4bc1bf1878ab993731b36b3e1201d912b1</code> — Merge pull request #2942530 from &quot;feat/SRHR-2445&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-24)</li>
<li><code>dad04ef4fc48df03d381399a9d43f3ad81571d27</code> — [SRHR-3889/SRHR-2474] - Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента (Болонкин Денис Николаевич (4112287), 2026-11-26)</li>
<li><code>3520fb22f35af04cf105ba3b916da5169d5735c0</code> — SRHR-2424 Доработка интеграции EPA + TYK (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-11-19)</li>
<li><code>4c085504cdd124b38af699c4a77f3beb714a1d9f</code> — Доработка интеграции EPA + TYK add logs (Пушкарёв Николай Викторович, 2026-11-20)</li>
<li><code>675a5eef2f54aa04a3934d974e7ec4c30ea0206a</code> — Доработка интеграции EPA + TYK add logs (Пушкарёв Николай Викторович, 2026-11-20)</li>
<li><code>cbf573e958c30d9ce621a0a4d551eccc8383126c</code> — bugfix/SRHR-2484 Изменить тело запроса при обращении к ЕАСУП в сервисе Расчет среднего заработка и привести тело ответа от 1330 к виду фронта (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-11-26)</li>
<li><code>3149324fde7481d76e5a9e08571ea0400dce4ac4</code> — Merge pull request #2954747 from &quot;feat/SRHR-2446-cherryPickfrom-9-3-0&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-27)</li>
<li><code>87a89481bdccedb86b47f174f9284af2bdd201a7</code> — [SRHR-3889/SRHR-2474] - Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента (Болонкин Денис Николаевич (4112287), 2026-11-27)</li>
<li><code>a84e579d9e5230bd5c449fac4b88498eed9ebe99</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Предварительные согласующие в пересмотре ЗП (avkornilov, 2026-11-29)</li>
<li><code>543c04bf635225bd301039e3de596ceda4d7bc9c</code> — Merge pull request #2953904 from &quot;feature/SRHR-3889&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>387ba885070bb5050a3d16665aa956aa07c6a7db</code> — [feature-2467,2468/SRHR-3888] доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>cca20afec6d1093ed92d999507b43ab91595a5fe</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3888 (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>320197fd06e473eb6aaea1d2d767e19265383fdc</code> — [SRHR-2466] Staff search (Пеньков Дмитрий Александрович, 2026-11-30)</li>
<li><code>a67aa61548b7d238abc1abad3563fbaf5ffd4789</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into feature/SRHR-2466 (Пеньков Дмитрий Александрович, 2026-11-30)</li>
<li><code>76325145994f5bd97c416945c34837bcd9aa2fa0</code> — Merge pull request #2961593 from &quot;feature/SRHR-3888&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>ade9d0fa0d069dce5e4949cbf8396a742eccb80c</code> — Merge pull request #2959320 from &quot;feat/SRHR-2215&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-30)</li>
<li><code>d184cc7aea9c92a2b764e9029f5093adcb590d00</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-11-30)</li>
<li><code>95beadae9b51ad91710061c1cb8959d99dec4328</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-11-30)</li>
<li><code>25ae5ce5da48add503b394623c80a94fc3b382d2</code> — Revert &quot;feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot;&quot; (avkornilov, 2026-11-30)</li>
<li><code>bbd76a6a18c45a31aa2897aed2b7d3214cf9ba44</code> — SRHR-2462/SRHR-2463 Реализовать получение линейной/функциональной организационной структуры подразделений (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-01)</li>
<li><code>d2d03924870a2b8f0fd094ec2804b52594228baa</code> — [SRHR-3893/SRHR-2480] - Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП (Болонкин Денис Николаевич (4112287), 2026-12-01)</li>
<li><code>86b0a0a58d5b733eb25d127fcc7b240c9eeeb59f</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-01)</li>
<li><code>149200ac5ed1670fba8199ca44a50c75e90926e5</code> — Merge pull request #2964174 from &quot;feat/SRHR-2445-salaryDebt&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-01)</li>
<li><code>89508e80c42708f4077d52df5d15b9d6b726c140</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into feature/SRHR-2466 (Пеньков Дмитрий Александрович, 2026-12-02)</li>
<li><code>2cab46266d58c7bd06b6bfe987015fab07e9029b</code> — Merge pull request #2968566 from &quot;feature/SRHR-3893&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-02)</li>
<li><code>174c332a81ecb71ef77e2d74dd74a91849ce262c</code> — Fix comments (Пеньков Дмитрий Александрович, 2026-12-02)</li>
<li><code>43557af15622b669924dc2d19249246e07ad58c6</code> — Merge pull request #2961439 from &quot;feature/SRHR-2466&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-02)</li>
<li><code>e21e81bca4e3ebc385a9bd8c07acde6fbceb6209</code> — [feature-2470,2471,2472/SRHR-3894] разработка фукнционала бизнес-проверок в управлении делегированием (Гущина Анна Михайловна, 2026-12-03)</li>
<li><code>f2e9fcdcbb69d34c4be5f47febfdc030a276074e</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3894 (Гущина Анна Михайловна, 2026-12-03)</li>
<li><code>be73888e80f5cf8a87c08715e552e30d2c547c06</code> — SRHR-2394 Реализация базового микросервиса srhr-ms-sys-org-structure и интерфейса (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>7119c1e9403eea689e5eb6c08eed5978286e8ca1</code> — feat: SRHR-2516 Задолженность по ЗП - Доработка получения списка заявок (avkornilov, 2026-12-03)</li>
<li><code>4e64012a50357c5d68573765df38f80327435349</code> — Merge pull request #2979551 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>c503648726e116e798774cd4bc6cb87591509f8b</code> — Merge pull request #2978369 from &quot;feature/SRHR-3894&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-04)</li>
<li><code>788aafe1b7915770383dcb52aa68879f6a92f43e</code> — feat: SRHR-2445 Задолженность по ЗП - лимиты (avkornilov, 2026-12-04)</li>
<li><code>0b5cbe20952dd29a7f61160bf43c6958a147d709</code> — Merge pull request #2980905 from &quot;bugfix/SRHR-2446&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-04)</li>
<li><code>a14c6c4b5f8ff3dde9b3e65e956e7b82384137f8</code> — Merge branch &#x27;refs/heads/release/9.3.0&#x27; into release/9.4.0 (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>53685b1f0d71f42086f3099f85c5ea7a68032d74</code> — [SRHR-2452 SRHR-2453 SRHR-2454]  Работа с файлами заявок #2981385 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-07)</li>
<li><code>84194ef12a7b1ba81e10c1df0f8b81a61724b152</code> — Merge pull request #2988555 from &quot;release/9.3.0&quot; into &quot;release/9.4.0&quot; (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
<li><code>62577d4fdd0c2942c9afbd9e183d8be50fe41890</code> — [SRHR-2539] Fix searchResult field name for delegation (Пеньков Дмитрий Александрович, 2026-12-10)</li>
<li><code>0a6d9cd0f5e70798a6b734df6c9e2b86c3d3a68b</code> — Merge pull request #3004925 from &quot;bugfix/SRHR-2539&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-10)</li>
<li><code>2ca067c22fcc2e8764dafc49be7d4215ba8f7ca3</code> — [bugfix-2552/SRHR-3927] исправление обязательности необязательных полей в запросе (Гущина Анна Михайловна, 2026-12-14)</li>
<li><code>040ccc9eac2126b1aef4dc4dc7a54c9a7ad6c2ff</code> — Merge pull request #3014695 from &quot;bugfix/SRHR-3927&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-14)</li>
<li><code>699096c7ced34f78c5c4daa7acb7acd1db7e566d</code> — fix: SRHR-2557 Сделал bankdetails объектом (avkornilov, 2026-12-15)</li>
<li><code>325c980c9ae57086f1a828b374739af459779c0d</code> — fix: SRHR-2557 Сделал bankdetails объектом (avkornilov, 2026-12-15)</li>
<li><code>4ac627dd4b866d6c254be84665afc15035773f82</code> — Merge pull request #3019470 from &quot;bugfix/SRHR-2557&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-16)</li>
<li><code>b4b9bc60fa02c2be68dd61ad1315329d79c9be3b</code> — fix: SRHR-2557 Поправил спеку (avkornilov, 2026-12-16)</li>
<li><code>b7e44b21b18614300d2186ba53d47bd38b5ef11f</code> — [SRHR-3938/SRHR-2575] - доработка отправки инкремента в сап (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>2e86d49eab95b125551813cd1dee7ecc8ecb0f5e</code> — [SRHR-3934/SRHR-2572] - доработка возврата бизнес ошибок (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>48ae132ccf3b7e56f3ce54f555161d7d3b0e5d26</code> — Merge remote-tracking branch &#x27;origin/bugfix/SRHR-3934&#x27; into bugfix/SRHR-3934 (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>31fad644a0cdd1f9b7b90dfd132918bd3fb0a3d7</code> — Merge pull request #3029174 from &quot;bugfix/SRHR-3934&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-18)</li>
<li><code>165f4367144c77156d2b3f403c73a0551eab4b20</code> — [SRHR-2583] SHK integration issues (Пеньков Дмитрий Александрович, 2026-12-18)</li>
<li><code>cb8ecf490a2ad3a63a40161bed4a30c04d4100c0</code> — Merge pull request #3030928 from &quot;bugfix/SRHR-2583&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-18)</li>
<li><code>717f66f334ebc79ab0faf677af9eb0161483c8b3</code> — [SRHR-2573] Увеличение допустимой размерности поля toDate в схеме делегирования (Хлебников Михаил Сергеевич, 2026-12-21)</li>
<li><code>84944b687576a914341c5833e39af7dba03d7fb1</code> — [SRHR-3943/SRHR-2588] - Лишний атрибут created при отправке инкремента делегирований (Болонкин Денис Николаевич (4112287), 2026-12-21)</li>
<li><code>e91d6c81f27b978e76d24e1d750b199ef6681529</code> — [SRHR-2573] Увеличение допустимой размерности поля toDate в схеме делегирования (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
<li><code>c163e0fd658dbe56903f6b17a51d98a8eb3b0530</code> — Merge pull request #3034214 from &quot;bugfix/SRHR-3943&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-21)</li>
<li><code>7cfc1e177be785c96c51d28c08075cb40562c9a9</code> — [CCSR-2951] Extend params in getting file info (Пеньков Дмитрий Александрович, 2026-12-21)</li>
<li><code>6f4e58da91c2aae1fa9f8b9bb2d4ae96d1d5ae92</code> — Merge pull request #3035754 from &quot;feature/CSSR-2951&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
</ul>
</details>

## srhr-ms-delegation-management

- Новый: `release/9.4.0` (`31690235d9f1`)
- Предыдущий: `master` (`503209b3f288`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

Предыдущая релизная ветка не найдена; сравнение выполнено с master.

**Проверка:** `WARNING`. Только в предыдущем: 2; только в новом: 110.

<details>
<summary>Коммиты предыдущего релиза, которых нет в новой истории (2)</summary>

<ul>
<li><code>df302b1c09a477d9037e8211193f4f850af739b5</code> — Initial commit</li>
<li><code>503209b3f288de169bbb129fe50b3ba65f6dfe3c</code> — [SRHR-3814/SRHR-2384] - основа сервисов делегирования</li>
</ul>
<p>Неповторяющиеся патчи (без merge): 1. Cherry-pick может менять SHA; расхождение истории не доказывает потерю изменения.</p>
</details>

<details>
<summary>Все коммиты нового релиза (110)</summary>

<ul>
<li><code>a683aa97963bf72827e35b247a285611a697c375</code> — [SRHR-3814/SRHR-2384] - основа сервисов делегирования (Болонкин Денис Николаевич (4112287), 2026-10-23)</li>
<li><code>d2d73dfa65af1e4a296f2f54366c3416629cf640</code> — [SRHR-3814/SRHR-2384] - основа сервисов делегирования (Болонкин Денис Николаевич (4112287), 2026-10-23)</li>
<li><code>fe02b06302593c94f0437fd9b2456ef37cf75550</code> — [feature-2370/SRHR-3815] Создание таблиц, ограничений и индексов для схемы srhr_delegation_management, согласно требованиям (Гущина Анна Михайловна, 2026-10-26)</li>
<li><code>70723b0802d6968f6773c12135d745bad96f8958</code> — Merge pull request #2837909 from &quot;feature/SRHR-3815&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-10-27)</li>
<li><code>3be1df5eefde05a87e489b5b4ffd3a7eaaececcf</code> — [SRHR-2376] Реализация эндпоинта получения справочников (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-11-02)</li>
<li><code>0998e8ce03c5d4b09aea7ed06599e0bb34addf96</code> — [feature-2403/SRHR-3835] разработка логики выборки из бд и маппинга получения делегирований по сотруднику (Гущина Анна Михайловна, 2026-11-10)</li>
<li><code>6db0001552496be5a84764d3d0c8c48a038b9c6c</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3835 (Гущина Анна Михайловна, 2026-11-10)</li>
<li><code>940415c2b9ed1c90b146894527b1b7bc1e275c02</code> — Merge pull request #2885560 from &quot;feature/SRHR-3835&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-10)</li>
<li><code>81ed6cb1ab5ca5619150a247effa4180d07a7ac1</code> — [SRHR-2376] Исправлено получение справочников после изменения таблицы service_permission (Хлебников Михаил Сергеевич, 2026-11-11)</li>
<li><code>dc8250062d22fcd41bd731538483a8b1035210e6</code> — [SRHR-2376] Исправлено получение справочников после изменения таблицы service_permission (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-11-11)</li>
<li><code>83d4113222a279b08bb468eb24124033f9de49d6</code> — [feature-2404/SRHR-3835] разработка логики выборки из бд и маппинга получения списка заявок на делегирование по сотруднику (Гущина Анна Михайловна, 2026-11-11)</li>
<li><code>09a5302bbd4cf9b2a4ae4f54c1bef8c9b77edc20</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3836 (Гущина Анна Михайловна, 2026-11-11)</li>
<li><code>88e96d0ea58f37c561da5fe02134ae228af57b75</code> — [feature-2404/SRHR-3835] добавление пропущенного sequence, исправление конфликта в сущности (Гущина Анна Михайловна, 2026-11-11)</li>
<li><code>839feb6d93d2e582033048aa3c62e0f4a2905e6f</code> — Merge pull request #2894281 from &quot;feature/SRHR-3836&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-12)</li>
<li><code>41e76a195c0cfd740c30fbbdece41373256661f2</code> — [SRHR-2376] Исправление тестов (Хлебников Михаил Сергеевич, 2026-11-12)</li>
<li><code>76357c4ba86c6791ef60a3f93a36b1ca17b44e43</code> — [SRHR-2376] Исправление тестов (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-11-12)</li>
<li><code>9c0c7a85636820a55734e3923d8b8b8e50401bbf</code> — [feature-2405/SRHR-3837] разработка выборки из бд и маппинга данных для эндпоинта получения заявки на делегирование (Гущина Анна Михайловна, 2026-11-12)</li>
<li><code>17046056d20be0bec6319d214f61c71caefc6514</code> — Merge pull request #2899570 from &quot;feature/SRHR-3837&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-13)</li>
<li><code>736639482b398197885572cc36a7eb82f47d4301</code> — [SRHR-3879/SRHR-2438] - Новый эндпойнт в мс Управление делегированием - Получение данных юзера (Болонкин Денис Николаевич (4112287), 2026-11-20)</li>
<li><code>93618db49ca2ebbf06a63140f56d34834ac94ba7</code> — Merge pull request #2928873 from &quot;feature/SRHR-3879&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>9a84cec490531b523fcf743e4399f7be0419ef26</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-20)</li>
<li><code>1d39aa14f3ce30ff305072ba0c15751e5b2ee47f</code> — Merge pull request #2931439 from &quot;feature/SRHR-3883&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>328dd4fb6de45a16efc3461eae1235b5cfd44257</code> — [feature-2406/SRHR-3868] разработка эндпоинта сохранение заявки на делегирование и связанных с ней делегирований (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>99478489dfe91f41fd9969a38cd73245101c5b0a</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3868 (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>f4622a1dcf5981ff2075aa1845efffb374127c0e</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-23)</li>
<li><code>b645cc38b18fb29e8edfa77b218d581b6f79e87b</code> — Merge pull request #2935630 from &quot;feature/SRHR-3883-2&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-23)</li>
<li><code>5cc2256ff9e81fe3e8f9cd8719bfb841145314ac</code> — [feature-2406/SRHR-3868] доработка отправки делегирований в sys-delegation и правки маппинга согласно измененным контрактам (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>8690b329408288ae6643c2d46eba188497328f20</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3868 (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>46509271ade6eb8d1bd89533da49991e1523c6e1</code> — Merge pull request #2938376 from &quot;feature/SRHR-3868&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-23)</li>
<li><code>140102bad8415b28e81d26ba3e5b01a9a7e504e7</code> — [SRHR-3889/SRHR-2474] - Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента (Болонкин Денис Николаевич (4112287), 2026-11-26)</li>
<li><code>a024d640ff09f08c7709b5db68bdf8eddbb6642d</code> — [SRHR-3892/SRHR-2469] - бизнес проверка при возврате данных сотрудника (Болонкин Денис Николаевич (4112287), 2026-11-27)</li>
<li><code>751103c86d44aa3cc94ffb053b840cb23dd19061</code> — Merge pull request #2953908 from &quot;feature/SRHR-3889&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>f44cb54366f0b6a1ffd3f6323095f04b53b64e9a</code> — Merge pull request #2958478 from &quot;feature/SRHR-3892&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>1e44ae8f856c6f7fec292734271be642efd8a8bd</code> — [feature-2467,2468/SRHR-3888] доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>ef84b3511642a16ae91cd8cb21e5cff00c118ef9</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3888 (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>a35545f148472299f9d8dfb3bf920373353bc408</code> — [feature-2467,2468/SRHR-3888] исправление после мерджа (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>5b5fda3cbd3a78c9ebddeb82ed4a401fb65e4d8c</code> — Merge pull request #2961599 from &quot;feature/SRHR-3888&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>53069d03ea6b6321648433298bbb9ed92f4a5d91</code> — SRHR-2462/SRHR-2463 Реализовать получение линейной/функциональной организационной структуры подразделений (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-01)</li>
<li><code>6472dda464643a106ef331919784d59344f9a069</code> — [SRHR-3893/SRHR-2480] - Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП (Болонкин Денис Николаевич (4112287), 2026-12-01)</li>
<li><code>829d614c6bca4bebc9447a2bc2cb2e7db6ac60de</code> — Merge pull request #2968570 from &quot;feature/SRHR-3893&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-02)</li>
<li><code>338752f89ca3cb3cc46167c41d88967a2e45b14b</code> — SRHR-2464/SRHR-2465/SRHR-2465 Staff search #2961449 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-02)</li>
<li><code>6e2d6da7dfdfb21344f795d29e860b17250aa29f</code> — [SRHR-2478] Реализация формирования идентификаторов заявок на Делегирование (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>b82c1f91e15a32aa52b2b9980cb6f6d857c27765</code> — SRHR-2473 Реализовать бизнес-проверки отображения орг-структуры (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>c5db30d288418df9af270eabd069afe2b247827b</code> — [feature-2470,2471,2472/SRHR-3894] разработка фукнционала бизнес-проверок в управлении делегированием (Гущина Анна Михайловна, 2026-12-03)</li>
<li><code>60bc81d71c57396d3d2bd24581f1fd4e5f1e604c</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3894 (Гущина Анна Михайловна, 2026-12-03)</li>
<li><code>ed7e74f8efdeb1e32d69a0d8a4d3cb5cf3ad5147</code> — [feature-2470,2471,2472/SRHR-3894] правки после решения конфликтов (Гущина Анна Михайловна, 2026-12-03)</li>
<li><code>296b65d55cb22ec758c873aa3072bc6e93d17177</code> — Merge pull request #2978376 from &quot;feature/SRHR-3894&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-04)</li>
<li><code>58182bf5f2eb5294d843ab7685c8ebe13f19f23c</code> — [SRHR-3897/SRHR-2482] - Реализовать обработку кадровых событий (Болонкин Денис Николаевич (4112287), 2026-12-04)</li>
<li><code>29062e611ca76d712abf97c09158ab30f587cb03</code> — Merge pull request #2983070 from &quot;feature/SRHR-3897&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-04)</li>
<li><code>851e6a1d344416254131e0837c7c9ed23ab19368</code> — SRHR-2491 Заполнение справочников (Хлебников Михаил Сергеевич, 2026-12-07)</li>
<li><code>87645fef0ce8fba2e8287150b8ac5fb8d791b884</code> — [feature-2479/SRHR-3899] отправка данных по делегированию через Kafka (Гущина Анна Михайловна, 2026-12-07)</li>
<li><code>f6b2e5e2481b94be6ddcd543a9c9fe871fc40737</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3899 (Гущина Анна Михайловна, 2026-12-07)</li>
<li><code>b3dab5682945f5a844d85f241aa2b190dbfee17d</code> — [feature-2479/SRHR-3899] исправление после мерджа (Гущина Анна Михайловна, 2026-12-07)</li>
<li><code>0f758a2e80b98f5ff925c2f2816e2f7307616a65</code> — Merge pull request #2986409 from &quot;feature/SRHR-3899&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-07)</li>
<li><code>e382eade989ed5e751d533c54cb2dae1e66fd2f4</code> — Правка энв файлов + опечаток в названии энв (Болонкин Денис Николаевич (4112287), 2026-12-07)</li>
<li><code>921b1c72653e1a403659382a4209c9afb18bbcce</code> — [release-9.4.0] решение конфликтов после мерджа (Гущина Анна Михайловна, 2026-12-07)</li>
<li><code>5947a607a45e97a2cb448b78bcc66add1d9fc152</code> — Правка названий топиков (Болонкин Денис Николаевич (4112287), 2026-12-07)</li>
<li><code>314006a77b3ae4ea18765c0d756bb9b4b4d11b69</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-12-07)</li>
<li><code>9688ebcb8807c2cda4e8d5710c51aee85101d971</code> — [feature-2481/SRHR-3900] разработка реконсиляции делегирования (Гущина Анна Михайловна, 2026-12-08)</li>
<li><code>62b8d1a7d27a23703e2060ea8c1f5051aac78d10</code> — Merge pull request #2992395 from &quot;feature/SRHR-3900&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-08)</li>
<li><code>5d767e64c5bc43b7a0c9f3c32b35b134b9a41bf7</code> — Правка названия топиков (Болонкин Денис Николаевич (4112287), 2026-12-08)</li>
<li><code>8f4e3abd99a5fe819d94f831c92ed743414e0e8e</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-12-08)</li>
<li><code>52f15f49215aac09564c1a354fc895590ee887b6</code> — added deployment (SKuvykov, 2026-12-08)</li>
<li><code>d07d9d92cf37b3b2bf2a43ffb5656958657091e4</code> — Merge pull request #2986632 from &quot;feature/SRHR-2491&quot; into &quot;release/9.4.0&quot; (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-10)</li>
<li><code>ca1b8f4d675e85d0ae24fbdafd4a527781e298b7</code> — [SRHR-2539] Fix searchResult field name for delegation (Пеньков Дмитрий Александрович, 2026-12-10)</li>
<li><code>95d2786cdd60482dcd0e1c0efad854516639a220</code> — Merge pull request #3004919 from &quot;bugfix/SRHR-2539&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-10)</li>
<li><code>b2eeca0d03458cf4a12b34d12abba5e7cc0f4900</code> — [bugfix-2538/SRHR-3921] исправление записи в бд информации о признаке менеджера (Гущина Анна Михайловна, 2026-12-11)</li>
<li><code>f2d593bd4ed76dffc094a9bdecc73b7cfbc7cb63</code> — [bugfix-2538/SRHR-3921] исправление опечатки в событии аудита (Гущина Анна Михайловна, 2026-12-11)</li>
<li><code>2554bb38d9069c10bd8da8c622dd7fdc6a677f27</code> — Merge pull request #3007031 from &quot;bugfix/SRHR-3921&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-11)</li>
<li><code>709fe6c09b517901b9d4420f74fce1292d493369</code> — [SRHR-2519] Интеграция с нотификацией (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-11)</li>
<li><code>c7a78e4c675de912fa26e2e3269baac42d023d2c</code> — [SRHR-2540] Дозаполнение справочников сервисов (Хлебников Михаил Сергеевич, 2026-12-14)</li>
<li><code>d7d0d890b23bbcea13190b6c3650b264f45cac68</code> — [SRHR-2540] Дозаполнение справочников сервисов (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-14)</li>
<li><code>d8962a71b5fa4149a1ed57b22a0edbd5fb0709a0</code> — [bugfix-2550/SRHR-3926] исправление проверки id заявки на делегирование и удаление дубликата проверки (Гущина Анна Михайловна, 2026-12-14)</li>
<li><code>c554843653f32f089755250060486aba2139b4eb</code> — Merge pull request #3014912 from &quot;bugfix/SRHR-3926&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-14)</li>
<li><code>4cd44916a2dde64944a360be83f489d858342ad9</code> — [bugfix-2553/SRHR-3928] исправление сеттинга заявки с пустым статусом, исправление бизнес-проверки на право на создание заявки на делегирование (Гущина Анна Михайловна, 2026-12-15)</li>
<li><code>e46c65c1df84c5ca24f25c9bbe5d4213832b168e</code> — Merge branch &#x27;release/9.4.0&#x27; into bugfix/SRHR-3928 (Гущина Анна Михайловна, 2026-12-15)</li>
<li><code>3fb74c14d842396fe46cf2c27651507aeffbbcd4</code> — Merge pull request #3016859 from &quot;bugfix/SRHR-3928&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-15)</li>
<li><code>2688775ab97709cd880350bafcb6fb49ce04fee0</code> — [bugfix-2554/SRHR-3929] доработка вставки информации о делегаторе, делегате и подразделениях во время вставки заявки на делегирование (Гущина Анна Михайловна, 2026-12-16)</li>
<li><code>81154ca76e329e0bbbfec3a4495d9bd68f221790</code> — [bugfix-2554/SRHR-3929] исправление некорректного http статуса при ошибке (Гущина Анна Михайловна, 2026-12-16)</li>
<li><code>6a46a2b7565d1310527687749f9c4bfcc5f90c26</code> — Merge pull request #3020424 from &quot;bugfix/SRHR-3929&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-16)</li>
<li><code>5c427b506c28098a02534889997558ce8f42ade6</code> — [SRHR-2540] Исправление URL сервисов в справочнике доступных полномочий (Хлебников Михаил Сергеевич, 2026-12-16)</li>
<li><code>0579077126bd6825bb09288f0b9d901e61129019</code> — [bugfix-2561/SRHR-3930] исправление порядка параметров в бизнес-проверке доступности полномочий для сервиса, исправление неверной последовательности в сущности (Гущина Анна Михайловна, 2026-12-16)</li>
<li><code>89a28c40ad0b2743c2a654b0a84101aa03e6aad0</code> — Merge branch &#x27;release/9.4.0&#x27; into bugfix/SRHR-3930 (Гущина Анна Михайловна, 2026-12-16)</li>
<li><code>c1e2a432e8b0c7f034c3a68ae36aca8bc85a3f21</code> — Merge pull request #3022934 from &quot;bugfix/SRHR-3930&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-16)</li>
<li><code>9e5065cd92db35f5e5251ea2af8325a3a8ac40f9</code> — [bugfix-2565/SRHR-3933] исправление прошлого неверного исправления сиквенса (в сущности используется два разных сиквенса) и явное прописание схемы в методе nextval (Гущина Анна Михайловна, 2026-12-17)</li>
<li><code>c2e473797588af591c09d75aa17064e40e9d0ec7</code> — Merge pull request #3024388 from &quot;bugfix/SRHR-3933&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-17)</li>
<li><code>c07076738e89a61b4f90dee8dde4644380e6f6e2</code> — [SRHR-3938/SRHR-2575] - доработка отправки инкремента в сап (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>020e137c76707010aba86572fa3a35e4016a1823</code> — [SRHR-3938/SRHR-2575] - доработка отправки инкремента в сап (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>7f12c95b90e02bf910e1b4608077f381b41b3361</code> — [SRHR-3934/SRHR-2572] - доработка возврата бизнес ошибок (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>5b9365f2d260e1797a24cdf6b0a9eae6e5a2e9df</code> — Merge remote-tracking branch &#x27;origin/bugfix/SRHR-3934&#x27; into bugfix/SRHR-3934 (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>17f248b9e3c0241a351320c6e83b51733df2086c</code> — Merge pull request #3028802 from &quot;bugfix/SRHR-2575&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-18)</li>
<li><code>8ecdaaae832ab6e388eb42c7c5ce8a96ad7e44c5</code> — Merge pull request #3029176 from &quot;bugfix/SRHR-3934&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-18)</li>
<li><code>09ebece58f8f99b146dde9fece5eea0743e2fffb</code> — [SRHR-2579] Исправление признака создания заявки для уведомлений (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-18)</li>
<li><code>05a1c7d27a5ad74cf98795dd7265cef928adc03f</code> — [SRHR-2580] Удаление сервиса банковских реквизитов из справочников (Хлебников Михаил Сергеевич, 2026-12-18)</li>
<li><code>2abf728fe816dbd958fa4fa913a8c44c63a12322</code> — SRHR-2577 Делегирование. Не должны выводится на фронт удаленные заявки  SRHR-2578 Некорректное наименование статуса у приостановленной заявки (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-18)</li>
<li><code>2e804168207fc7e7e863355909511919c384d00e</code> — [SRHR-3939/SRHR-2576] - некорректно конвертируется дата при отправке на фронт (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>508d659a61879a436f5fe3eeda281a8bc0f2c942</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into bugfix/SRHR-2580 (Хлебников Михаил Сергеевич, 2026-12-18)</li>
<li><code>599444d515efb88995786be62e85b4b1ae7ac877</code> — [SRHR-2578] Подключение миграции переименования статуса приостановленной заявки (Хлебников Михаил Сергеевич, 2026-12-18)</li>
<li><code>830f6cbf5a873d6f847d82adc6643adeab3f3600</code> — [SRHR-2580] Удаление сервиса банковских реквизитов из справочников (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-18)</li>
<li><code>27ea547ef2525603845b45e1031f06177acaad1f</code> — [SRHR-3940/SRHR-2584] - правка работы пейджинга и логики выбора неудаленных заявок в запросе /requests (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>f0ca5091ec14842cfcb5f493d54c2655970854cb</code> — Merge pull request #3030586 from &quot;bugfix/SRHR-2576&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-18)</li>
<li><code>e5775e4b21922a83dc27ed325eeb20afba193ef3</code> — Merge pull request #3031035 from &quot;bugfix/SRHR-2584&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-18)</li>
<li><code>41322684d3aab01745da400d132d72bacfd983c5</code> — [SRHR-2581] - актуализация данных сотрудника в запросе делегирований (Болонкин Денис Николаевич (4112287), 2026-12-21)</li>
<li><code>862906fede72eac8f44ed6ad8d5b6ee2307be95e</code> — [SRHR-3943/SRHR-2588] - Лишний атрибут created при отправке инкремента делегирований (Болонкин Денис Николаевич (4112287), 2026-12-21)</li>
<li><code>fcc1300ab606af3362276942dab9975d9b5e7ad2</code> — [bugfix-2574/SRHR-3937] исправление логики бизнес проверки дублей с активным делегированием в констексте проверки дат делегирования (Гущина Анна Михайловна, 2026-12-21)</li>
<li><code>f06c4cf0ac2f0d2759e7019a522d000179495c0a</code> — Merge pull request #3033996 from &quot;feature/SRHR-2581&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-21)</li>
<li><code>744a140533a8f67342406e49bdd56da9b5e727eb</code> — Merge pull request #3034217 from &quot;bugfix/SRHR-3943&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-21)</li>
<li><code>bfa816a9318058637619f09a7ea8c18894b668c6</code> — Merge pull request #3034554 from &quot;bugfix/SRHR-3937&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-21)</li>
<li><code>6bd155ae48ccc2e592622d1778556430183a2b4f</code> — bugfix/SRHR-2578 переимновать наимонование статусов (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
<li><code>31690235d9f1db2f4f456240aed8f251d2ff1282</code> — bugfix/SRHR-2577 не должен вохвращаться статус DELETED (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
</ul>
</details>

## srhr-ms-delegation-management-rest

- Новый: `release/9.4.0` (`10cf7008afa0`)
- Предыдущий: `master` (`661af6fc8b09`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

Предыдущая релизная ветка не найдена; сравнение выполнено с master.

**Проверка:** `WARNING`. Только в предыдущем: 2; только в новом: 59.

<details>
<summary>Коммиты предыдущего релиза, которых нет в новой истории (2)</summary>

<ul>
<li><code>fa0f3163dcf2e317feb2bf4cda8ed0a966a14d4f</code> — Initial commit</li>
<li><code>661af6fc8b0936d8eb0a53413c596244434f1ada</code> — [SRHR-3814/SRHR-2384] - основа сервисов делегирования</li>
</ul>
<p>Неповторяющиеся патчи (без merge): 1. Cherry-pick может менять SHA; расхождение истории не доказывает потерю изменения.</p>
</details>

<details>
<summary>Все коммиты нового релиза (59)</summary>

<ul>
<li><code>feb3df49b40b24e9841dcd82edb1f4623918ee63</code> — [SRHR-3814/SRHR-2384] - основа сервисов делегирования (Болонкин Денис Николаевич (4112287), 2026-10-23)</li>
<li><code>d8c4d572c0a27b166deb1057596b1284e348cec2</code> — [SRHR-3814/SRHR-2384] - основа сервисов делегирования (Болонкин Денис Николаевич (4112287), 2026-10-23)</li>
<li><code>4a28cfe588ab7cfba1ed8f80b936d3c5fd8a7fc9</code> — SRHR-2374 Реализация эндпоинта получения линейной структуры для делегирования (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-10-26)</li>
<li><code>37fdb2cd24651439da962def55a0ee361253cf61</code> — SRHR-2377 Реализация эндпоинта получения функциональной структуры в сервисе делегирование (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-10-27)</li>
<li><code>0c1092236cea55c8ce26d5ec7c4426663e190be8</code> — [feature-2372/SRHR-3821] Эндпоинт сервиса delegation-management-rest GET /delegations (Гущина Анна Михайловна, 2026-10-28)</li>
<li><code>4805c2cb3959ee4df33ef94a2bc3acc78049e2dd</code> — [SRHR-3820/2371] - реализация эндпойнта поиска сотрудников в мс delegationManagement (Болонкин Денис Николаевич (4112287), 2026-10-29)</li>
<li><code>4b17dc15ed9aaad8cf979d2cc3c5b4a4db1e014e</code> — Merge pull request #2851596 from &quot;feature/SRHR-3820&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-10-29)</li>
<li><code>35be72e1b16623f71fa618be2ba6ba9ba6168134</code> — [feature-2372, 2373, 2375, 2378/SRHR-3821] Разработка rest составляющей эндпоинтов GET /request, GET /requests, POST /request, правки GET /delegations (Гущина Анна Михайловна, 2026-10-30)</li>
<li><code>13fdeed601500830d5d32f491bdc17aa919c77c1</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3821 (Гущина Анна Михайловна, 2026-10-30)</li>
<li><code>8be22d8bf5ec0fed544406558dbe76dc94f07ed1</code> — [feature-2372, 2373, 2375, 2378/SRHR-3821] правка ошибок в дто (Гущина Анна Михайловна, 2026-10-30)</li>
<li><code>1411df783721752f45128b0af597eaca5aac6e8e</code> — [feature-2372, 2373, 2375, 2378/SRHR-3821] правка ошибок в дто и описании эндпоинта (Гущина Анна Михайловна, 2026-10-30)</li>
<li><code>391bdada754d33cd01f7c8528c46393170fbd616</code> — Merge pull request #2855555 from &quot;feature/SRHR-3821&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-10-30)</li>
<li><code>30f20896e42b25b2d91a1fe7f2c79036e22b3e1e</code> — [SRHR-2376] Реализация эндпоинта получения справочников (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-11-02)</li>
<li><code>0af91d83732b9dcf1c8f0fac0a2541cfb4671f50</code> — [feature-2403/SRHR-3835] разработка логики выборки из бд и маппинга получения делегирований по сотруднику (Гущина Анна Михайловна, 2026-11-10)</li>
<li><code>f915b82cb4cb25664c685da43190bc8e5b750e65</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3835 (Гущина Анна Михайловна, 2026-11-10)</li>
<li><code>61dc440f70183da7041521119c586ca5aa6c431b</code> — Merge pull request #2885563 from &quot;feature/SRHR-3835&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-10)</li>
<li><code>59b33494ec083cdd1435e244ce93d68ab97c6f6c</code> — Правка ошибки в хэндлере (Болонкин Денис Николаевич (4112287), 2026-11-10)</li>
<li><code>b80b6e354d3bd40040349e2c4eebbf93b2d60c6a</code> — [SRHR-2376] Исправлена сборка после изменений в srhr-mod-commons (Хлебников Михаил Сергеевич, 2026-11-11)</li>
<li><code>59ecc0c77e0f67b7f4031073772d3e3699fde1e6</code> — Merge branch &#x27;release/9.4.0&#x27; into fix/SRHR-2376 (Хлебников Михаил Сергеевич, 2026-11-11)</li>
<li><code>37687bbf3baa93e44fda7715a27385533838d126</code> — [SRHR-2376] Исправлена сборка после изменений в srhr-mod-commons (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-11-11)</li>
<li><code>6dd924fc5a2330d01b86ee350bb6b5f949227f7b</code> — [feature-2404/SRHR-3835] разработка логики выборки из бд и маппинга получения списка заявок на делегирование по сотруднику (Гущина Анна Михайловна, 2026-11-11)</li>
<li><code>f0c9c38d524728ffbabde3f26839c90a97c5ed91</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3836 (Гущина Анна Михайловна, 2026-11-11)</li>
<li><code>a23445c19973689c7374749e86d36e1eae769ad3</code> — Merge pull request #2894282 from &quot;feature/SRHR-3836&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-12)</li>
<li><code>7197ed24734f35bebef75afcc8712c0a661bf312</code> — [feature-2405/SRHR-3837] разработка выборки из бд и маппинга данных для эндпоинта получения заявки на делегирование (Гущина Анна Михайловна, 2026-11-12)</li>
<li><code>f9aa71480ae15fd4bfb60030dab96da6df0444d8</code> — Merge pull request #2899576 from &quot;feature/SRHR-3837&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-13)</li>
<li><code>3f138d6c9389b4677df5341c379da376a7eb7663</code> — [SRHR-3879/SRHR-2438] - Новый эндпойнт в мс Управление делегированием - Получение данных юзера (Болонкин Денис Николаевич (4112287), 2026-11-20)</li>
<li><code>d2de74095dcc44aab26f420c9a923e5dea63a2c5</code> — Merge pull request #2928875 from &quot;feature/SRHR-3879&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>735b60b34264acb946d6324ca37713b2dc43139d</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-20)</li>
<li><code>dd03e3a17e20b1d105d4a8e3423eefa09045ee37</code> — Merge branch &quot;release/9.4.0&quot; into &quot;feature/SRHR-3883&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>30506e609af60156fd631a7979bc8a87f84eb963</code> — Merge pull request #2931440 from &quot;feature/SRHR-3883&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>1b64e644fd8196599761b37e827780250bee2ccd</code> — [feature-2406/SRHR-3868] разработка эндпоинта сохранение заявки на делегирование и связанных с ней делегирований (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>625947af9fb872a519c669cecd6d9b6502da86b1</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3868 (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>c91c52a282f7ca00ce36905d011a86393a750e18</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-23)</li>
<li><code>d2eeb7863430e6891fae15a03c2bb7dde16731d6</code> — [SRHR-3883/SRHR-2371-2377] - Правка дто и свггера делегирования при сверке контрактов с фронтом (Болонкин Денис Николаевич (4112287), 2026-11-23)</li>
<li><code>abfe42bc0c50e03c7109b7a1c24456a18398446d</code> — Merge pull request #2935627 from &quot;feature/SRHR-3883-2&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-23)</li>
<li><code>922606044431db3bb23d226fce9a19eb098e6727</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3868 (Гущина Анна Михайловна, 2026-11-23)</li>
<li><code>ea849f89f780708adc3480d3f2ca8cc7a7d74cb4</code> — Merge pull request #2938389 from &quot;feature/SRHR-3868&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-23)</li>
<li><code>ae717f79aff385e416b9c49511a8fd956e54298f</code> — [SRHR-3889/SRHR-2474] - Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента (Болонкин Денис Николаевич (4112287), 2026-11-26)</li>
<li><code>a6fcb255b82d986ba11e1cde9a57d7fa8ed8fec6</code> — Merge pull request #2953909 from &quot;feature/SRHR-3889&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>a0234a084dc9aca683cf2408fc3e8e1b19edc0e0</code> — [feature-2467,2468/SRHR-3888] доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>6e1ccee52d75d841809c8b2be15ff583d9ee7f49</code> — Merge branch &#x27;release/9.4.0&#x27; into feature/SRHR-3888 (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>ef02b97114a43b5dc6558a1222ca836a71319ed5</code> — Merge pull request #2961605 from &quot;feature/SRHR-3888&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>3837c682ab9aeca56791edba7e3ea6d4fa3c03c4</code> — SRHR-2462/SRHR-2463 Реализовать получение линейной/функциональной организационной структуры подразделений (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-01)</li>
<li><code>abb08d5b8364c20b7b5a916d69da91e1b246f09c</code> — [SRHR-3893/SRHR-2480] - Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП (Болонкин Денис Николаевич (4112287), 2026-12-02)</li>
<li><code>a86842aed185c767fc36cfae946200e025b39421</code> — Merge pull request #2971192 from &quot;feature/SRHR-3893&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-02)</li>
<li><code>fe682298e3f60b8facc81d27ab8083fed6dddfcd</code> — [SRHR-2464/SRHR-2465/SRHR-2466] Staff search #2960420 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-02)</li>
<li><code>5b7e615eb5ff264ce4f78fd10432fb1086643573</code> — Добавление энв файла (Болонкин Денис Николаевич (4112287), 2026-12-07)</li>
<li><code>8d3fbbc59e198e15b7196e314e53e7a5e24c4d96</code> — Правка названий топиков (Болонкин Денис Николаевич (4112287), 2026-12-07)</li>
<li><code>edd54e74e72d081759c899ef43839cb62e1ba7bc</code> — Release 9.4.0 (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>d3f4ff618cbb1adca48ecb2f366847490a15b8f8</code> — [SRHR-2520-2527] - реализовать события аудита для мс delegation-management-rest (Болонкин Денис Николаевич (4112287), 2026-12-08)</li>
<li><code>f3ca0515f214da0c027187c57f1c8dbafdf93c67</code> — Merge pull request #2994068 from &quot;feature/SRHR-2520&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-08)</li>
<li><code>3c3e725f271b15efdf234649dadf41097bbc4f20</code> — added deployment.yaml (SKuvykov, 2026-12-08)</li>
<li><code>e605eeb942b7485550cc714a9e134b94613d8895</code> — bugfix/SRHR-2544 обнуляется список Подразделение организационной структуры (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-14)</li>
<li><code>3accb985d2dafd884a08ae8f3bcd713bf7c28e5d</code> — [SRHR-3938/SRHR-2575] - доработка отправки инкремента в сап (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>4d5ddb0e074a717a8deb9908c1c28b6eacea048b</code> — [SRHR-3934/SRHR-2572] - доработка возврата бизнес ошибок (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>2aecc9ecd5442cd8f75f70720264cc0fb26d2b37</code> — Merge remote-tracking branch &#x27;origin/bugfix/SRHR-3934&#x27; into bugfix/SRHR-3934 (Болонкин Денис Николаевич (4112287), 2026-12-18)</li>
<li><code>7d4d490062c308c549566dcc56437ec1bd230bd5</code> — Merge pull request #3029170 from &quot;bugfix/SRHR-3934&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-18)</li>
<li><code>17e798d7236de7dc0d8c8113f5e59a11497e5b36</code> — [SRHR-2573] Увеличение допустимой размерности поля toDate в схеме делегирования (Хлебников Михаил Сергеевич, 2026-12-21)</li>
<li><code>10cf7008afa0690dbab098a01af748b397d8ee4d</code> — [SRHR-2573] Увеличение допустимой размерности поля toDate в схеме делегирования (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
</ul>
</details>

## srhr-ms-easup-integration

- Новый: `release/9.4.0` (`eec7c614d90d`)
- Предыдущий: `release/9.3.0` (`112902e402b0`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 12.

<details>
<summary>Все коммиты нового релиза (12)</summary>

<ul>
<li><code>89931cbddc1103a9558978276e722627a28cae14</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Предварительные согласующие в пересмотре ЗП SRHR-2215, SRHR-2486: DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры аудита. SRHR-2488, SRHR-2489, SRHR-2490: preActivity и preApproval в LRList (запрос и ответ). SRHR-2487: SalarychangeInfoText.text — длина до 1000 символов. (avkornilov, 2026-11-28)</li>
<li><code>ebd6c250f06412c76aafe5b4d665f577cccdc960</code> — Merge pull request #2959616 from &quot;feat/SRHR-2215&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-30)</li>
<li><code>bf30e129da9e0959bf425f2a97e895bd189feb1a</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>7cf379d0cdcaa85841a6dd0c9afeafd54afef42e</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>bd24c7cfce0dd74f50ca25f2193ec7be3efabd3c</code> — Merge pull request #2994389 from &quot;feat/SRHR-2215&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
<li><code>6ec2be2e7b60337ab2cf47876ec78cb6d555c544</code> — Release 9.4.0 up version (Пушкарёв Николай Викторович, 2026-12-10)</li>
<li><code>397b28909adec983926269ee956909ba406dbe6f</code> — Merge branch &#x27;refs/heads/release/9.3.0&#x27; into release/9.4.0 (Пушкарёв Николай Викторович, 2026-12-10)</li>
<li><code>24ba2adb7d5c0ed2cb6402dd7005cb04c838baff</code> — Merge branch &#x27;release/9.3.0&#x27; into release/9.4.0 (avkornilov, 2026-12-10)</li>
<li><code>41afdde69f8de68a9ee0ede5d45becde91b3d350</code> — bugfix: добавил infoText параметр для sapUrlSalarychangeStaffDependencyExp (avkornilov, 2026-12-11)</li>
<li><code>ebe1aae7751e9d3dda21f27b0db91d1fa71b573c</code> — Merge pull request #3008121 from &quot;bugfix/SRHR-2543&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-11)</li>
<li><code>7b91a268aeea5528bb2fed71bafd24a9c3ce4b28</code> — bugfix: SRHR-2582 emplForm прилетает пустым в SAP (avkornilov, 2026-12-18)</li>
<li><code>eec7c614d90d46827d7a332ac224fc9981e284bd</code> — Merge pull request #3030428 from &quot;bugfix/SRHR-2582fix&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-18)</li>
</ul>
</details>

## srhr-ms-filestorage

- Новый: `release/9.4.0` (`a44c18dcb64c`)
- Предыдущий: `release/9.1.0` (`4b48c53c81a8`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 5.

<details>
<summary>Все коммиты нового релиза (5)</summary>

<ul>
<li><code>b8d5f0d4ebb986b6cdcb301fcb48e5f7564c19c5</code> — feat: SRHR-2515 Задолженность по ЗП - доработка СХК. в рамках сервиса по задолженности, необходимо доработать filestorage в части выбора специального ТУЗа в случае, если запрос идет из сервиса задолженность. #2983170 (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-04)</li>
<li><code>879f8f16afb470a7d50054a99bab22091672142b</code> — [SRHR-2454] Add folder header #2985371 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-07)</li>
<li><code>c476d7b1ae1380df568c9edd5e1e47e98a461478</code> — release 9.4.0 up version (Пушкарёв Николай Викторович, 2026-12-10)</li>
<li><code>7bc526d05bab0fd889e538b8ddde3adaa87696cd</code> — [SRHR-2583] Deserialization issues (Пеньков Дмитрий Александрович, 2026-12-18)</li>
<li><code>a44c18dcb64ceeaf2759b2dea0e24e570e991803</code> — Merge pull request #3030189 from &quot;bugfix/SRHR-2583&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-18)</li>
</ul>
</details>

## srhr-ms-master-data-integration

- Новый: `release/9.4.0` (`57a829f30011`)
- Предыдущий: `release/9.3.0` (`685dd506626a`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 25.

<details>
<summary>Все коммиты нового релиза (25)</summary>

<ul>
<li><code>da4d43a91afc1d724cc3e9f199ff9c8aceea5a24</code> — feat: SRHR-2415 Изменение эндпоинта получения данных о сотруднике #2959028 (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-27)</li>
<li><code>d37041c7ff8be0c0813d32376886e4f0bd5014a7</code> — Merge pull request #2959085 from &quot;feat/SRHR-2415-9.4&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-27)</li>
<li><code>081b7a545e526d3a9a1af4db7a5f2c3c22883815</code> — fix: SRHR-2483 Пустой список от SAP PO (value: [&quot;&quot;]) читается как пустой список (avkornilov, 2026-11-30)</li>
<li><code>27b68701d1ed6762ea4524662cc9ee6f0f64517e</code> — Merge pull request #2960512 from &quot;fix/SRHR-2483-empty-value-9.4&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-30)</li>
<li><code>238563af35080e1d98d97a0c32c9eeae1476703a</code> — [SRHR-3893/SRHR-2480] - Реализовать формирование и отправку инкремента заявок на делегирование в ЕАСУП (Болонкин Денис Николаевич (4112287), 2026-12-01)</li>
<li><code>a6f2aee76e52852306334a1d551212ef793de5eb</code> — Merge pull request #2968572 from &quot;feature/SRHR-3893&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-02)</li>
<li><code>f8d93375995527d35e342018579524ce23fc61c8</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 бизнес слой по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-01)</li>
<li><code>261be5da66b984ae21a26ab0a728c04377c28d8c</code> — Merge pull request #2969288 from &quot;feat/SRHR-2445-salaryDebt&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>48c11ab900b924d2d709d1ff1c15c9ef4f5ba873</code> — feat: SRHR-2516 Задолженность по ЗП - Доработка получения списка заявок #2979553 (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>5567f14ad99c362952b10ab8661bf967ab4770a5</code> — Merge branch &#x27;refs/heads/release/9.3.0&#x27; into release/9.4.0 (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>d1aea9af000b8d12bb8d66079948a89db9f28a93</code> — [SRHR-2452] Get req file info #2985271 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-07)</li>
<li><code>b4dc5d919e18e371fc4862ca875b11ffc1c7f6d2</code> — release 9.4.0 ENV (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>c411d51c64d4c8293cd870d4339f60894d322356</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into release/9.4.0 (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>d25eb36d3bb0054ba864dd6dabac8fd558980f47</code> — [SRHR-2452] Add fileInfo SAP PO URL (Пеньков Дмитрий Александрович, 2026-12-08)</li>
<li><code>77fce4e725d9be94e53f66ad5c3fffd1e10d6013</code> — fix: SRHR-2541 Дефолты для Задолженочто по ЗП (avkornilov, 2026-12-10)</li>
<li><code>be1fc9155156d8b66ee11588d9df7b0cf97d8efd</code> — Merge pull request #3005303 from &quot;fix/SRHR-2541&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-10)</li>
<li><code>1e29b60993387f6579fccd01ef66cb3345d736db</code> — fix: SRHR-2545 Дефект по задаче &quot;Задолженочто по ЗП&quot; - правки квери параметров SPO (avkornilov, 2026-12-14)</li>
<li><code>8172f846898e7bfc6a888f28ac163b5c30809200</code> — Merge pull request #3013407 from &quot;bugfix/2545&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-14)</li>
<li><code>0842ac6e6852fdb4515ed2a7ae75dfde585729a7</code> — fix: SRHR-2545 Добавил  ACCEPT_EMPTY_STRING_AS_NULL_OBJECT при порсинте ответа от SPO (avkornilov, 2026-12-15)</li>
<li><code>298c6b670e79c21508437e024546b9f647528b6d</code> — Merge pull request #3018870 from &quot;bugfix/SRHR-2545&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-15)</li>
<li><code>1ea1f8743e3aaebf26480f6116e0ebd07cf56000</code> — bugfix: добавил infoText параметр для sapUrlSalarychangeStaffDependencyExp (avkornilov, 2026-12-15)</li>
<li><code>d740c060934acff4268925823a6f67bd242f664d</code> — fix: SRHR-2557 Фикс для серч параметров (avkornilov, 2026-12-16)</li>
<li><code>9aee69363cfc499ce08dd605f5bf23f9fb689c0d</code> — fix: SRHR-2557 Поправил тест (avkornilov, 2026-12-16)</li>
<li><code>d76bf1583d7775260b8f16b778db025bae8eae16</code> — [CCSR-2951] Extend params in getting file info (Пеньков Дмитрий Александрович, 2026-12-21)</li>
<li><code>57a829f300113b8cdfcb9d5e53fb587d95e3fb85</code> — Merge pull request #3035766 from &quot;feature/CSSR-2951&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
</ul>
</details>

## srhr-ms-notification-integration

- Новый: `release/9.4.0` (`0a485e19181c`)
- Предыдущий: `не найден`
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0-SNAPSHOT`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

Нет предыдущей релизной ветки и ветки master. Укажите previous.

## srhr-ms-requisition

- Новый: `release/9.4.0` (`35fbf3772358`)
- Предыдущий: `release/9.2.0` (`5a0e05da6ec5`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 3.

<details>
<summary>Все коммиты нового релиза (3)</summary>

<ul>
<li><code>f99766b4617f7fe058b15d0dfb0be6f74ac633b3</code> — Повышение версии релиза (Болонкин Денис Николаевич (4112287), 2026-12-14)</li>
<li><code>170c663891c8ba33f034673c0ebb1ee0a9e593a8</code> — [SRHR-3923/SRHR-2546] - подключение лкр к делегированию (Болонкин Денис Николаевич (4112287), 2026-12-15)</li>
<li><code>35fbf3772358255289dc0e79834ebc125565aeec</code> — Merge pull request #3016810 from &quot;feature/SRHR-2546&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-15)</li>
</ul>
</details>

## srhr-ms-salary-debt

- Новый: `release/9.4.0` (`04994aca6723`)
- Предыдущий: `master` (`a137f9dbe501`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

Предыдущая релизная ветка не найдена; сравнение выполнено с master.

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 24.

<details>
<summary>Все коммиты нового релиза (24)</summary>

<ul>
<li><code>65270f5302c940590031f25b730b34fa6f15b80e</code> — feat: SRHR-2445 Получение данных о сотруднике (avkornilov, 2026-11-25)</li>
<li><code>06d2f4e9fea61cda575b979437d722d83393c369</code> — feat: SRHR-2445 Аудит (avkornilov, 2026-11-26)</li>
<li><code>343528b5f51c2ebf53758f2b85246db9efaefa0c</code> — Merge pull request #2944669 from &quot;feat/SRHR-2445&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-26)</li>
<li><code>03530211e53b2789c78bec72445e5da209dadffe</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 бизнес слой по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-01)</li>
<li><code>197a4eb1d6ce3d952795ed929b202dc21a8825d8</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 бизнес слой по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-02)</li>
<li><code>b8567bfb6f3ff38c22ddf2f6744414f09ef01802</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 бизнес слой по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-03)</li>
<li><code>f165bd3c430c7af063b59a1a9339a3d06ae7f316</code> — Merge pull request #2969285 from &quot;feat/SRHR-2445-salaryDebt&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>f7e2eabe6b0d40227b1523681ea81a3e8d0250d0</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 добавил env по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-03)</li>
<li><code>57584a367405d5262f173baa47aa61da5d3c6c4b</code> — Merge pull request #2976181 from &quot;feat/addEnv&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>50d13bc03e8fecc62f401b84fcfb1f81164f8193</code> — feat: SRHR-2516 Задолженность по ЗП - Доработка получения списка заявок (avkornilov, 2026-12-03)</li>
<li><code>8c4c121d1d8afe801cea808e95e72429208e9c81</code> — Merge pull request #2979557 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>7777641e70816c9ba6949c4c00ed6f87e8b28480</code> — [SRHR-2452/SRHR-2453/SRHR-2454] Работа с файлами заявок #2985373 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-07)</li>
<li><code>07eb19b6e321d5912c85c1f59bf9414dd7ec83bb</code> — Правка опечатки в энве (Болонкин Денис Николаевич (4112287), 2026-12-08)</li>
<li><code>d5911178c020ab5bcf2c19dd30fbd11c253c92ee</code> — added deployment.yaml (SKuvykov, 2026-12-08)</li>
<li><code>341da2565252f3277d7e1b6056dcdd202aa19557</code> — fix: SRHR-2557 Сделал bankdetails объектом (avkornilov, 2026-12-15)</li>
<li><code>4cf1ec19576ed17bc94583bc6d54770f791b42ba</code> — Merge pull request #3021260 from &quot;bugfix/SRHR-2557&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-16)</li>
<li><code>e844bab80028521dd1680571e80f2aa85efa5cc0</code> — [SRHR-2567] Download req file using DUO tuz (Пеньков Дмитрий Александрович, 2026-12-17)</li>
<li><code>825e45dc62bed82c0faf1b475c661064b1f1c2e5</code> — Merge pull request #3025163 from &quot;bugfix/SRHR-2567&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-17)</li>
<li><code>c87d73058aacdb1a32b12e530bcdd16532bb15b9</code> — [SRHR-2583] Add logs for filestorage integration (Пеньков Дмитрий Александрович, 2026-12-18)</li>
<li><code>86ef66c046941c221d9a1f48090174392a0d5f18</code> — Merge pull request #3030192 from &quot;bugfix/SRHR-2583&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-18)</li>
<li><code>353d87bc5c30c2a07238d534bb31f52a3f7a9d5e</code> — [SRHR-2583] Get rid of prefix added by filestorage (Пеньков Дмитрий Александрович, 2026-12-21)</li>
<li><code>3d980bd241d8729da3bdabc0106421f3449f5cd7</code> — Merge pull request #3034976 from &quot;bugfix/SRHR-2583&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
<li><code>ef478a8e30fc53f2525fb579394ae035c5a73139</code> — [CCSR-2951] Extend params in getting file info (Пеньков Дмитрий Александрович, 2026-12-21)</li>
<li><code>04994aca672387615356facde669f82b166eabaa</code> — Merge pull request #3035763 from &quot;feature/CSSR-2951&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
</ul>
</details>

## srhr-ms-salary-debt-rest

- Новый: `release/9.4.0` (`d02ea3acdd05`)
- Предыдущий: `master` (`ec6eff0c2975`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

Предыдущая релизная ветка не найдена; сравнение выполнено с master.

**Проверка:** `CHECK_HISTORY`. Только в предыдущем: 1; только в новом: 27.

<details>
<summary>Коммиты предыдущего релиза, которых нет в новой истории (1)</summary>

<ul>
<li><code>ec6eff0c2975fc0a6f965c9695121d6d76d3861b</code> — Merge pull request #2940772 from &quot;release/9.4.0&quot; into &quot;master&quot;</li>
</ul>
<p>Неповторяющиеся патчи (без merge): 0. Cherry-pick может менять SHA; расхождение истории не доказывает потерю изменения.</p>
</details>

<details>
<summary>Все коммиты нового релиза (27)</summary>

<ul>
<li><code>a12d2eee307aff4c5161a0fb8c476f59eaf89b51</code> — feat: SRHR-2445 Получение данных о сотруднике (avkornilov, 2026-11-25)</li>
<li><code>74b74a1f9b87dea101bb3b91af6d1abb88cec4b1</code> — feat: SRHR-2445 Аудит (avkornilov, 2026-11-26)</li>
<li><code>54b1822501f18f616d576e69ca6e1ccb3e75f5e9</code> — Merge pull request #2944670 from &quot;feat/SRHR-2445&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-26)</li>
<li><code>5165eca1e97766cc0f3e829d7c4db5af55c8601a</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-11-30)</li>
<li><code>8376b33ed297bfd7805e1832273c53c17fbed55b</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-11-30)</li>
<li><code>4c3c3556120caac670effb3cd9e74859d8df7e34</code> — Revert &quot;feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot;&quot; (avkornilov, 2026-11-30)</li>
<li><code>bca6cfd16818db859dcdeae6d8db0a8fe42cbc03</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  Ресты и mod-commons по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-01)</li>
<li><code>556c9878e2f9579b5071ac27d8f2e65968b7cf2a</code> — Merge pull request #2964181 from &quot;feat/SRHR-2445-salaryDebt&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-01)</li>
<li><code>af38d6be0479cf719db8e259c3289ee79a13869b</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 добавил env по задаче &quot;Задолженность по ЗП&quot; (avkornilov, 2026-12-03)</li>
<li><code>adffe9d04604a8fe88adaa9914e5c3a2a19c183f</code> — Merge pull request #2976184 from &quot;feat/addEnv&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>782ea685ab040307aa5bcf8853579c163b952cf6</code> — feat: SRHR-2516 Задолженность по ЗП - Доработка получения списка заявок (avkornilov, 2026-12-03)</li>
<li><code>b0cf17c28ef0b81e8d65d39fd0b78a806f8378bc</code> — Merge pull request #2979550 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>5d70755d6c84d749c836b7accd80c3d63c42ecd6</code> — feat: SRHR-2445 Задолженность по ЗП - лимиты (avkornilov, 2026-12-04)</li>
<li><code>9098bc9135c08abcc4fa4d09f7baaf7349689c35</code> — [SRHR-2452 SRHR-2453 SRHR-2454]  Работа с файлами заявок #2981389 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-07)</li>
<li><code>97aab3883fed31deac2267a6374c28a7a2e1dfe6</code> — Update release version (Пеньков Дмитрий Александрович, 2026-12-07)</li>
<li><code>abd1dc77830c2ba47f83dd24ceb2929b35290057</code> — added deployment.yaml (SKuvykov, 2026-12-08)</li>
<li><code>a06b0b4853bbb4cfcfd5b0ab26e48251964ae74f</code> — added deployment.yaml (SKuvykov, 2026-12-08)</li>
<li><code>77fb5ff8cc0b58df9e35bc2f4428e4b37b2c117c</code> — fix: SRHR-2551 Увеличили максимальную длину filter параметра (avkornilov, 2026-12-14)</li>
<li><code>1a41b8aec20e2fac9eddd7e964b6d4ca03f56d83</code> — Merge pull request #3014378 from &quot;bugfix/SRHR-2551&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-14)</li>
<li><code>2bdca6b97f56fc48ff5a2799bb9249fcfba174f3</code> — fix: SRHR-2557 Сделал bankdetails объектом (avkornilov, 2026-12-15)</li>
<li><code>a23fc3db86d277d663bbc3b08056f41aad36b648</code> — fix: SRHR-2557 Сделал bankdetails объектом (avkornilov, 2026-12-15)</li>
<li><code>fc17ada8c33fb6814c2aae2ee9b83ab5b8e56053</code> — Merge pull request #3019471 from &quot;bugfix/SRHR-2557&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-16)</li>
<li><code>471f3f43e92a3f181672acfd4f751c8fc369f2f4</code> — [SRHR-2583] Save request file id in proper param (Пеньков Дмитрий Александрович, 2026-12-21)</li>
<li><code>d2aad2947dbcd395df6aca6477643e8a67f960d3</code> — Merge pull request #3034525 from &quot;bugfix/SRHR-2583&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
<li><code>f498308bcf5ea4be37177cc0fd010f7ec0389b80</code> — [CCSR-2951] Extend params in getting file info (Пеньков Дмитрий Александрович, 2026-12-21)</li>
<li><code>c5ff2f40dc81ca2c1ccc2892c2a0959239ed963f</code> — [CCSR-2951] Extend params in getting file info (Пеньков Дмитрий Александрович, 2026-12-21)</li>
<li><code>d02ea3acdd0538e47ad2bb98b7be9fd6006bf665</code> — Merge pull request #3035760 from &quot;feature/CSSR-2951&quot; into &quot;release/9.4.0&quot; (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-21)</li>
</ul>
</details>

## srhr-ms-salarychange

- Новый: `release/9.4.0` (`8dce9c977beb`)
- Предыдущий: `release/9.3.0` (`24682fd564ac`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 9.

<details>
<summary>Все коммиты нового релиза (9)</summary>

<ul>
<li><code>a85ce1d380cfbea2c96da98344290ca31ef32168</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Предварительные согласующие в пересмотре ЗП SRHR-2215, SRHR-2486: DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры аудита. SRHR-2488, SRHR-2489, SRHR-2490: preActivity и preApproval в LRList (запрос и ответ). SRHR-2487: SalarychangeInfoText.text — длина до 1000 символов. (avkornilov, 2026-11-29)</li>
<li><code>f25080fd8fb4c8c60a43021b95351a3a1d0ef0e9</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Тесты (avkornilov, 2026-11-29)</li>
<li><code>d5afeb2c3f24058fda15befcb4510d78b1b84d1c</code> — Merge pull request #2959732 from &quot;feat/SRHR-2215&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-30)</li>
<li><code>575977e77ae9487d5c886d05e79c771367ff6d31</code> — feat: Обновил версию релиза 9.4.0 (avkornilov, 2026-12-07)</li>
<li><code>3ee22ebaf0f5a739bb87515f63ac66a607f44f88</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>6491e0ad740a4527095426ceb4e78d2e7bd289e7</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>3abb3f7eea055fcc91a101d62cf2e1fc661152ad</code> — Revert &quot;feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов&quot; (avkornilov, 2026-12-08)</li>
<li><code>f83c1cf5600e877c61fe8417ed1942e3469ec330</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>8dce9c977bebadbf5c578599b071c9896dab84df</code> — Merge pull request #2994441 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
</ul>
</details>

## srhr-ms-salarychange-rest

- Новый: `release/9.4.0` (`23c8c8b4a9e6`)
- Предыдущий: `release/9.3.0` (`5602ee62ec36`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 12.

<details>
<summary>Все коммиты нового релиза (12)</summary>

<ul>
<li><code>b3458c0dacd71d7a9e500a44552a6db0b1404637</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Предварительные согласующие в пересмотре ЗП SRHR-2215, SRHR-2486: DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры аудита. SRHR-2488, SRHR-2489, SRHR-2490: preActivity и preApproval в LRList (запрос и ответ). SRHR-2487: SalarychangeInfoText.text — длина до 1000 символов. (avkornilov, 2026-11-29)</li>
<li><code>2df66c6a2099534425670b7686deca595e21047b</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Тесты (avkornilov, 2026-11-29)</li>
<li><code>6511c65f8c22c310ad4f912f08431535fb9147b4</code> — Merge pull request #2959822 from &quot;feat/SRHR-2215&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-30)</li>
<li><code>03916dde0dd40b5082588335ff650ec619d7aebf</code> — feat: Обновил версию релиза 9.4.0 (avkornilov, 2026-12-07)</li>
<li><code>d5e2c44d4ec0ff69f1d6dde85d3a96537c1a33c5</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>c243d60be0da301c921c76c61f6c55059a688f1c</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>6a8bd4103907f7a69f6c9105047401ec755cdcde</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>a22a858a91aca6049d9eeb0e102d9fc7bef56a3b</code> — Revert &quot;feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов&quot; (avkornilov, 2026-12-08)</li>
<li><code>a447eb115f06f5be10895e4f96c785eeff0ba832</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>17ff9a33a69e95e5c9ff138d89530d7a62946b09</code> — Revert &quot;feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов&quot; (avkornilov, 2026-12-08)</li>
<li><code>095d507046014a68bd1a2fa482a4b6052a79a0bf</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>23c8c8b4a9e686e1e9f62e756724de7dcce72d79</code> — Merge pull request #2994434 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
</ul>
</details>

## srhr-ms-sys-delegation

- Новый: `release/9.4.0` (`108bb437789c`)
- Предыдущий: `release/9.2.0` (`c7f328ab4a35`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 29.

<details>
<summary>Все коммиты нового релиза (29)</summary>

<ul>
<li><code>145e7c1f8ba6b97e1afb3ce79865d3965e371dfe</code> — Поднятие версии релиза (Болонкин Денис Николаевич (4112287), 2026-11-02)</li>
<li><code>9ebb310efdf698bb3aa73b3ffb70d2b8c5030240</code> — [SRHR-3833/2393] - Реализация структуры данных и миграция для микросервиса srhr-ms-sys-delegation (Болонкин Денис Николаевич (4112287), 2026-11-02)</li>
<li><code>46f094e335012efdabee4644b81ba89cd0a28f50</code> — [SRHR-3833/2393] - Правки по ревью (Болонкин Денис Николаевич (4112287), 2026-11-02)</li>
<li><code>33e00d6b773b46d2738716bef6ee7fdee19eb042</code> — Merge pull request #2862533 from &quot;feature/SRHR-3833&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-02)</li>
<li><code>d8b557acf6f48344c095a1a991bbc511b9854098</code> — [SRHR-3855/2379] - Реализация получения делегирования в системном микросервисе (Болонкин Денис Николаевич (4112287), 2026-11-05)</li>
<li><code>3e59a0d94c8eef8125e959d0d1a57070df67dec2</code> — [SRHR-3855/2379] - Правки по замечаниям на ревью (Болонкин Денис Николаевич (4112287), 2026-11-06)</li>
<li><code>d054427e67aae8821f9825d4483ab4d6dc256485</code> — Merge pull request #2872416 from &quot;feature/SRHR-3855&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-06)</li>
<li><code>6755245a53ddaf92ec64a37e41a0c207d2c71d3c</code> — [SRHR-3859/2382] - реализовать эндпойнт сохранения и редактирования делегирования (Болонкин Денис Николаевич (4112287), 2026-11-06)</li>
<li><code>667088702bea5237a23816bd297895293db1aeb0</code> — Merge pull request #2878239 from &quot;feature/SRHR-3859&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-10)</li>
<li><code>7091f8d89ff15b3383ab2e8c6dd0420e4285fa75</code> — [feature-2467,2468/SRHR-3888] доработка структуры хранения делегирований в delegation-management и sys-delegation + общая стабилизация (Гущина Анна Михайловна, 2026-11-30)</li>
<li><code>ee307cfe52c8fbb39cbc803170ec96ed2e9cc1dd</code> — Merge pull request #2961595 from &quot;feature/SRHR-3888&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>fe8063e3293706cf1de9b8c14aa9e5f68e903afa</code> — [SRHR-3897/SRHR-2482] - Реализовать обработку кадровых событий (Болонкин Денис Николаевич (4112287), 2026-12-04)</li>
<li><code>bed02ba043f7069ba1ce62f756f6e3d975c8ac0f</code> — Merge pull request #2983069 from &quot;feature/SRHR-3897&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-04)</li>
<li><code>631969af42aba76294659684d68e6305c647b76d</code> — [feature-2479/SRHR-3899] отправка данных по делегированию через Kafka (Гущина Анна Михайловна, 2026-12-07)</li>
<li><code>8d02bad776b10605377a3e083c752900128a76b1</code> — Merge pull request #2986403 from &quot;feature/SRHR-3899&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-07)</li>
<li><code>fa06561f5f630513b2e48431161c69515dedf656</code> — Правка энв файлов + опечаток в названии энв (Болонкин Денис Николаевич (4112287), 2026-12-07)</li>
<li><code>d540efe21f55ee71ccef83ab4a321fe7e411d871</code> — Release 9.4.0 (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>cc9aec56b5999c9e66d0fcd2b79fa4cd496dce22</code> — Правка названия топиков (Болонкин Денис Николаевич (4112287), 2026-12-08)</li>
<li><code>4b997bdc2b09224c710fa596c745cddf839fdffd</code> — Merge remote-tracking branch &#x27;origin/release/9.4.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-12-08)</li>
<li><code>e548999374e354b6f5a09c1c87610decde02a49c</code> — fix deployment (Кувыков Станислав Владмирович (4118340) - ООО &quot;ГК Иннотех, 2026-12-09)</li>
<li><code>0cd4eebc8498a438999313222bc0c2df83fc82dd</code> — [SRHR-2519] Интеграция с нотификацией (Хлебников Михаил Сергеевич (4090901) - ООО &quot;ГК Иннотех, 2026-12-11)</li>
<li><code>a702ade9cb25d18c73a626d58a4b6e801000763e</code> — [SRHR-3923/SRHR-2546] - подключение лкр к делегированию (Болонкин Денис Николаевич (4112287), 2026-12-15)</li>
<li><code>d91a638f484362e07305806fc590cf0641a41acf</code> — Merge pull request #3016812 from &quot;feature/SRHR-2546&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-15)</li>
<li><code>e828071604df564f7651817541b871614ad603e3</code> — [bugfix-2571/SRHR-3935] исправление ошибки маппинга сообщения из кафки + переделка индексов без ограничения unique (Гущина Анна Михайловна, 2026-12-18)</li>
<li><code>20dd59a94a66c272fd5d16c873340a7ade15464f</code> — Merge pull request #3028643 from &quot;bugfix/SRHR-3935&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-18)</li>
<li><code>75e1f0286ef96c456e283218fc0306073df35c38</code> — [SRHR-3941/SRHR-2586] - правка условий обновления даты окончания заявок при обработке кадровых событий (Болонкин Денис Николаевич (4112287), 2026-12-21)</li>
<li><code>375c53eb1f6bdde6db64c8b9ad0c30b32f063eca</code> — Merge pull request #3033130 from &quot;bugfix/SRHR-3941&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-21)</li>
<li><code>758ea6fac57ec9d2c927b9913804bc5b04bcbcf3</code> — [SRHR-3941/SRHR-2586] - правка условий обновления даты окончания заявок при обработке кадровых событий (Болонкин Денис Николаевич (4112287), 2026-12-21)</li>
<li><code>108bb437789ca56ac702710320563e35795b1cca</code> — Merge pull request #3033700 from &quot;bugfix/SRHR-3941&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-21)</li>
</ul>
</details>

## srhr-ms-sys-housekeep

- Новый: `release/9.4.0` (`29fa2a5e9eb3`)
- Предыдущий: `release/8.2.0` (`14b94e3419ae`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 5.

<details>
<summary>Все коммиты нового релиза (5)</summary>

<ul>
<li><code>8f2ec6c1401cd7a5bf22f45fbea7986b8c3ec59d</code> — feat: SRHR-2444 srhr-ms-salary-debt Подключить хаускипинг (avkornilov, 2026-12-03)</li>
<li><code>c2698cc6e60f4b590fe17c87e8f99b90088fd41c</code> — feat: SRHR-2444 srhr-ms-salary-debt Подключить хаускипинг (avkornilov, 2026-12-03)</li>
<li><code>d0bbd352d63c78b2e02fd9861e95c3f3d2213081</code> — Merge pull request #2976423 from &quot;feat/SRHR-2444-housekeep&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>6217bb9c5126316c36256315ccdddb1109888228</code> — fix deployment (Кувыков Станислав Владмирович (4118340) - ООО &quot;ГК Иннотех, 2026-12-09)</li>
<li><code>29fa2a5e9eb35ec215bcf75cd69cbdb2e1c5ec7c</code> — release 9.4.0 up version commons (Пушкарёв Николай Викторович, 2026-12-10)</li>
</ul>
</details>

## srhr-ms-sys-org-structure

- Новый: `release/9.4.0` (`166d03617d98`)
- Предыдущий: `master` (`7d3c2ee80001`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

Предыдущая релизная ветка не найдена; сравнение выполнено с master.

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 12.

<details>
<summary>Все коммиты нового релиза (12)</summary>

<ul>
<li><code>0fc199fb8c9334735df24d5f7bc03d0bb03344b1</code> — SRHR-2394 Реализация базового микросервиса srhr-ms-sys-org-structure и интерфейса (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-10-30)</li>
<li><code>000b3ae28ecda94ab0911f7ff07736bc28a99f7f</code> — SRHR-2380 Реализовать получение организационной структуры в srhr-ms-sys-org-structure (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-11-02)</li>
<li><code>65ad282f3b1bc5388eb4a73a40aeeefbc4bd2809</code> — SRHR-2381 Получение линейной организационный структуры подразделений (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-11-06)</li>
<li><code>92a2f308564f81cc58403ca6203df8a7501fe8f3</code> — feature/SRHR-2381 (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-11-06)</li>
<li><code>c01428d3055be07c1f343641f93d408c31f7212c</code> — SRHR-2462/SRHR-2463 Реализовать получение линейной/функциональной организационной структуры подразделений (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-01)</li>
<li><code>304dcefc675bfe3d9843051df6980fe52186d20c</code> — SRHR-2394 Реализация базового микросервиса srhr-ms-sys-org-structure и интерфейса (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>6fd510449f9f0298dfaca5cf40a473e62ab794e6</code> — release 9.4.0 (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>fc32ee2bc6b022f0481ddcb156304b61f479d3a7</code> — added deployment (SKuvykov, 2026-12-08)</li>
<li><code>4e97fdd58680f7f011f90572b195e6b07ca9edf7</code> — SRHR-2533 добавлен audit (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
<li><code>ad055b38d6dfa6fecbc0d338e2b7d21d45ee3058</code> — SRHR-2533 добавлен audit (Пушкарёв Николай Викторович (4119462) - ООО &quot;ГК Иннотех, 2026-12-09)</li>
<li><code>310d16c1915704406233b7ef98fd465fd0645314</code> — Release 9.4.0 fix config (Пушкарёв Николай Викторович, 2026-12-09)</li>
<li><code>166d03617d9883aa01987ce55066e41b0bb780be</code> — Release 9.4.0 fix audit (Пушкарёв Николай Викторович, 2026-12-09)</li>
</ul>
</details>

## srhr-ms-sys-staff-info

- Новый: `release/9.4.0` (`80acebd6acf6`)
- Предыдущий: `release/9.3.0` (`d319a379f6f8`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `9.4.0`
- srhr-mod-commons.version: `9.4.0-SNAPSHOT`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 20.

<details>
<summary>Все коммиты нового релиза (20)</summary>

<ul>
<li><code>f9f714124dcc42945b2cdfe4c39e273939eee1e2</code> — Поднятие версии релиза (Болонкин Денис Николаевич (4112287), 2026-11-18)</li>
<li><code>d6d71d41960a6f2ea7f82614835788d21297b427</code> — [SRHR-3879/SRHR-2438] - Новый эндпойнт в мс Управление делегированием - Получение данных юзера (Болонкин Денис Николаевич (4112287), 2026-11-20)</li>
<li><code>b307d5e318e7df66dd19543bc554bc8cdfe384b9</code> — Merge pull request #2928869 from &quot;feature/SRHR-3879&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-20)</li>
<li><code>27573dc99cc4b73d713aa574cfcf9a1acbb4ca51</code> — [SRHR-3882/SRHR-2433,2434] - Использование справочника альтернативных значений UnitTypeDesc в srhr-ms-sys-staff-info (Болонкин Денис Николаевич (4112287), 2026-11-23)</li>
<li><code>7076ad8d16d9c11ef556165e45f81f7d09eb372b</code> — Merge pull request #2937062 from &quot;feature/SRHR-3882&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-24)</li>
<li><code>8f55a5a72a690da110217f55ade292bb434b3747</code> — feat: SRHR-2445 Получение данных о сотруднике и фиксы (avkornilov, 2026-11-24)</li>
<li><code>c72d1280446c161c99b430b44d130129aeb18d46</code> — Merge pull request #2944416 from &quot;feat/SRHR-2445&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-26)</li>
<li><code>5e49ba0771ee67e5fc13abace3763d70eca2c7c5</code> — [SRHR-3889/SRHR-2474] - Добавление новых полей в фронт-контрактах делегирования + Доработка sys-staff для хранения и возврата атрибутов департамента (Болонкин Денис Николаевич (4112287), 2026-11-26)</li>
<li><code>ce63d47ba2db678a5b7d8dd9c30f072533303ed9</code> — Merge branch &quot;release/9.4.0&quot; into &quot;feature/SRHR-3889&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-26)</li>
<li><code>f7de224fc3ba49a217ab1679117691ef996fcdc3</code> — Merge pull request #2953906 from &quot;feature/SRHR-3889&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-11-30)</li>
<li><code>7468687663c99bad66f67fa409181fc99a980512</code> — [SRHR-2464 / SRHR-2465 / SRHR-2466] Staff search #2964084 (Пеньков Дмитрий Александрович (4117947) - ООО &quot;ГК Иннотех, 2026-12-02)</li>
<li><code>65ee0cc6659681ab32dc8c3a333c84c7b03034d3</code> — Merge branch &#x27;refs/heads/release/9.3.0&#x27; into release/9.4.0 (Пушкарёв Николай Викторович, 2026-12-07)</li>
<li><code>5d20ce96b904c874909311028aa5e9cba3e1041c</code> — Merge branch &#x27;release/9.3.0&#x27; into release/9.4.0 (Болонкин Денис Николаевич (4112287), 2026-12-08)</li>
<li><code>e71c1f76b13c554c595e3cbb8e0eaded3cbab1dc</code> — [SRHR-3920/SRHR-2537] - правка, что не сеттился адлогин при первом вызове инфо по юзеру (Болонкин Денис Николаевич (4112287), 2026-12-10)</li>
<li><code>e22d800be0a159624781600564d15e102fbca0e6</code> — Merge pull request #3004406 from &quot;bugfix/SRHR-2537&quot; into &quot;release/9.4.0&quot; (Болонкин Денис Николаевич (4112287) - ООО «НТ Разработки», 2026-12-10)</li>
<li><code>5971f03fb38caee7bf9db073ee9faba895f6e732</code> — [bugfix-2538/SRHR-3921] исправление записи в бд информации о признаке менеджера (Гущина Анна Михайловна, 2026-12-11)</li>
<li><code>5abb3dd742dd98d1d9816ca184abe973ea0875e8</code> — Merge pull request #3007037 from &quot;bugfix/SRHR-3921&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-11)</li>
<li><code>23dfb11e995bdeea60755e6bb2e0c6017a6eaaf2</code> — [bugfix-2549/SRHR-3924] исправление сеттинга признака менеджера при отсутствии сотрудника в БД (Гущина Анна Михайловна, 2026-12-14)</li>
<li><code>95533416ea11223303d2335f8c946fe74c1a023b</code> — Merge pull request #3014539 from &quot;bugfix/SRHR-3924&quot; into &quot;release/9.4.0&quot; (Гущина Анна Михайловна (4122431) - ООО «НТ Разработки», 2026-12-14)</li>
<li><code>80acebd6acf68b8b7ee0ca8db8b749f8b3ebc11b</code> — [SRHR-2579] Добавление поля email для сервиса DELEGMANAGEMENT (Хлебников Михаил Сергеевич, 2026-12-18)</li>
</ul>
</details>

## srhr-swaggers

- Новый: `release/9.4.0` (`4b5ecbcf24b8`)
- Предыдущий: `release/9.3.0` (`6a8350d7f7d6`)
- Версия из ветки: `9.4.0`; из корневого pom.xml: `не определена`
- srhr-mod-commons.version: `не определена`

**Проверка:** `OK`. Только в предыдущем: 0; только в новом: 23.

<details>
<summary>Все коммиты нового релиза (23)</summary>

<ul>
<li><code>9d6557e094672d56b7c97d929c8d25758f2a3967</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Предварительные согласующие в пересмотре ЗП SRHR-2215, SRHR-2486: DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры аудита. SRHR-2488, SRHR-2489, SRHR-2490: preActivity и preApproval в LRList (запрос и ответ). SRHR-2487: SalarychangeInfoText.text — длина до 1000 символов. (avkornilov, 2026-11-28)</li>
<li><code>7c66e8967442e1a5feeb99c6a39f9b15ebb4d744</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  спека по Задолженность по ЗП (avkornilov, 2026-11-29)</li>
<li><code>9de07974b3852b268fcf56a38acd7a08783673ca</code> — feat: SRHR-2215 SRHR-2486 SRHR-2487 SRHR-2488 SRHR-2489 SRHR-2490 Предварительные согласующие в пересмотре ЗП SRHR-2215, SRHR-2486: DTO списка и деталей предварительного согласующего (IPreappSearch), тексты ошибок, сендеры аудита. SRHR-2488, SRHR-2489, SRHR-2490: preActivity и preApproval в LRList (запрос и ответ). SRHR-2487: SalarychangeInfoText.text — длина до 1000 символов. (avkornilov, 2026-11-29)</li>
<li><code>834d439a217166441d4f2762b42990a882353383</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 Задолженность по ЗП (avkornilov, 2026-11-29)</li>
<li><code>dfb57409b901bfff126fc4c0c48df144d3bc334f</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451 Задолженность по ЗП (avkornilov, 2026-11-29)</li>
<li><code>d6ad13e34c01b845b3c0943f22e93f0565bc9f57</code> — Merge pull request #2959465 from &quot;feat/SRHR-2215&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-11-30)</li>
<li><code>5d4fd68d5581d5255aed574441a2f4260a4ebbe4</code> — feat: SRHR-2445 SRHR-2446 SRHR-2447 SRHR-2448 SRHR-2449 SRHR-2450 SRHR-2451  спека по Задолженность по ЗП (avkornilov, 2026-11-30)</li>
<li><code>387e1225fa62ba1c0b64ac0a6c451260ea496be5</code> — Merge pull request #2959639 from &quot;feat/SRHR-2445-salaryDebt&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-01)</li>
<li><code>be29e9e99efd490a443e7027372b572e72a55c88</code> — feat: SRHR-2445 srhr-ms-salary-debt поправил спеку (avkornilov, 2026-12-03)</li>
<li><code>e7570728890e28cdd7b280a35d4fd53fe8f5b408</code> — Merge pull request #2976539 from &quot;feat/SRHR-2445-salaryDebt&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>491155dc0a91a9fd6fbd987d447e078349f7b11e</code> — feat: SRHR-2516 Задолженность по ЗП - Доработка получения списка заявок (avkornilov, 2026-12-03)</li>
<li><code>a88c62b313a0ddc75724548bd3f56773140668cb</code> — Merge pull request #2979552 from &quot;feat/SRHR-2445-salaryDebt&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-03)</li>
<li><code>67a988ad3a89e27c30a16fd689cd017e91a0ce41</code> — feat: SRHR-2445 Задолженность по ЗП - сваггер (avkornilov, 2026-12-04)</li>
<li><code>dc1aaf7e1510046029930157aac24d93c73a7f20</code> — feat: SRHR-2516 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>aa3237ab37abc8d97ddbb80a496aacd02568dca9</code> — Merge pull request #2994261 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
<li><code>3f560c007dac885ecc2162cd03b727abdf6fd5f3</code> — feat: SRHR-2516 Пересмотр ЗП - depCode заменён на dependencyCode (avkornilov, 2026-12-08)</li>
<li><code>7f1117945c68d156d7688378cc4f7088de759fe5</code> — Merge pull request #2994348 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
<li><code>72e63a7ff16917c1f86b5e0a64293faa758389e0</code> — feat: SRHR-2534 Пересмотр ЗП - Доработка эндпоинтов (avkornilov, 2026-12-08)</li>
<li><code>229cc7afa6d4f525f5cbbd9fd8e0e18b95d5c76a</code> — Merge pull request #2995047 from &quot;feat/SRHR-2516&quot; into &quot;release/9.4.0&quot; (Корнилов Алексей Владимирович (4117629) - ООО &quot;ГК Иннотех, 2026-12-08)</li>
<li><code>134a6b3744a86ab7a966b85de52bcc661c8b4e51</code> — fix: SRHR-2557 Сделал bankdetails объектом (avkornilov, 2026-12-15)</li>
<li><code>adce5c520f3b7cf3228da6d5360ebfa609daeb5a</code> — fix: обновил спеку (avkornilov, 2026-12-16)</li>
<li><code>5fdc2c3519f444f48b0a1a0b3b054654e72cb178</code> — fix: обновил спеку (avkornilov, 2026-12-16)</li>
<li><code>4b5ecbcf24b89271466bce0bd84a4a6a9f5de367</code> — [SRHR-2573] Добавлена спецификация сервиса управления делегированием с увеличенной размерностью поля toDate (Хлебников Михаил Сергеевич, 2026-12-21)</li>
</ul>
</details>

---

Важно: определение 'последней' ветки выполнено по числовой версии в её имени, а не по факту деплоя. Отчёт сравнивает Git-ссылки на момент запуска. Для точного аудита выложенных релизов лучше указывать неизменяемые теги или SHA из CI/CD.
