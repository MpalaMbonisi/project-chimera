# chimera_firewall

Configures UFW on all Project Chimera servers.

## What it does

- Installs UFW
- Allows SSH
- Applies the rules defined for each host group
- Enables the firewall and denies other incoming traffic

## Requirements

- Ubuntu hosts
- The `community.general` collection
- Privilege escalation (`become: true`)

## Variables

| Variable | Default | Description |
|---|---|---|
| `chimera_firewall_ssh_port` | `22` | SSH port to keep open |
| `chimera_firewall_rules` | `[]` | Extra TCP ports to allow |

Each rule takes a `port` and an optional `from` source IP. Without `from`, any address can connect.

```yaml
chimera_firewall_rules:
  - port: 6379
    from: 192.168.122.13
```

Removing a rule from the list doesn't delete it from a server.

