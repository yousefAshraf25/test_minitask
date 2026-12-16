# Local Issue and Pull Request simulation

The repository has no configured Git remote in the supplied archive. The issue and pull-request workflow is therefore represented locally rather than claiming that an issue was created online, a branch was pushed, or a live PR was opened.

- Issue description: `ISSUE_DESCRIPTION.md`
- PR description: `PR_DESCRIPTION.md`
- PR template: `.github/PULL_REQUEST_TEMPLATE.md`
- Issue template: `.github/ISSUE_TEMPLATE/improvement.md`
- Review comments: `PR_REVIEW_COMMENTS.md`
- Feature branch: `feature/rename-task`

The implementation and its tests are committed on the feature branch. The branch is intentionally not merged into `main`, matching the state before a PR is accepted.
