# Configuration / Configuracao

## Portugues

Use `settings.yaml` para configurar comportamento da ferramenta, fontes de dados, filtros, regras de risco e dashboard.

Crie o arquivo local:

```bash
copy examples\settings.example.yaml settings.yaml
```

Linux/macOS:

```bash
cp examples/settings.example.yaml settings.yaml
```

`settings.yaml` e ignorado pelo Git. Ele pode conter nomes internos de tenant, dominios, OUs e padroes da empresa.

### `app`

O que preencher:

- `output_dir`: onde os scans locais serao salvos. Padrao: `.opennhi`.
- `dashboard_port`: porta local do dashboard. Padrao: `8585`.
- `auto_open_browser`: se o navegador deve abrir automaticamente.
- `mode`: use `local` para uso real local. O comando `opennhi demo` forca `demo`.

Exemplo:

```yaml
app:
  output_dir: ".opennhi"
  dashboard_port: 8585
  auto_open_browser: true
  mode: "local"
```

### `search`

O que preencher:

- `service_account_keywords`: padroes usados para encontrar contas tecnicas.
- `exclude_keywords`: palavras que reduzem falso positivo.
- `min_confidence_score`: score minimo para classificar como non-human identity.

Adicione padroes usados na sua empresa, por exemplo `svc_`, `app_`, `bot_`, `rpa_`, `int_`.

### `ldap`

O que preencher:

- `enabled`: `true` para usar LDAP/AD.
- `host`: URL do servidor LDAP, por exemplo `ldap://dc01.company.local`.
- `port`: `389` para LDAP ou `636` para LDAPS.
- `use_ssl`: `true` quando usar LDAPS.
- `base_dn`: base do diretorio, por exemplo `DC=company,DC=local`.
- `service_account_ous`: OUs onde contas tecnicas costumam ficar.
- `search_filter`: filtro LDAP, normalmente `(objectClass=user)`.
- `attributes`: atributos que serao lidos.

Importante: use um bind user read-only. OpenNHI nao deve modificar nada no AD.

### `sailpoint`

O que preencher:

- `enabled`: `true` para usar SailPoint.
- `tenant_url`: URL do tenant ISC.
- `search_sources`: nomes das sources que devem ser analisadas.
- `identity_filters.keywords`: keywords para filtrar identities.
- `account_filters.include_disabled`: incluir contas desabilitadas ou nao.
- `account_filters.include_orphan_accounts`: incluir contas sem identity linkada.

Use credenciais com permissao read-only.

### `risk`

O que preencher:

- `weights`: peso de cada finding no score final.
- `privileged_group_keywords`: palavras usadas para detectar grupos privilegiados.

O score de regras continua disponivel para rastreabilidade. Quando o Llama responde, o dashboard passa a exibir o score e o nivel de risco retornados pela IA local como risco principal, mantendo `ruleBasedRiskScore` nos dados gerados.

### `recommendations`

O que preencher:

- `enabled`: habilita recomendacoes.
- `mode`: mantenha `rule_based` no MVP.

### `ai`

O que preencher:

- `enabled`: `true` para usar Llama via Ollama local.
- `provider`: use `ollama` no MVP.
- `model`: modelo local, por exemplo `llama3.2:3b`.
- `endpoint`: endpoint local do Ollama, normalmente `http://localhost:11434`.
- `timeout_seconds`: tempo maximo de espera por resposta do modelo. Use `180` ou mais para maquinas locais mais lentas.
- `max_identities_per_scan`: limite de contas enviadas ao Llama por scan. Use `10` no MVP para evitar sobrecarga local.
- `store_ai_outputs`: mantenha `false` se nao quiser armazenar saidas de IA.

Exemplo:

```yaml
ai:
  enabled: true
  provider: "ollama"
  model: "llama3.2:3b"
  endpoint: "http://localhost:11434"
  timeout_seconds: 180
  max_identities_per_scan: 10
  store_ai_outputs: false
```

