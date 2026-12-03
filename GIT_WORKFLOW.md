# Git workflow (do this yourself - the history must show your work)

Branch names: `feature/<module>`, `docs/<what>`, `fix/<what>`. Commit messages: imperative and specific
("Add TrustedAuthorPolicy"), never "update".

## 0. Setup
```bash
git init
git branch -M main
git add README.md .gitignore pytest.ini requirements.txt requirements-dev.txt app/__init__.py
git commit -m "Add project skeleton and README"
git remote add origin https://github.com/<you>/vlog-publisher.git
git push -u origin main
```
Then create the GitHub Project board and issues #1-#14 (see `USER_STORIES.md`).

## 1. One branch per module (commit the tests first, then the code)
Example for authors:
```bash
git switch -c feature/authors
git add tests/conftest.py tests/test_authors.py
git commit -m "Add failing tests for author registration"
git add app/db.py app/authors.py
git commit -m "Implement author registration with email validation"
git push -u origin feature/authors
```
Open a PR with `Closes #1` in the description, get it reviewed, merge, then `git switch main && git pull`.

Order (each depends on the earlier ones):
1. `feature/authors`: `app/db.py`, `app/authors.py`, `tests/conftest.py`, `tests/test_authors.py`
2. `feature/posts`: `app/posts.py`, `tests/test_posts.py` (Factory)
3. `feature/review`: `app/review.py`, `tests/test_review.py` (Strategy)
4. `feature/observers`: `app/observers.py`, `app/notifier.py`, `tests/test_observers.py`, `tests/test_notifier.py` (Observer)
5. `feature/comments`: `app/comments.py`, `tests/test_comments.py`
6. `feature/subscriptions`: `app/subscriptions.py`, `tests/test_subscriptions.py`
7. `feature/api`: `app/api.py`, `wsgi.py`, `tests/test_api.py`
8. `feature/web`: `app/static/index.html`, `app/static/register.html`, `tests/test_web.py`, `tests/test_ui_selenium.py` (also add the `home()` and `register_page()` routes in `app/api.py` and `selenium` in `requirements-dev.txt`)
9. `feature/ci`: `.github/workflows/ci.yml`

## 2. A pull request that is accepted
Ask a classmate to review and approve (Review changes -> Approve), then merge.

## 3. A pull request that is revised or rejected
Open the PR for `feature/review`. Ask your reviewer to choose **Request changes** with a real comment
(for example: "log who rejected the post"). Fix it on the same branch, push, and ask for re-review.
Do not use a fake reviewer account.

## 4. Merge conflict (created on purpose, say so in the report)
```bash
git switch main && git pull
git switch -c docs/readme-intro-a
# edit the first line under the README title, commit
git switch main
git switch -c docs/readme-intro-b
# edit the SAME line differently, commit
git switch main && git merge docs/readme-intro-a    # works
git merge docs/readme-intro-b                       # CONFLICT
# open README.md, keep the wording you want, delete the <<<<<<< ======= >>>>>>> markers
git add README.md
git commit -m "Resolve README intro conflict between two doc branches"
```
Write 2-3 sentences in the report: file, cause, how you chose the final text.

## 5. Screenshots to take
`git log --oneline --graph --all`, the PR list, the approved PR, the "changes requested" PR, the conflict
markers, the project board (start, middle, end), the green CI run, the coverage table.
