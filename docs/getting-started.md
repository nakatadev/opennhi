# Getting Started / Primeiros Passos

## Portugues

### 1. Pre-requisitos

- Python 3.11+
- Node.js 20+
- npm
- Git
- Ollama instalado localmente
- Modelo `llama3.2:3b` baixado no Ollama
- Credenciais read-only do SailPoint ISC
- Usuario bind read-only no LDAP/Active Directory

### 2. Instalar o projeto

Na raiz do repositorio:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
pip install -e .
```

Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install -e .
```

Depois disso, o comando `opennhi` fica disponivel no ambiente Python ativo e pode ser executado de qualquer pasta enquanto a `.venv` estiver ativada.

### 3. Buildar o dashboard

```bash
cd frontend
npm install
npm run build
cd ..
```

### 4. Preparar Llama local

O OpenNHI usa o modelo local `llama3.2:3b` via Ollama. O usuario precisa instalar o Ollama e baixar esse modelo antes de executar a analise com IA.

```bash
ollama pull llama3.2:3b
ollama run llama3.2:3b
```

Se abrir o chat do modelo, digite:

```text
/bye
```

### 5. Configurar uso real

Windows:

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

- `settings.yaml`: SailPoint tenant, LDAP host, base DN, OUs, filtros, risco, IA e dashboard.
- `.env`: credenciais SailPoint e LDAP.

### 6. Executar

```bash
opennhi run
```

O dashboard abre localmente em:

```text
http://127.0.0.1:8585
```

## English

### 1. Prerequisites

- Python 3.11+
- Node.js 20+
- npm
- Git
- Ollama installed locally
- `llama3.2:3b` model pulled in Ollama
- Read-only SailPoint ISC credentials
- Read-only LDAP/Active Directory bind user

### 2. Install the project

From the repository root:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
pip install -e .
```

Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install -e .
```

After this, the `opennhi` command is available in the active Python environment and can be executed from any folder while the `.venv` is activated.

### 3. Build the dashboard

```bash
cd frontend
npm install
npm run build
cd ..
```

### 4. Prepare local Llama

OpenNHI uses the local `llama3.2:3b` model through Ollama. The user must install Ollama and pull this model before running AI analysis.

```bash
ollama pull llama3.2:3b
ollama run llama3.2:3b
```

If the model chat opens, type:

```text
/bye
```

### 5. Configure real usage

Windows:

```bash
copy examples\settings.example.yaml settings.yaml
copy examples\env.example .env
```

Linux/macOS:

```bash
cp examples/settings.example.yaml settings.yaml
cp examples/env.example .env
```

Fill in:

- `settings.yaml`: SailPoint tenant, LDAP host, base DN, OUs, filters, risk, AI and dashboard.
- `.env`: SailPoint and LDAP credentials.

### 6. Run

```bash
opennhi run
```

The dashboard opens locally at:

```text
http://127.0.0.1:8585
```
