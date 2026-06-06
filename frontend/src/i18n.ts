export type Language = "en" | "pt";

export const translations = {
  en: {
    identityAnalytics: "Non-Human Identity Governance",
    subtitle: "Discover service accounts, ownership gaps and access risk across IAM sources",
    scan: "Scan",
    loading: "loading",
    detectedAccounts: "Detected accounts",
    identities: "Identities",
    riskEvidence: "Risk evidence",
    findings: "Findings",
    riskDistribution: "Risk distribution",
    sourceCoverage: "Source coverage",
    madeBy: "Made by Rodrigo Nakata",
    footerProduct: "OpenNHI",
    footerDescription: "Local-first NHI discovery for IAM and IGA teams",
    readMore: "Read more",
    showLess: "Show less",
    details: "Details",
    accountContext: "Account context",
    selectAccount: "Select an account to inspect findings and recommendations.",
    confidence: "Confidence",
    owner: "Owner",
    missing: "missing",
    sources: "Sources",
    recommendations: "Recommendations",
    llamaAnalysis: "Llama analysis",
    aiUnavailable: "Llama/Ollama is enabled, but no local response was generated for this account.",
    aiRisk: "AI risk",
    riskSource: "Risk source",
    ruleBasedRisk: "Rule-based risk",
    aiRationale: "Rationale",
    aiRisks: "AI identified risks",
    aiRecommendations: "AI recommendations",
    account: "Account",
    risk: "Risk",
    mainFinding: "Main finding",
    yes: "yes",
    no: "no",
    none: "none",
    totalIdentities: "Total identities",
    nonHumanIdentities: "Non-human identities",
    missingOwners: "Missing owners",
    privilegedAccounts: "Privileged accounts",
    criticalRisk: "Critical risk",
    demoBanner: "DEMO MODE - MOCK DATA - NOT PRODUCTION",
  },
  pt: {
    identityAnalytics: "Governanca de Identidades Nao Humanas",
    subtitle: "Descubra contas de servico, lacunas de ownership e riscos de acesso em fontes IAM",
    scan: "Scan",
    loading: "carregando",
    detectedAccounts: "Contas detectadas",
    identities: "Identidades",
    riskEvidence: "Evidencias de risco",
    findings: "Achados",
    riskDistribution: "Distribuicao de risco",
    sourceCoverage: "Cobertura de fontes",
    madeBy: "Feito por Rodrigo Nakata",
    footerProduct: "OpenNHI",
    footerDescription: "Descoberta local-first de NHIs para times de IAM e IGA",
    readMore: "Ler mais",
    showLess: "Mostrar menos",
    details: "Detalhes",
    accountContext: "Contexto da conta",
    selectAccount: "Selecione uma conta para inspecionar achados e recomendacoes.",
    confidence: "Confianca",
    owner: "Owner",
    missing: "ausente",
    sources: "Fontes",
    recommendations: "Recomendacoes",
    llamaAnalysis: "Analise Llama",
    aiUnavailable: "Llama/Ollama esta habilitado, mas nenhuma resposta local foi gerada para esta conta.",
    aiRisk: "Risco IA",
    riskSource: "Fonte do risco",
    ruleBasedRisk: "Risco por regras",
    aiRationale: "Racional",
    aiRisks: "Riscos identificados pela IA",
    aiRecommendations: "Recomendacoes da IA",
    account: "Conta",
    risk: "Risco",
    mainFinding: "Principal achado",
    yes: "sim",
    no: "nao",
    none: "nenhum",
    totalIdentities: "Total de identidades",
    nonHumanIdentities: "Identidades nao humanas",
    missingOwners: "Owners ausentes",
    privilegedAccounts: "Contas privilegiadas",
    criticalRisk: "Risco critico",
    demoBanner: "MODO DEMO - DADOS MOCKADOS - NAO PRODUCAO",
  },
} as const;

export type Translation = Record<keyof typeof translations.en, string>;

export const findingLabels: Record<Language, Record<string, string>> = {
  en: {
    missing_owner: "Missing owner",
    missing_description: "Missing description",
    password_never_expires: "Password never expires",
    inactive_90_days: "Inactive for 90+ days",
    inactive_180_days: "Inactive for 180+ days",
    privileged_group: "Privileged group",
    found_in_ldap_not_in_sailpoint: "Found in LDAP, missing in SailPoint",
    found_in_sailpoint_not_in_ldap: "Found in SailPoint, missing in LDAP",
    has_spn: "Has SPN",
    orphan_account: "Orphan account",
    too_many_groups: "Too many groups",
  },
  pt: {
    missing_owner: "Owner ausente",
    missing_description: "Descricao ausente",
    password_never_expires: "Senha nunca expira",
    inactive_90_days: "Inativa ha 90+ dias",
    inactive_180_days: "Inativa ha 180+ dias",
    privileged_group: "Grupo privilegiado",
    found_in_ldap_not_in_sailpoint: "Encontrada no LDAP, ausente no SailPoint",
    found_in_sailpoint_not_in_ldap: "Encontrada no SailPoint, ausente no LDAP",
    has_spn: "Possui SPN",
    orphan_account: "Conta orfa",
    too_many_groups: "Muitos grupos",
  },
};