### Arquivos locais ignorados

Nao envie para o repositorio remoto:

- `.env`
- `settings.yaml`
- `.opennhi/`
- `mock_data/`
- `frontend/dist/`
- logs, exports e scans gerados

## English

Use `settings.yaml` to configure tool behavior, data sources, filters, risk rules and dashboard.

Create the local file:

```bash
copy examples\settings.example.yaml settings.yaml
```

Linux/macOS:

```bash
cp examples/settings.example.yaml settings.yaml
```

`settings.yaml` is ignored by Git. It may contain internal tenant names, domains, OUs and company-specific patterns.

### `app`

What to fill in:

- `output_dir`: where local scans will be saved. Default: `.opennhi`.
- `dashboard_port`: local dashboard port. Default: `8585`.
- `auto_open_browser`: whether the browser should open automatically.
- `mode`: use `local` for real local usage. `opennhi demo` forces `demo`.

Example:

```yaml
app:
  output_dir: ".opennhi"
  dashboard_port: 8585
  auto_open_browser: true
  mode: "local"
```

### `search`

What to fill in:

- `service_account_keywords`: patterns used to find technical accounts.
- `exclude_keywords`: words that reduce false positives.
- `min_confidence_score`: minimum score to classify as a non-human identity.

Add patterns used by your company, such as `svc_`, `app_`, `bot_`, `rpa_`, `int_`.

### `ldap`

What to fill in:

- `enabled`: `true` to use LDAP/AD.
- `host`: LDAP server URL, for example `ldap://dc01.company.local`.
- `port`: `389` for LDAP or `636` for LDAPS.
- `use_ssl`: `true` when using LDAPS.
- `base_dn`: directory base, for example `DC=company,DC=local`.
- `service_account_ous`: OUs where technical accounts usually live.
- `search_filter`: LDAP filter, usually `(objectClass=user)`.
- `attributes`: attributes to read.

Important: use a read-only bind user. OpenNHI must not modify anything in AD.

### `sailpoint`

What to fill in:

- `enabled`: `true` to use SailPoint.
- `tenant_url`: ISC tenant URL.
- `search_sources`: source names to analyze.
- `identity_filters.keywords`: keywords to filter identities.
- `account_filters.include_disabled`: whether to include disabled accounts.
- `account_filters.include_orphan_accounts`: whether to include accounts without linked identities.

Use credentials with read-only permissions.

### `risk`

What to fill in:

- `weights`: weight for each finding in the final score.
- `privileged_group_keywords`: words used to detect privileged groups.

The rule-based score remains available for traceability. When Llama responds, the dashboard displays the local AI score and risk level as the main risk, while keeping `ruleBasedRiskScore` in the generated data.

### `recommendations`

What to fill in:

- `enabled`: enables recommendations.
- `mode`: keep `rule_based` in the MVP.

### `ai`

What to fill in:

- `enabled`: `true` to use Llama through local Ollama.
- `provider`: use `ollama` in the MVP.
- `model`: local model, for example `llama3.2:3b`.
- `endpoint`: local Ollama endpoint, usually `http://localhost:11434`.
- `timeout_seconds`: maximum wait time for model responses. Use `180` or more for slower local machines.
- `max_identities_per_scan`: account limit sent to Llama per scan. Use `10` in the MVP to avoid local overload.
- `store_ai_outputs`: keep `false` if you do not want to store AI outputs.

Example:

```yaml
ai:
  enabled: true
  provider: "ollama"
  model: "llama3.2:3b"
  endpoint: "http://localhost:11434"
  timeout_seconds: 180
  max_identities_per_scan: 10
  store_ai_outputs: false
```

### Ignored local files

Do not push to the remote repository:

- `.env`
- `settings.yaml`
- `.opennhi/`
- `mock_data/`
- `frontend/dist/`
- generated logs, exports and scans
