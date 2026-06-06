# LDAP Setup / Configuracao LDAP

## Portugues

Configure:

- host e porta LDAP
- bind user
- bind password
- base DN
- OUs de contas de servico
- filtro de busca
- atributos lidos

Se nenhuma OU de conta de servico for configurada, o OpenNHI pode buscar a partir do `base_dn`, mas isso pode aumentar falsos positivos.

## English

Configure:

- LDAP host and port
- bind user
- bind password
- base DN
- service account OUs
- search filter
- attributes to read

If no service account OU is configured, OpenNHI can search from `base_dn`, but this may increase false positives.
