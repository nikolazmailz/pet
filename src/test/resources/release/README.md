# Release Audit

Python 3.10+ и Git 2.23+. Клонируйте сервисы непосредственно в корень `srhr-backend`, рядом со скриптом.

```bash
git clone <url>
python3 release_audit.py
```

По умолчанию скрипт ищет непосредственные дочерние папки с `.git`, обновляет origin, выбирает максимальную числовую релизную версию, переключается на неё и обновляет только fast-forward. При локальных изменениях или расхождении локальной ветки выдаёт ERROR для сервиса. Отчёты в `reports/`.

```bash
python release_audit.py --release service=release/1.8.0
python release_audit.py --branch release/1.8.0
python release_audit.py --branch release/1.8.0 --only-matching
python release_audit.py --previous service=tag:v1.7.2
python release_audit.py --no-checkout
python release_audit.py --repos /path/to/clones
python release_audit.py --service srhr-ms-payavg # Только один сервис:
python release_audit.py --service srhr-ms-payavg --branch release/1.8.0 #Один сервис с конкретной релизной веткой
python release_audit.py --service srhr-ms-payavg --service srhr-ms-estaff # Несколько сервисов:

python release_audit.py --branch release/1.8.0 --only-matching --no-checkout --tasks release_tasks.json
```

`--branch` применяется ко всем сервисам, `--release` переопределяет выбор конкретного сервиса. Предыдущая ветка — ближайшая меньшая версия, не обязательно PROD. `--config` необязателен: JSON вида `{"services":{"service":{"previous":"tag:v1.7.2"}}}`. Анализируются удалённые SHA, а не локальные изменения. Поддерживаются числовые имена release/1.2.3, release-1.2.3 и аналогичные. Скрипт не делает reset, stash или push.
