#!/usr/bin/env python3
"""Compare release branches across locally cloned Git repositories.

Requires Python 3.10+ and Git; no third-party packages.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

DEFAULT_PATTERN = r"^release[/_-]v?(?P<version>\d+(?:\.\d+){1,3})$"


class AuditError(Exception):
    pass


def git(repo: Path, *args: str, allow_failure: bool = False, raw: bool = False) -> str | None:
    print(f"  [{repo.name}] git {' '.join(args)}", flush=True)
    try:
        process = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            check=False, timeout=180,
        )
    except subprocess.TimeoutExpired as exc:
        raise AuditError(f"Git не ответил за 180 секунд: {' '.join(args)}. Проверьте сеть и авторизацию.") from exc
    except FileNotFoundError as exc:
        raise AuditError("git не найден в PATH") from exc
    if process.returncode != 0:
        if allow_failure:
            return None
        message = (process.stderr or process.stdout).strip()
        raise AuditError(f"git {' '.join(args)}: {message}")
    return process.stdout if raw else process.stdout.strip()


def parse_version(branch: str, pattern: re.Pattern[str]) -> tuple[int, ...] | None:
    match = pattern.fullmatch(branch)
    if not match:
        return None
    try:
        return tuple(int(part) for part in match.group("version").split("."))
    except (IndexError, ValueError) as exc:
        raise AuditError("release_pattern должен содержать группу (?P<version>...) с числовой версией") from exc


def version_key(version: tuple[int, ...]) -> tuple[int, ...]:
    return version + (0,) * max(0, 4 - len(version))


def remote_branches(repo: Path, remote: str) -> list[str]:
    prefix = f"refs/remotes/{remote}/"
    output = git(repo, "for-each-ref", "--format=%(refname)", prefix)
    return [ref[len(prefix):] for ref in (output or "").splitlines()
            if ref.startswith(prefix) and ref != f"{prefix}HEAD"]


def resolve(repo: Path, remote: str, value: str) -> tuple[str, str]:
    """Return canonical ref and a display label. Explicit tags use 'tag:NAME'."""
    if value.startswith("tag:"):
        label = value[4:]
        ref = f"refs/tags/{label}"
    elif value.startswith("refs/"):
        ref = value
        label = value
    else:
        ref = f"refs/remotes/{remote}/{value}"
        label = value
    if not git(repo, "rev-parse", "--verify", f"{ref}^{{commit}}", allow_failure=True):
        raise AuditError(f"Ссылка на ветку/тег не найдена: {value} ({ref})")
    return ref, label


def commits(repo: Path, range_spec: str, *flags: str) -> list[dict[str, str]]:
    record_sep = "\x1e"
    field_sep = "\x1f"
    output = git(repo, "log", "--reverse", *flags,
                 "--format=%H%x1f%s%x1f%an%x1f%aI%x1f%P%x1f%b%x1e", range_spec, raw=True) or ""
    items: list[dict[str, str]] = []
    for record in output.split(record_sep):
        if not record.strip("\r\n"):
            continue
        fields = record.strip("\r\n").split(field_sep, 5)
        if len(fields) == 6 and fields[0]:
            items.append({"sha": fields[0], "subject": fields[1],
                          "author": fields[2], "date": fields[3], "parents": fields[4], "body": fields[5]})
        else:
            raise AuditError(f"Не удалось распарсить коммит: {record!r}")
    return items


def maven_project_version(repo: Path, ref: str) -> str | None:
    pom = git(repo, "show", f"{ref}:pom.xml", allow_failure=True)
    if not pom:
        return None
    try:
        root = ET.fromstring(pom)
        ns = {"m": "http://maven.apache.org/POM/4.0.0"}
        # Only the direct <project><version>. Parent version may be the framework version.
        version = root.findtext("m:version", namespaces=ns)
        props = root.find("m:properties", namespaces=ns)
        if props is not None and version:
            for _ in range(3):
                changed = False
                for key in re.findall(r"\$\{([^}]+)\}", version):
                    replacement = props.findtext(f"m:{key}", namespaces=ns)
                    if replacement:
                        version = version.replace("${" + key + "}", replacement)
                        changed = True
                if not changed:
                    break
        return version if version and "${" not in version else None
    except ET.ParseError:
        return None


def maven_commons_version(repo: Path, ref: str) -> str | None:
    pom = git(repo, "show", f"{ref}:pom.xml", allow_failure=True)
    if not pom:
        return None
    try:
        root = ET.fromstring(pom)
        value = root.findtext("./{*}properties/{*}srhr-mod-commons.version")
        return value.strip() if value and value.strip() else None
    except ET.ParseError:
        return None


def audit_one(cfg: dict[str, Any], base: Path, global_pattern: str,
              overrides: dict[str, str], previous_overrides: dict[str, str],
              fetch: bool, checkout: bool = True,
              missing_branch: str = "skip", only_matching: str | None = None) -> dict[str, Any]:
    name = cfg["name"]
    repo = Path(cfg["path"]).expanduser()
    if not repo.is_absolute():
        repo = base / repo
    repo = repo.resolve()
    remote = cfg.get("remote", "origin")
    result: dict[str, Any] = {"service": name, "path": str(repo), "remote": remote}
    try:
        if not repo.is_dir():
            raise AuditError(f"Каталог не найден: {repo}")
        if git(repo, "rev-parse", "--is-inside-work-tree") != "true":
            raise AuditError("Папка не является рабочей копией Git")
        if fetch:
            git(repo, "fetch", "--prune", "--no-tags", remote)
        if only_matching is not None:
            result["branch_matches"] = only_matching in remote_branches(repo, remote)
            if not result["branch_matches"]:
                result.update({"status": "SKIPPED", "note": f"Ветка {only_matching} не найдена в {remote}"})
                return result
        try:
            pattern = re.compile(cfg.get("release_pattern", global_pattern))
        except re.error as exc:
            raise AuditError(f"Некорректный release_pattern: {exc}") from exc
        if "version" not in pattern.groupindex:
            raise AuditError("release_pattern требует именованную группу (?P<version>...)")
        branches = remote_branches(repo, remote)
        candidates = [(branch, parse_version(branch, pattern))
                      for branch in branches]
        candidates = [(branch, ver) for branch, ver in candidates if ver is not None]
        candidates.sort(key=lambda item: (version_key(item[1]), item[0]))
        explicit_current = overrides.get(name) or cfg.get("current")
        if explicit_current:
            current_name = explicit_current
            result["requested_current"] = explicit_current
            # Explicit tags and full refs retain their original validation rules.
            if not explicit_current.startswith(("tag:", "refs/")) and explicit_current not in branches:
                message = f"Ветка {explicit_current} не найдена в {remote}"
                if missing_branch == "strict":
                    raise AuditError(message)
                if missing_branch == "fallback" and candidates:
                    current_name = candidates[-1][0]
                    result["fallback_used"] = True
                    result["note"] = f"{message}; выбрана {current_name}"
                else:
                    if missing_branch == "fallback":
                        message += "; нет подходящих релизных веток для fallback"
                    result.update({"status": "SKIPPED", "note": message})
                    return result
        elif candidates:
            current_name = candidates[-1][0]
        else:
            raise AuditError("Не найдены релизные ветки; укажите current вручную")
        current_ref, current_label = resolve(repo, remote, current_name)
        if checkout:
            if current_name not in remote_branches(repo, remote):
                raise AuditError("Для переключения нужна удалённая ветка, не тег или SHA")
            if git(repo, "status", "--porcelain", "--untracked-files=no"):
                raise AuditError("Есть локальные изменения; переключение пропущено")
            local_ref = f"refs/heads/{current_name}"
            if git(repo, "rev-parse", "--verify", local_ref, allow_failure=True):
                if git(repo, "merge-base", "--is-ancestor", local_ref, current_ref, allow_failure=True) is None:
                    raise AuditError("Локальная релизная ветка опережает origin или разошлась с ним")
                git(repo, "switch", "--no-guess", current_name)
                git(repo, "merge", "--ff-only", current_ref)
            else:
                git(repo, "switch", "--create", current_name, "--track", current_ref)
        current_ver = parse_version(current_name, pattern)
        current_key = version_key(current_ver) if current_ver else None
        prev_name = previous_overrides.get(name) or cfg.get("previous")
        if not prev_name and current_key is not None:
            lower = [item for item in candidates if version_key(item[1]) < current_key]
            if lower:
                prev_name = lower[-1][0]
        if not prev_name and "master" in branches:
            prev_name = "master"
            result["baseline_fallback"] = True
        current_sha = git(repo, "rev-parse", f"{current_ref}^{{commit}}")
        current_ref = current_sha
        result.update({"current": current_label, "current_sha": current_sha,
                       "branch_version": ".".join(map(str, current_ver)) if current_ver else None,
                       "pom_version": maven_project_version(repo, current_ref),
                       "srhr_mod_commons_version": maven_commons_version(repo, current_ref),
                       "previous": prev_name})
        if not prev_name:
            result.update({"status": "NO_BASELINE", "note": "Нет предыдущей релизной ветки и ветки master. Укажите previous."})
            return result
        previous_ref, previous_label = resolve(repo, remote, prev_name)
        result["previous"] = previous_label
        result["previous_sha"] = git(repo, "rev-parse", f"{previous_ref}^{{commit}}")
        previous_ref = result["previous_sha"]
        counts = git(repo, "rev-list", "--left-right", "--count", f"{previous_ref}...{current_ref}")
        old_only, new_only = [int(x) for x in (counts or "").split()]
        result["previous_only_count"] = old_only
        result["current_only_count"] = new_only
        result["new_commits"] = commits(repo, f"{previous_ref}..{current_ref}")
        result["previous_only_commits"] = commits(repo, f"{current_ref}..{previous_ref}")
        if len(result["new_commits"]) != new_only or len(result["previous_only_commits"]) != old_only:
            raise AuditError("Количество распарсенных коммитов не совпадает с git rev-list")
        # Detect patch-equivalent non-merge commits copied by cherry-pick/rebase.
        result["missing_patch_commits"] = commits(
            repo, f"{previous_ref}...{current_ref}",
            "--cherry-pick", "--left-only", "--no-merges")
        if old_only == 0:
            result["status"] = "OK"
        elif result["missing_patch_commits"]:
            result["status"] = "WARNING"
        else:
            result["status"] = "CHECK_HISTORY"
        return result
    except AuditError as exc:
        result.update({"status": "ERROR", "error": str(exc)})
        return result


TASK_PATTERN = re.compile(r"(?<![A-Z0-9_])[A-Z][A-Z0-9_]*-[0-9]+(?![A-Z0-9_])", re.IGNORECASE)


def extract_task_ids(text: str) -> set[str]:
    return {m.group().upper() for m in TASK_PATTERN.finditer(text)}


# Bare task numbers must be separate tokens, not parts of versions or words.
BARE_TASK_PATTERN = re.compile(r"(?<![\w.])[0-9]+(?![\w.])")
PR_NUMBER_PATTERN = re.compile(r"#\s*[0-9]+\b")


def task_number(task_id: str) -> str:
    return task_id.rsplit("-", 1)[-1]


def extract_commit_task_numbers(text: str, allowed_numbers: set[str]) -> set[str]:
    text = PR_NUMBER_PATTERN.sub(" ", text)
    explicit = extract_task_ids(text)
    numbers = {task_number(task) for task in explicit}
    remaining = TASK_PATTERN.sub(" ", text)
    # Short bare numbers are ambiguous (HTTP statuses, versions, etc.).
    # Recognize them only if explicitly listed in this service's tasks.
    numbers.update(n for n in BARE_TASK_PATTERN.findall(remaining)
                   if len(n) >= 4 or n in allowed_numbers)
    return numbers


def load_tasks(path: Path) -> dict[str, set[str]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise AuditError("Файл задач должен содержать объект service: [task, ...]")
    result = {}
    for service, tasks in raw.items():
        if not isinstance(tasks, list):
            raise AuditError(f"Некорректный список задач сервиса {service}")
        name = service.strip().casefold()
        allowed = result.setdefault(name, set())
        for task in tasks:
            ids = extract_task_ids(task) if isinstance(task, str) else set()
            if not ids:
                raise AuditError(f"Не найден номер задачи для сервиса {service}: {task!r}")
            allowed.update(ids)
    return result


def audit_tasks(result: dict[str, Any], allowed: set[str], configured: bool = True) -> None:
    if "new_commits" not in result:
        return
    audit = {"service_configured": configured, "matched": [], "unexpected": [],
             "no_task": [], "merge": []}
    found = set()
    allowed_numbers = {task_number(task) for task in allowed}
    for commit in result["new_commits"]:
        text = commit["subject"] + "\n" + commit.get("body", "")
        numbers = extract_commit_task_numbers(text, allowed_numbers)
        explicit = extract_task_ids(text)
        ids = {task for task in allowed if task_number(task) in numbers}
        unexpected = numbers - allowed_numbers
        unexpected_ids = {task for task in explicit if task_number(task) in unexpected}
        unexpected_ids.update(unexpected - {task_number(task) for task in unexpected_ids})
        item = {**commit, "task_ids": sorted(ids | unexpected_ids),
                "task_numbers": sorted(numbers), "matched_tasks": sorted(ids),
                "unexpected_tasks": sorted(unexpected_ids)}
        if len(commit.get("parents", "").split()) > 1:
            audit["merge"].append(item)
            continue
        found.update(ids)
        category = "matched" if ids else "unexpected" if numbers else "no_task"
        audit[category].append(item)
    audit["missing_tasks"] = sorted(allowed - found)
    audit["status"] = "WARNING" if not configured or audit["unexpected"] or audit["no_task"] or audit["missing_tasks"] else "OK"
    result["task_audit"] = audit


def esc_md(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ").replace("\r", " ")


def append_commit_block(lines: list[str], heading: str,
                        commits: list[dict[str, Any]], *,
                        show_author: bool = False, show_unexpected: bool = False,
                        footer: str = "") -> None:
    """Render a closed-by-default HTML block inside Markdown."""
    escape = html.escape
    lines.extend(["<details>", f"<summary>{escape(heading)} ({len(commits)})</summary>", ""])
    if commits:
        lines.append("<ul>")
        for commit in commits:
            extra = ""
            if show_unexpected and commit.get("unexpected_tasks"):
                extra += "; посторонние задачи: " + ", ".join(commit["unexpected_tasks"])
            if show_author:
                extra += f" ({commit.get('author', '')}, {commit.get('date', '')[:10]})"
            lines.append(f"<li><code>{escape(commit['sha'])}</code> — "
                         f"{escape(commit['subject'] + extra)}</li>")
        lines.append("</ul>")
    else:
        lines.append("<p>Нет.</p>")
    if footer:
        lines.append(f"<p>{escape(footer)}</p>")
    lines.extend(["</details>", ""])


def render_md(results: list[dict[str, Any]], generated: str) -> str:
    lines = ["# Release Audit", "", f"Сформировано: {generated}", "",
             "| Сервис | Предыдущий релиз | Новый релиз | Maven version | srhr-mod-commons.version | Новые коммиты | В предыдущем, но не в новом | Статус |",
             "|---|---|---|---|---|---:|---:|---|"]
    for r in results:
        lines.append("| " + " | ".join(esc_md(x) for x in (
            r["service"], r.get("previous") or "—", r.get("current") or "—",
            r.get("pom_version") or "—", r.get("srhr_mod_commons_version") or "—",
            r.get("current_only_count", "—"),
            r.get("previous_only_count", "—"), r["status"])) + " |")
    lines.extend(["", "Статусы: `OK` — все коммиты предыдущей версии достижимы из новой; "
                  "`WARNING` — возможны не перенесённые изменения; "
                  "`CHECK_HISTORY` — история отличается, но неповторяющихся патчей (без merge) не найдено; "
                  "`NO_BASELINE` — предыдущая версия неизвестна; `SKIPPED` — запрошенная ветка отсутствует; `ERROR` — ошибка проверки.", ""])
    if any("task_audit" in r for r in results):
        lines.extend(["## Проверка задач релиза", "", "| Сервис | По задачам | Чужие задачи | Без задачи | Merge | Задачи без коммитов |", "|---|---:|---:|---:|---:|---:|"])
        for r in results:
            a = r.get("task_audit")
            if a is not None:
                lines.append("| " + " | ".join(esc_md(x) for x in (r["service"], len(a["matched"]), len(a["unexpected"]), len(a["no_task"]), len(a["merge"]), len(a["missing_tasks"]))) + " |")
        lines.append("")
    for r in results:
        lines.extend([f"## {esc_md(r['service'])}", ""])
        if r["status"] == "ERROR":
            lines.extend([f"Ошибка: {esc_md(r.get('error'))}", ""])
            continue
        if r["status"] == "SKIPPED":
            lines.extend([f"Пропущен: {esc_md(r['note'])}", ""])
            continue
        if r.get("fallback_used"):
            lines.extend([f"**Fallback:** {esc_md(r['note'])}", ""])
        lines.extend([f"- Новый: `{r['current']}` (`{r['current_sha'][:12]}`)",
                      f"- Предыдущий: `{r.get('previous') or 'не найден'}`" +
                      (f" (`{r['previous_sha'][:12]}`)" if r.get("previous_sha") else ""),
                      f"- Версия из ветки: `{r.get('branch_version') or 'не определена'}`; "
                      f"из корневого pom.xml: `{r.get('pom_version') or 'не определена'}`",
                      f"- srhr-mod-commons.version: `{r.get('srhr_mod_commons_version') or 'не определена'}`", ""])
        if r.get("baseline_fallback"):
            lines.extend(["Предыдущая релизная ветка не найдена; сравнение выполнено с master.", ""])
        if r["status"] == "NO_BASELINE":
            lines.extend([r["note"], ""])
            continue
        lines.extend([f"**Проверка:** `{r['status']}`. "
                      f"Только в предыдущем: {r['previous_only_count']}; "
                      f"только в новом: {r['current_only_count']}.", ""])
        if r["previous_only_count"]:
            append_commit_block(lines, "Коммиты предыдущего релиза, которых нет в новой истории",
                                r["previous_only_commits"],
                                footer=f"Неповторяющиеся патчи (без merge): {len(r['missing_patch_commits'])}. "
                                "Cherry-pick может менять SHA; расхождение истории не доказывает потерю изменения.")
        if "task_audit" in r:
            a = r["task_audit"]
            if not a["service_configured"]:
                lines.extend(["**Внимание:** сервис отсутствует в файле задач. Все найденные номера считаются неразрешёнными; проверьте название сервиса.", ""])
            for key, heading in (("unexpected", "Коммиты с посторонними задачами"), ("no_task", "Коммиты без номера задачи"), ("merge", "Merge-коммиты для отдельной проверки"), ("matched", "Коммиты по задачам")):
                append_commit_block(lines, heading, a[key], show_unexpected=key != "matched")
            lines.extend(["Задачи без найденных коммитов: " + (", ".join(a["missing_tasks"]) or "нет"), ""])
        append_commit_block(lines, "Все коммиты нового релиза", r["new_commits"], show_author=True)
    lines.extend(["---", "",
                  "Важно: определение 'последней' ветки выполнено по числовой версии "
                  "в её имени, а не по факту деплоя. "
                  "Отчёт сравнивает Git-ссылки на момент запуска. "
                  "Для точного аудита выложенных релизов лучше указывать неизменяемые теги "
                  "или SHA из CI/CD.", ""])
    return "\n".join(lines)


def overrides_from_args(entries: list[str]) -> dict[str, str]:
    result = {}
    for entry in entries:
        if "=" not in entry:
            raise AuditError("Укажите переопределение в формате service=branch")
        key, value = entry.split("=", 1)
        if not key or not value:
            raise AuditError("Пустое имя сервиса или ветки в переопределении")
        result[key] = value
    return result


def discover_repositories(root: Path) -> list[Path]:
    return [
        directory
        for directory in sorted(root.iterdir())
        if directory.is_dir() and (directory / ".git").exists()
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Проверка релизных веток в нескольких репозиториях")
    parser.add_argument("--repos", type=Path, default=Path(__file__).resolve().parent, help="Каталог с клонами")
    parser.add_argument("--config", type=Path, help="Необязательные настройки")
    parser.add_argument("--service", action="append", default=[], metavar="NAME",
                        help="Обрабатывать только указанный сервис; можно повторять")
    parser.add_argument("--branch", help="Одна релизная ветка для всех сервисов")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--fallback", action="store_true", help="Если запрошенной ветки нет, выбрать последнюю релизную")
    modes.add_argument("--strict", action="store_true", help="Отсутствие запрошенной ветки считать ошибкой")
    parser.add_argument("--no-checkout", action="store_true", help="Только анализ удалённых веток")
    parser.add_argument("--out", default=str(Path(__file__).resolve().parent / "reports/release-report.md"), help="Путь для Markdown-отчёта")
    parser.add_argument("--json", default=str(Path(__file__).resolve().parent / "reports/release-report.json"), help="Путь для JSON-отчёта")
    parser.add_argument("--release", action="append", default=[], metavar="SERVICE=BRANCH",
                        help="Указать новый релиз для сервиса; можно повторять")
    parser.add_argument("--previous", action="append", default=[], metavar="SERVICE=BRANCH",
                        help="Указать предыдущий релиз (для тега: tag:v1.2.3)")
    parser.add_argument("--no-fetch", action="store_true", help="Не обновлять remote-tracking ветки")
    modes.add_argument("--only-matching", action="store_true", help="В отчёт включать только сервисы с веткой --branch")
    parser.add_argument("--tasks", type=Path, help="JSON со списком разрешённых задач по сервисам")
    args = parser.parse_args()
    if args.only_matching and not args.branch:
        parser.error("--only-matching требует --branch")
    if args.only_matching and args.release:
        parser.error("--only-matching нельзя сочетать с --release")
    try:
        base = args.repos.expanduser().resolve()
        print(f"Поиск репозиториев: {base}", flush=True)
        cfg = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
        tasks = load_tasks(args.tasks) if args.tasks else None
        if tasks is not None:
            print(f"Файл задач: {args.tasks.resolve()}", flush=True)
            for service, allowed in sorted(tasks.items()):
                print(f"  JSON: {service}: {', '.join(sorted(allowed)) or 'нет задач'}", flush=True)
        repositories = []
        for directory in discover_repositories(base):
            settings = cfg.get("services", {}).get(directory.name, {})
            repositories.append({**settings, "name": directory.name, "path": str(directory)})
        if not repositories:
            raise AuditError(f"В {base} не найдены локальные клоны Git")
        names = [repo["name"] for repo in repositories]
        if len(names) != len(set(names)):
            raise AuditError("Имена сервисов должны быть уникальными")
        if tasks is not None:
            unmatched = set(tasks) - {name.strip().casefold() for name in names}
            if unmatched:
                print(f"WARNING: Сервисы из JSON не найдены среди репозиториев: {', '.join(sorted(unmatched))}", flush=True)
        current_overrides = overrides_from_args(args.release)
        previous_overrides = overrides_from_args(args.previous)
        selected = set(args.service)
        unknown = (selected | set(current_overrides) | set(previous_overrides)) - set(names)
        if unknown:
            raise AuditError(f"Неизвестные сервисы: {', '.join(sorted(unknown))}")
        print(f"Найдено репозиториев: {len(repositories)}", flush=True)
        if selected:
            outside = (set(current_overrides) | set(previous_overrides)) - selected
            if outside:
                raise AuditError(f"Переопределения для невыбранных сервисов: {', '.join(sorted(outside))}")
            repositories = [repo for repo in repositories if repo["name"] in selected]
        if args.branch:
            current_overrides = {**dict.fromkeys((repo["name"] for repo in repositories), args.branch), **current_overrides}
        print(f"Выбрано для обработки: {len(repositories)}", flush=True)
        results = []
        for index, repo in enumerate(repositories, 1):
            print(f"\n[{index}/{len(repositories)}] {repo['name']}", flush=True)
            result = audit_one(repo, base, cfg.get("release_pattern", DEFAULT_PATTERN),
                               current_overrides, previous_overrides, not args.no_fetch, not args.no_checkout,
                               "strict" if args.strict else "fallback" if args.fallback else "skip",
                               args.branch if args.only_matching else None)
            if tasks is not None:
                key = repo["name"].strip().casefold()
                if "new_commits" in result:
                    allowed = tasks.get(key, set())
                    print(f"  Разрешённые задачи: {', '.join(sorted(allowed)) or 'нет'}", flush=True)
                    if key not in tasks:
                        print(f"  WARNING: Сервис {repo['name']} отсутствует в файле задач", flush=True)
                    audit_tasks(result, allowed, configured=key in tasks)
            results.append(result)
            print(f"  Результат: {result['status']}", flush=True)
            if result.get("error") or result.get("note"):
                print(f"  {result.get('error') or result.get('note')}", flush=True)
        exit_code = 1 if any(r["status"] in ("WARNING", "CHECK_HISTORY", "NO_BASELINE", "ERROR") for r in results) or any(r.get("task_audit", {}).get("status") == "WARNING" for r in results) else 0
        if args.only_matching:
            excluded = [r for r in results if r.get("branch_matches") is not True]
            results = [r for r in results if r.get("branch_matches") is True]
            print(f"В отчёте: {len(results)}; исключено: {len(excluded)}", flush=True)
            if not results:
                print("Нет сервисов с подтверждённой запрошенной веткой", flush=True)
        generated = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        out_md = Path(args.out).expanduser()
        out_json = Path(args.json).expanduser()
        out_md.parent.mkdir(parents=True, exist_ok=True)
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_md.write_text(render_md(results, generated), encoding="utf-8")
        out_json.write_text(json.dumps({"generated_at": generated, "services": results},
                                       ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        for r in results:
            print(f"{r['service']:<25} {r['status']:<15} "
                  f"{r.get('previous', '—')} -> {r.get('current', '—')}")
            if r.get("fallback_used") or r["status"] == "SKIPPED":
                print(f"  {r['note']}")
        print(f"Отчёты: {out_md}, {out_json}")
        return exit_code
    except (OSError, KeyError, TypeError, ValueError, AuditError) as exc:
        parser.error(str(exc))
        return 2


if __name__ == "__main__":
    sys.exit(main())
