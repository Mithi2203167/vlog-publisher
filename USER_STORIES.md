# Requirements and user stories (paste each story into a GitHub issue)

## Functional requirements
- FR1: Authors register with a name and email.
- FR2: Authors create article drafts (text) and vlog drafts (video link).
- FR3: Authors submit drafts for review; editors approve or reject (rejection needs a reason).
- FR4: Trusted authors (enough published posts) are published automatically on submit.
- FR5: Readers comment on published posts.
- FR6: Readers subscribe by email and are notified when a post is published.

## Non-functional requirements
- NFR1 Persistence: data survives restarts (SQLite file).
- NFR2 Extensibility: a new post kind, review rule or notification channel is added without editing existing logic.
- NFR3 Testability: email and database can be replaced by mocks.
- NFR4 Reliability: one failing email must not stop the others or the publishing action.
- NFR5 Maintainability: tests run in CI on every push and pull request.

## Process model
Incremental. Each module is one increment: tests first, code second, merge through a pull request.

## User stories
Labels: `authors`, `posts`, `review`, `comments`, `subscriptions`, `infrastructure`.

### #1 Register as an author (label: authors)
As a writer, I want to register with my name and email, so that I can publish.
- Acceptance: invalid and duplicate emails rejected; email stored in lowercase.

### #2 Create an article draft (label: posts)
As an author, I want to write an article draft, so that I can finish it later.
- Acceptance: needs a title and at least 20 characters of text; starts as draft.

### #3 Create a vlog draft (label: posts)
As an author, I want to add a vlog with a video link, so that readers can watch it.
- Acceptance: link must start with http:// or https://; unknown post kinds are rejected.

### #4 Submit for review (label: review)
As an author, I want to submit a draft, so that an editor can check it.
- Acceptance: only drafts can be submitted; the post becomes pending.

### #5 Approve a post (label: review)
As an editor, I want to approve a pending post, so that it is published.
- Acceptance: only pending posts; published posts trigger notifications.

### #6 Reject a post with a reason (label: review)
As an editor, I want to reject a post and say why, so that the author can improve it.
- Acceptance: reason required; no notification is sent.

### #7 Auto-publish for trusted authors (label: review)
As an editor, I want experienced authors to publish without waiting, so that I save time.
- Acceptance: with the trusted policy, an author with enough published posts is published on submit.

### #8 Comment on a post (label: comments)
As a reader, I want to comment on a published post, so that I can share my opinion.
- Acceptance: name and text required; unpublished posts cannot be commented on.

### #9 Read comments (label: comments)
As a reader, I want to see a post's comments, so that I can follow the discussion.
- Acceptance: comments listed oldest first.

### #10 Subscribe by email (label: subscriptions)
As a reader, I want to subscribe, so that I hear about new posts.
- Acceptance: invalid and duplicate emails rejected.

### #11 Email subscribers on publish (label: subscriptions)
As a subscriber, I want an email when a post is published, so that I do not miss it.
- Acceptance: one failing send does not block others.

### #12 Unsubscribe (label: subscriptions)
As a subscriber, I want to unsubscribe, so that I stop getting emails.
- Acceptance: unknown email gives a clear error.

### #13 Automated tests in CI (label: infrastructure)
As a developer, I want tests to run on every push and pull request, so that broken code is caught early.
- Acceptance: GitHub Actions run is green on main.

### #14 Use the site in a browser (label: web)
As a user, I want a simple web page, so that I can register, write, review, read and comment without an API tool.
- Acceptance: registration has its own page; readers see the article text or a vlog link; writing without registering is refused; a Selenium test completes register -> write -> submit -> approve -> read -> comment.

## GitHub Projects setup (your new tool; compared with Trello)
1. Repository -> Projects tab -> New project -> Board. Name it "Publisher Sprint".
2. Columns: Backlog, Ready, In progress, In review, Done.
3. Create issues #1 to #14 from the stories (copy each, add its label). Create the issues BEFORE the branches.
4. Add all issues to the board. Put the first module you will build in Ready.
5. One branch per module (`feature/authors`, ...). In the PR description write `Closes #N`.
6. Move cards as you work. Check the project's built-in workflows so closed issues move to Done.
7. Screenshot the board at the start, middle and end.

GitHub's screens change over time. If a menu has a different name, note it in your learning log.

## Trello comparison (for the essay; confirm each point from your own use)
- GitHub Projects links to issues, branches and PRs; Trello needs an integration for that.
- Trello's cards are simpler to start with but not tied to the code.
- Write only what you really observed.
