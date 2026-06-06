# Security / Seguranca

## Portugues

OpenNHI e local-first e read-only.

- Nao requer banco de dados.
- Dados extraidos ficam localmente em `.opennhi/`.
- `.opennhi/`, `.env`, configuracoes locais e mocks de demo sao ignorados pelo Git.
- O modo demo nao carrega credenciais.
- Scores baseados em regras continuam disponiveis para rastreabilidade.
- A analise Llama roda localmente via Ollama e consolida contexto, riscos e recomendacoes.
- Quando o Llama responde, o risco principal exibido no dashboard usa a resposta local da IA.
- Se o Ollama nao estiver disponivel, o dashboard informa a indisponibilidade e continua funcionando.

## English

OpenNHI is local-first and read-only.

- No database is required.
- Extracted data remains local under `.opennhi/`.
- `.opennhi/`, `.env`, local configs and demo mocks are ignored by Git.
- Demo mode does not load credentials.
- Rule-based scores remain available for traceability.
- Llama analysis runs locally through Ollama and consolidates context, risks and recommendations.
- When Llama responds, the main dashboard risk uses the local AI response.
- If Ollama is unavailable, the dashboard reports the unavailability and keeps working.
