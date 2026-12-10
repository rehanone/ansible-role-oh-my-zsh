Ansible Role: oh-my-zsh
=======================

[![Tests](https://github.com/gantsign/ansible-role-oh-my-zsh/workflows/Tests/badge.svg)](https://github.com/gantsign/ansible-role-oh-my-zsh/actions?query=workflow%3ATests)
[![Ansible Galaxy](https://img.shields.io/badge/ansible--galaxy-gantsign.oh--my--zsh-blue.svg)](https://galaxy.ansible.com/gantsign/oh-my-zsh)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](https://raw.githubusercontent.com/gantsign/ansible-role-oh-my-zsh/master/LICENSE)

Role to download, install and configure [Oh-My-Zsh](http://ohmyz.sh/).

Fork Notice
-----------
This is a fork of the GantSign role. The upstream GantSign role is no longer
maintained; this fork continues to add features.

Requirements
------------

* Ansible >= 5 (Ansible Core >= 2.12)

* Linux Distribution

    * Debian Family

        * Debian

            * Bookworm (12)
            * Trixie (13)

        * Ubuntu

            * Jammy (22.04)
            * Noble (24.04)

    * RedHat Family

        * Rocky Linux

            * 9

        * Fedora

            * 42

    * SUSE Family

        * openSUSE

            * Leap 15.6

    * Note: other versions are likely to work but have not been tested.

Role Variables
--------------

Flat variables are the defaults applied to every user. Per-user values are
merged recursively over these defaults.

```yaml
# Default theme and plugins
oh_my_zsh_theme: robbyrussell
oh_my_zsh_plugins:
  - git

# Default user state (present or absent)
oh_my_zsh_state: present

# Refresh mode: disabled, auto or reminder
oh_my_zsh_refresh_mode: disabled
oh_my_zsh_refresh_frequency: 13

# Refresh the .zshrc file when the upstream template changes
oh_my_zsh_refresh_zshrc: true

# Keep backups of the previous .zshrc
oh_my_zsh_backup_zshrc: true
oh_my_zsh_backup_keep_last_count: 10

# Set each user's login shell to zsh
oh_my_zsh_set_shell: true

# Default fregments appended to the end of each .zshrc
oh_my_zsh_zshrc_fregments: []

# Default scripts created in each user's home directory
oh_my_zsh_scripts: []

# oh-my-zsh upstream repository settings
oh_my_zsh_upstream_repository: 'https://github.com/ohmyzsh/ohmyzsh.git'
oh_my_zsh_upstream_revision: master
oh_my_zsh_upstream_manage: true

# Reset local commits/modifications in ~/.oh-my-zsh when updating.
# Untracked files such as ~/.oh-my-zsh/custom are preserved.
oh_my_zsh_upstream_force: true

# Reset local commits/modifications in custom plugin/theme clones when updating.
# Can be overridden per plugin/theme with a `force` key.
oh_my_zsh_custom_force: true

# Role configuration
oh_my_zsh:
  debug: false

  # Custom themes are cloned into ~/.oh-my-zsh/custom/themes.
  # revision defaults to master, force defaults to oh_my_zsh_custom_force.
  # file is required to create the theme symlink.
  custom_themes:
    - name: powerlevel10k
      repo: https://github.com/romkatv/powerlevel10k.git
      revision: master
      file: powerlevel10k.zsh-theme

  # Custom plugins are cloned into ~/.oh-my-zsh/custom/plugins.
  # revision defaults to master, force defaults to oh_my_zsh_custom_force.
  custom_plugins:
    - name: zsh-autosuggestions
      repo: https://github.com/zsh-users/zsh-autosuggestions.git
      revision: master

  # Scripts are created in the user's home directory.
  custom_scripts:
    - name: scripts.sh
      path: profile
      mode: '0755'
      content: |
        #!/bin/sh
        export EXAMPLE=1

  users:
    - name: example1
      state: present
      activate:
        theme: robbyrussell
        plugins:
          - git
      refresh:
        mode: reminder
        frequency: 3
        zshrc: true
      backup:
        zshrc: true
        keep_last_count: 10
      zshrc_fregments:
        - 'export EXAMPLE_FREGMENT=1'
    - name: example2
      state: absent
```

Per-user `activate.scripts` are merged with `custom_scripts` by script name.
Override any flat default per user by setting the matching key directly on the
user, for example `refresh.mode`, `refresh.frequency`, `backup.zshrc`,
`set_shell`, or `zshrc_fregments`.

Example Playbook
----------------

```yaml
- hosts: servers
  roles:
    - role: rehanone.ohmyzsh
      vars:
        oh_my_zsh:
          custom_plugins:
            - name: zsh-autosuggestions
              repo: https://github.com/zsh-users/zsh-autosuggestions.git
            - name: zsh-hist
              repo: https://github.com/marlonrichert/zsh-hist.git
            - name: zsh-syntax-highlighting
              repo: https://github.com/zsh-users/zsh-syntax-highlighting.git
          custom_themes:
            - name: powerlevel10k
              repo: https://github.com/romkatv/powerlevel10k.git
              file: powerlevel10k.zsh-theme
          users:
            - name: example
              activate:
                theme: powerlevel10k
                plugins:
                  - git
                  - virtualenv
                  - zsh-autosuggestions
                  - zsh-hist
                  - zsh-syntax-highlighting
              refresh:
                zshrc: true
```

More Roles From GantSign
------------------------

You can find more roles from GantSign on
[Ansible Galaxy](https://galaxy.ansible.com/gantsign).

Development & Testing
---------------------

This project uses [Molecule](http://molecule.readthedocs.io/) to aid in the
development and testing; the role is unit tested using
[Testinfra](http://testinfra.readthedocs.io/) and
[pytest](http://docs.pytest.org/).

To develop or test you'll need to have installed the following:

* Linux (e.g. [Ubuntu](http://www.ubuntu.com/))
* [Docker](https://www.docker.com/)
* [Python](https://www.python.org/) (including python-pip)
* [Ansible](https://www.ansible.com/)
* [Molecule](http://molecule.readthedocs.io/)

Because the above can be tricky to install, this project includes
[Molecule Wrapper](https://github.com/gantsign/molecule-wrapper). Molecule
Wrapper is a shell script that installs Molecule and it's dependencies (apart
from Linux) and then executes Molecule with the command you pass it.

To test this role using Molecule Wrapper run the following command from the
project root:

```bash
./moleculew test
```

Note: some of the dependencies need `sudo` permission to install.

License
-------

MIT

Author Information
------------------

John Freeman

GantSign Ltd.
Company No. 06109112 (registered in England)