export const recommendationLabels: Record<Language, Record<string, string>> = {
  en: {
    missing_owner: "Define a technical owner and a business owner for this account.",
    missing_description: "Document the application, purpose, owner and lifecycle expectations for this account.",
    password_never_expires: "Validate whether this account can migrate to gMSA or implement a formal password rotation policy.",
    privileged_group: "Review privileged group membership and apply least privilege.",
    found_in_ldap_not_in_sailpoint: "Evaluate onboarding this account into SailPoint governance or document an exception.",
    found_in_sailpoint_not_in_ldap: "Validate whether the account is stale, deleted or mapped to another source identifier.",
    inactive_90_days: "Confirm whether the account is still required and document expected usage.",
    inactive_180_days: "Validate whether the account is still necessary; otherwise plan controlled deactivation.",
    has_spn: "Review SPN usage and ownership to reduce Kerberos-related exposure.",
    orphan_account: "Link the account to an accountable identity or remediate the orphan account.",
    too_many_groups: "Review group sprawl and remove unnecessary access.",
  },
  pt: {
    missing_owner: "Defina um owner tecnico e um owner de negocio para esta conta.",
    missing_description: "Documente aplicacao, finalidade, owner e expectativas de ciclo de vida desta conta.",
    password_never_expires: "Valide se a conta pode migrar para gMSA ou implemente uma politica formal de rotacao de senha.",
    privileged_group: "Revise a participacao em grupos privilegiados e aplique menor privilegio.",
    found_in_ldap_not_in_sailpoint: "Avalie incluir a conta na governanca do SailPoint ou documente uma excecao.",
    found_in_sailpoint_not_in_ldap: "Valide se a conta esta obsoleta, removida ou mapeada para outro identificador.",
    inactive_90_days: "Confirme se a conta ainda e necessaria e documente o uso esperado.",
    inactive_180_days: "Valide se a conta ainda e necessaria; caso contrario, planeje uma desativacao controlada.",
    has_spn: "Revise o uso e a propriedade do SPN para reduzir exposicao relacionada a Kerberos.",
    orphan_account: "Vincule a conta a uma identidade responsavel ou remedeie a conta orfa.",
    too_many_groups: "Revise excesso de grupos e remova acessos desnecessarios.",
  },
};

export const evidenceLabels: Record<Language, Record<string, string>> = {
  en: {
    missing_owner: "No owner was found in LDAP or SailPoint attributes.",
    missing_description: "No business or technical description was found.",
    password_never_expires: "LDAP attributes indicate password never expires.",
    privileged_group: "Account belongs to a group that matches privileged keywords.",
    found_in_ldap_not_in_sailpoint: "Account exists in LDAP but was not found in SailPoint.",
    found_in_sailpoint_not_in_ldap: "Account exists in SailPoint but was not found in LDAP.",
    has_spn: "Account has Service Principal Name values.",
    orphan_account: "SailPoint account has no linked identity.",
    too_many_groups: "Account has more than 15 group or entitlement assignments.",
  },
  pt: {
    missing_owner: "Nenhum owner foi encontrado nos atributos de LDAP ou SailPoint.",
    missing_description: "Nenhuma descricao tecnica ou de negocio foi encontrada.",
    password_never_expires: "Atributos LDAP indicam que a senha nunca expira.",
    privileged_group: "A conta pertence a um grupo que corresponde a keywords privilegiadas.",
    found_in_ldap_not_in_sailpoint: "A conta existe no LDAP, mas nao foi encontrada no SailPoint.",
    found_in_sailpoint_not_in_ldap: "A conta existe no SailPoint, mas nao foi encontrada no LDAP.",
    has_spn: "A conta possui valores de Service Principal Name.",
    orphan_account: "A conta do SailPoint nao possui identidade vinculada.",
    too_many_groups: "A conta possui mais de 15 grupos ou atribuicoes de entitlement.",
  },
};

const recommendationToType = new Map(
  Object.entries(recommendationLabels.en).map(([type, text]) => [text, type])
);

export function translateFinding(type: string, language: Language) {
  return findingLabels[language][type] ?? type;
}

export function translateEvidence(type: string, fallback: string, language: Language) {
  return evidenceLabels[language][type] ?? fallback;
}

export function translateRecommendation(typeOrText: string, language: Language) {
  const type = recommendationLabels[language][typeOrText] ? typeOrText : recommendationToType.get(typeOrText);
  return type ? recommendationLabels[language][type] : typeOrText;
}
