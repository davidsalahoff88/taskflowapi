# Ветки Git Flow

| Тип ветки | Создаётся от | Сливается в | Для чего |
|---|---|---|---|
| `main` | — | — | выпущенные версии, помечаются тегами |
| `develop` | `main` (один раз в начале) | `main` — только через `release/*` | общая интеграция законченных задач |
| `feature/<задача>` | `develop` | `develop` (Pull Request) | одна фича или задача |
| `release/<версия>` | `develop` | `main` + тег, затем `develop` | подготовка версии к выпуску |
| `hotfix/<проблема>` | `main` | `main` + тег, затем `develop` | срочное исправление в проде |

## Как это прошло в этом репозитории

1. `main` → `develop`.
2. `feature/davidsalahoff88-intro` — этот онбординг, PR в `develop`.
3. Конфликт: `feature/davidsalahoff88-readme` тоже правила `sandbox/members.md`, конфликт решён руками.
4. `hotfix/davidsalahoff88-typo` от `main` — опечатка в `sandbox/hello.txt`, влита в `main` и `develop`.
5. `feature/davidsalahoff88-api` — TaskFlow API, PR в `develop`.
6. `feature/davidsalahoff88-hw1` — страница и отчёт, PR в `develop`.
7. `release/1.0.0` → `main` и обратно в `develop`.
