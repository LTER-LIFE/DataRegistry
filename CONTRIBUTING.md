# Contributing

Thank you for taking the time to contribute. 
This document is a set of guidelines for contributing to the LTER-NL Data Registry. By contributing to this project, you agree to abide by the [Code of Conduct](CODE_OF_CONDUCT.md).

## Getting started

When contributing to this project, please first discuss the change via an issue

1. Check the issue list whether someone else has already reported your issue or suggestion
2. If not, open an [issue](/issues/new) 
3. Provide a description
    * For suggesting features, provide a problem statement, proposed solution, and context where relevant
    * For signalling errors or bugs, provide context, describe the expected behaviour vs actual behaviour, and describe the steps to reproduce your issue

## Guidelines

Please use branches and pull requests to contribute content. If you are not part of the project team but would still like to contribute please do by submitting a pull request from a fork.

Follow these guidelines when contributing content:

- Keep branches (and PRs) concise, focussing on addressing a single issue
- Use the following naming convention for branches: `[issue]-[description]`, use hyphens (-) to separate words for readability (e.g., '137-change-dates')
- Strive to have one logical change per commit. Use imperative mood (e.g., 'create changelog', 'add dataset detail page') and avoid generic messages (e.g., 'fix issue' or 'update code')
- Ensure that PRs are self-contained, provide context and rationale, and a breakdown of the changes
- Consider opening a draft PR to indicate to other developers that you are working on an issue
- Add a line to the "[Unreleased]" section of the [CHANGELOG.md](CHANGELOG.md). Follow the guiding principles by [Keep a Changelog](https://keepachangelog.com/en/1.1.0/#how). Use imperative mood and avoid generic messages
- Configure your IDE to use ruff for linting and formatting code. Alternatively you can run `uv run ruff check` and `uv run ruff format --check` from the commandline to check your code for linting and formatting errors.
- Assign a reviewer when finished
