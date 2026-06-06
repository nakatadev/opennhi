# OpenNHI

## English

OpenNHI is a local-first, read-only open source tool to discover, classify and analyze non-human identities in SailPoint Identity Security Cloud and Active Directory/LDAP.

It helps IAM and IGA teams identify service accounts, technical users, orphan accounts, privileged service accounts, missing owners and governance gaps.

### Features

- Read-only SailPoint ISC extraction
- Read-only LDAP/Active Directory extraction
- Normalization of identities, accounts, entitlements and LDAP users
- Service account keyword detection
- Configurable LDAP OU search
- Non-human identity classification
- Rule-based risk scoring
- Local Llama analysis through Ollama
- Static React + Vite dashboard with charts
- No database required
- Local-first and read-only

### Installation

Install the local Llama runtime and model before running AI analysis:

```bash
ollama pull llama3.2:3b
```

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
pip install -e .

cd frontend
npm install
npm run build
cd ..
```

Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install -e .

cd frontend
npm install
npm run build
cd ..
```

### Configuration

Create local files from the examples:

```bash
cp examples/settings.example.yaml settings.yaml
cp examples/env.example .env
```

Fill in:

- `settings.yaml`: SailPoint tenant, LDAP host, base DN, OUs, filters, risk, AI and dashboard.
- `.env`: SailPoint and LDAP credentials.

### Usage

With the `.venv` active, run:

```bash
opennhi run
```

The local dashboard opens at:

```text
http://127.0.0.1:8585
```

### Security

OpenNHI is read-only, local-first and does not require a database. Extracted data is stored under `.opennhi/` and ignored by Git. `.env`, local settings, local mocks, generated dashboards, logs, raw exports and AI outputs are also ignored.

## Portugues

OpenNHI e uma ferramenta open source, local-first e read-only para descobrir, classificar e analisar identidades nao humanas em SailPoint Identity Security Cloud e Active Directory/LDAP.

Ela ajuda times de IAM e IGA a identificar contas de servico, usuarios tecnicos, contas orfas, contas privilegiadas, owners ausentes e lacunas de governanca.

### Funcionalidades

- Extracao read-only do SailPoint ISC
- Extracao read-only de LDAP/Active Directory
- Normalizacao de identities, accounts, entitlements e usuarios LDAP
- Deteccao de contas de servico por keywords
- Busca configuravel por OUs de LDAP
- Classificacao de identidades nao humanas
- Score de risco por regras
- Analise local com Llama via Ollama
- Dashboard estatico React + Vite com graficos
- Sem banco de dados
- Local-first e read-only

### Instalacao

Instale o runtime local do Llama e o modelo usado pelo OpenNHI antes de executar a analise com IA:

```bash
ollama pull llama3.2:3b
```

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
pip install -e .

cd frontend
npm install
npm run build
cd ..
```

Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install -e .

cd frontend
npm install
npm run build
cd ..
```

### Configuracao

Crie arquivos locais a partir dos exemplos:

```bash
copy examples\settings.example.yaml settings.yaml
copy examples\env.example .env
```

Linux/macOS:

```bash
cp examples/settings.example.yaml settings.yaml
cp examples/env.example .env
```

Preencha:

- `settings.yaml`: tenant SailPoint, LDAP host, base DN, OUs, filtros, risco, IA e dashboard.
- `.env`: credenciais SailPoint e LDAP.

### Uso

Com a `.venv` ativa, execute:

```bash
opennhi run
```

O dashboard local sera aberto em:

```text
http://127.0.0.1:8585
```

### Seguranca

OpenNHI e read-only, local-first e nao precisa de banco de dados. Dados extraidos ficam em `.opennhi/` e sao ignorados pelo Git. Arquivos `.env`, configuracoes locais, mocks locais, dashboards gerados, logs, exports brutos e outputs de IA tambem sao ignorados.

## Documentation

- [Getting started](docs/getting-started.md)
- [Configuration](docs/configuration.md)
- [Credentials](docs/credentials.md)
- [LDAP setup](docs/ldap-setup.md)
- [SailPoint setup](docs/sailpoint-setup.md)
- [Security](docs/security.md)
- [Open source](docs/open-source.md)

## License

MIT.

The MIT license grants open source usage rights for the software. Keep `LICENSE`
and `NOTICE` in the repository, use the correct copyright owner, and avoid
committing customer data, secrets or private demo datasets.
