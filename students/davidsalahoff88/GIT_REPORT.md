# GIT_REPORT — домашнее задание 1

## 1. Подготовка

```bash
git config --global user.name "Давид"
git config --global user.email "davidsalahoff88@gmail.com"
git clone https://github.com/davidsalahoff88/taskflowapi.git
git branch -a
```

## 2. Ветка под ДЗ

ДЗ делалось в отдельной ветке от `develop`, как требует Git Flow:

```bash
git switch develop && git pull
git switch -c feature/davidsalahoff88-hw1
```

## 3. Коммиты

| Коммит | Что добавлено |
|---|---|
| `feat: personal page layout` | `pages/index.html` |
| `style: dark theme for personal page` | `pages/styles.css` |
| `docs: git report for hw1` | этот файл |

```bash
git push -u origin feature/davidsalahoff88-hw1
```

Pull Request: `feature/davidsalahoff88-hw1` → `develop`.

## 4. Конфликт

Ветки `feature/davidsalahoff88-intro` и `feature/davidsalahoff88-readme` изменили
одну строку в `sandbox/members.md`. После `git merge develop` Git остановился с конфликтом.
Открыл файл, оставил правильный вариант, удалил маркеры конфликта, затем:

```bash
git add sandbox/members.md
git commit -m "fix: resolve conflict in sandbox/members.md"
```

## 5. Hotfix

```bash
git switch main
git switch -c hotfix/davidsalahoff88-typo
# исправление опечатки в sandbox/hello.txt
git commit -am "fix: correct typo in hello.txt"
git switch main && git merge --no-ff hotfix/davidsalahoff88-typo
git switch develop && git merge --no-ff hotfix/davidsalahoff88-typo
```

## 6. Итог

- фичи попадают в `develop` только через Pull Request;
- в `main` код приходит через `release/1.0.0` и `hotfix/*`;
- `.env` не в репозитории, есть только `.env.example`.

Проверка: `git log --oneline --graph --all`.
