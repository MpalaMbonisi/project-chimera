# chimera_common

Baseline setup for all Project Chimera servers.

## What it does

- Updates the apt cache
- Creates an admin user
- Adds your SSH public key for that user
- Gives the user passwordless sudo

SSH hardening is handled separately by `geerlingguy.security`.

## Requirements

- Ubuntu hosts
- The `ansible.posix` collection
- Privilege escalation (`become: true`)

## Variables

| Variable | Default | Description |
|---|---|---|
| `chimera_common_username` | `chimera_admin` | Admin user to create |
| `chimera_common_public_key_file` | `~/.ssh/id_ed25519.pub` | Public key on the control node |

## Example

```yaml
- hosts: production
  become: true
  roles:
    - chimera_common
```

- Author Information: Mbonisi Mpala