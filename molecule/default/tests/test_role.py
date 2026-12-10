import pytest
import re

PRESENT_USERS = [
    'test_usr1',
    'test_usr2',
    'test_usr4',
    'test_usr6',
]

ABSENT_USERS = [
    'test_usr3',
    'test_usr5',
]


@pytest.mark.parametrize('name', PRESENT_USERS)
def test_oh_my_zsh_state(host, name):
    oh_my_zsh = host.file('/home/' + name + '/.oh-my-zsh')
    assert oh_my_zsh.exists
    assert oh_my_zsh.is_directory
    assert oh_my_zsh.user == name
    assert oh_my_zsh.group in [name, 'users']


@pytest.mark.parametrize('name', ABSENT_USERS)
def test_oh_my_zsh_is_not_installed_for_absent_users(host, name):
    oh_my_zsh = host.file('/home/' + name + '/.oh-my-zsh')
    zshrc = host.file('/home/' + name + '/.zshrc')
    assert not oh_my_zsh.exists
    assert not zshrc.exists
    assert 'zsh' not in host.user(name).shell


@pytest.mark.parametrize(
    'name,theme,plugins,refresh_mode,refresh_frequency',
    [
        (
            'test_usr1',
            'test_theme1',
            'test_plugin1 test_plugin2',
            'disabled',
            '13',
        ),
        (
            'test_usr2',
            'test_theme2',
            'test_plugin3 test_plugin4',
            'auto',
            '31',
        ),
        (
            'test_usr6',
            'test_theme3',
            'test_plugin5',
            'reminder',
            '5',
        ),
    ])
def test_oh_my_zsh_config(host, name, theme, plugins,
                          refresh_mode, refresh_frequency):
    zshrc = host.file('/home/' + name + '/.zshrc')
    assert zshrc.exists
    assert zshrc.is_file
    assert zshrc.user == name
    assert zshrc.group in [name, 'users']
    assert zshrc.contains(theme)
    assert zshrc.contains(plugins)

    pattern = f"zstyle ':omz:update' mode {refresh_mode}"
    pattern = r'^' + re.escape(pattern) + r'$'
    assert re.search(pattern, zshrc.content_string, re.MULTILINE), (
        f"{name}: Pattern '{pattern}' not found in {zshrc.content_string}")

    pattern = f"zstyle ':omz:update' frequency {refresh_frequency}"
    if refresh_mode == 'disabled':
        pattern = f'# {pattern}'
    pattern = r'^' + re.escape(pattern) + r'$'
    assert re.search(pattern, zshrc.content_string, re.MULTILINE), (
        f"{name}: Pattern '{pattern}' not found in {zshrc.content_string}")


def test_oh_my_zshrc_preserved_when_refresh_disabled(host):
    zshrc = host.file('/home/test_usr4/.zshrc')
    assert zshrc.exists
    assert zshrc.contains('# PRESERVED BY TEST')


@pytest.mark.parametrize('name', PRESENT_USERS)
def test_oh_my_zsh_fregments(host, name):
    zshrc = host.file('/home/' + name + '/.zshrc')
    assert zshrc.contains(
        'BEGIN ANSIBLE MANAGED BLOCK: oh-my-zsh fregments')
    assert zshrc.contains('export OH_MY_ZSH_TEST=fregment')


def test_oh_my_zsh_scripts(host):
    script = host.file('/home/test_usr1/bin/test_script.sh')
    assert script.exists
    assert script.is_file
    assert script.user == 'test_usr1'
    assert script.mode == 0o750
    assert script.contains('echo test')


def test_oh_my_zshrc_backups_are_cleaned(host):
    result = host.run('ls -1 /home/test_usr1/.zshrc.[0-9]* | wc -l')
    assert result.rc == 0
    assert result.stdout.strip() == '10'


def test_console_setup(host):
    # console-setup is Debian family specific
    if host.file('/etc/debian_version').exists:
        setup = host.file('/etc/default/console-setup')
        assert setup.exists
        assert setup.is_file
        assert setup.user == 'root'
        assert setup.group == 'root'
        assert setup.contains('CHARMAP="UTF-8"')
