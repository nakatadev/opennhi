export type RiskLevel = "low" | "medium" | "high" | "critical";

export interface Metadata {
  scanId: string;
  mode: "demo" | "local" | "production";
  startedAt: string;
  finishedAt?: string;
  sources: {
    ldap: boolean;
    sailpoint: boolean;
  };
  ai?: {
    enabled: boolean;
    available: boolean;
    provider?: string;
    model?: string;
    endpoint?: string;
    generatedInsights?: number;
    errors?: string[];
  };
}

export interface Summary {
  totalIdentities: number;
  nonHumanIdentities: number;
  ldapFound: number;
  sailpointFound: number;
  missingOwner: number;
  passwordNeverExpires: number;
  privilegedAccounts: number;
  highRisk: number;
  criticalRisk: number;
}

export interface NonHumanIdentity {
  accountName: string;
  displayName?: string;
  type: string;
  confidenceScore: number;
  riskScore: number;
  riskLevel: RiskLevel;
  riskSource?: "rules" | "llama";
  ruleBasedRiskScore?: number;
  ruleBasedRiskLevel?: RiskLevel;
  sources: {
    ldap: boolean;
    sailpoint: boolean;
  };
  owner?: string | null;
  lastLogonDays?: number | null;
  mainFinding?: string;
  findings: string[];
  recommendations: string[];
  aiInsights?: {
    enabled: boolean;
    available: boolean;
    provider?: string;
    model?: string;
    summary?: string | null;
    summaryPt?: string | null;
    summaryEn?: string | null;
    riskScore?: number | null;
    riskLevel?: RiskLevel | null;
    risks?: string[];
    risksPt?: string[];
    risksEn?: string[];
    recommendations?: string[];
    recommendationsPt?: string[];
    recommendationsEn?: string[];
    rationale?: string | null;
    rationalePt?: string | null;
    rationaleEn?: string | null;
  };
}

export interface Finding {
  id: string;
  accountName: string;
  type: string;
  severity: RiskLevel;
  evidence: string;
  recommendation: string;
}
