# AGENTS.md

## Project
Ansible role that installs/configures oh-my-zsh per user. It is a fork of the
GantSign role with extra backup/fragment/script features.

The role directory must be named `ansible-role-oh-my-zsh`; molecule enforces this
(`role_name_check: 2`). `molecule/default/converge.yml` references it by that name.

## Commands
- Full verification (what CI runs): `./moleculew test` — requires Docker; wrapper installs pinned deps, some via `sudo`.
- Fresh machine: `./moleculew wrapper-install` first.
- Lint alone: `./moleculew lint` (runs `yamllint .`, `ansible-lint`, `flake8` from `molecule/default/molecule.yml`).
- Faster iteration: `./moleculew converge`, then `./moleculew verify`, then `./moleculew destroy`.
- Testinfra/pytest tests: `molecule/default/tests/test_role.py`; fixture in `conftest.py` requires running under molecule.
- Dependency versions are pinned in `.moleculew/*`; CI matrix runs Ansible `5.10.0` (Python 3.10) and `7.3.0` (Python 3.11). Do not bump casually.
- `ansible-compat` is pinned separately in `.moleculew/ansible_compat_version` (currently `3.0.2`); Molecule 4.0.4 breaks with newer releases that removed `Runtime.exec`. The wrapper includes this version in its virtualenv name.

## Variable model (easy to get wrong)
- `defaults/main.yml` = flat public defaults (theme, plugins, state, refresh, backup, upstream, fregments, scripts). `vars/main.yml` builds `oh_my_zsh_defaults` and `oh_my_zsh_user_defaults`.
- Public entry var is `oh_my_zsh` with `users`, `custom_plugins`, `custom_themes`, `custom_scripts`; each entry in `users` is merged directly over the per-user defaults in `tasks/oh_my_zsh.yml`. There is no nested per-user `oh_my_zsh:` key.
- `.zshrc` is created if missing, then overwritten from the upstream template only when the repo changed and `refresh.zshrc` is true.
- `oh_my_zsh_upstream_force` defaults to `true`; it resets local commits/modifications in `~/.oh-my-zsh` while leaving untracked `custom/` content alone.
- `oh_my_zsh_custom_force` defaults to `true`; it resets local commits/modifications in cloned custom plugins/themes and can be overridden per entry with `force`.
- Keep the intentional misspelling `fregment` / `fregments` (`tasks/fregment.yml`, `oh_my_zsh_zshrc_fregments`, `zshrc_fregments`). These are public names; don't "fix" them.

## Structure
- `tasks/oh_my_zsh.yml` is the orchestrator; include order is install -> theme -> plugin -> fregment -> script -> Debian console setup -> uninstall.
- `.zshrc` is copied from the upstream template, then edited in place with `lineinfile`/`blockinfile` (theme, plugins, refresh `zstyle`). There is no local `templates/` directory.
- OS-specific shell paths live in `vars/os_family/<os_family>.yml` with `default.yml` fallback. Add new OS overrides there.
- Debian-only console UTF-8 handling notifies the `dpkg-reconfigure console-setup` handler.
- `molecule/default/prepare.yml` creates test users and fixtures; keep fixture writes out of `converge.yml` so idempotence can pass.
- Molecule platforms use current images (Debian 12/13, Ubuntu 22.04/24.04, Rocky 9, Fedora 42, openSUSE Leap 15.6).
- `molecule.yml` sets `collections_on_ansible_version_mismatch: ignore`; molecule-docker installs the latest `community.docker`, whose metadata targets ansible-core 2.15+, while CI still tests Ansible 5.10 (core 2.12). The tests pass; the setting suppresses the advisory warning.

## Gotchas
- CI (`.github/workflows/ci.yml`) triggers on pushes to `master`, `develop`, and `develop/**`, plus all PRs.
- Release (`release.yml`) imports to Ansible Galaxy only on a published GitHub release.
- YAML style: 2-space indent (`.editorconfig`), yamllint config in `.yamllint`; `.ansible-lint` skips rule 106.
- `.ansible-lint` excludes `meta/main.yml` because the pinned ansible-lint schema predates the declared OS versions; remove that exclusion when bumping ansible-lint.
