import type { Language, Translation } from "../i18n";
import { translateRecommendation } from "../i18n";
import type { NonHumanIdentity } from "../types/opennhi";
import { RiskBadge } from "../components/RiskBadge";

export function IdentityDetail({
  identity,
  t,
  language,
}: {
  identity: NonHumanIdentity | null;
  t: Translation;
  language: Language;
}) {
  if (!identity) {
    return (
      <aside className="detail-panel">
        <span className="eyebrow">{t.accountContext}</span>
        <h2>{t.details}</h2>
        <p>{t.selectAccount}</p>
      </aside>
    );
  }

  const aiSummary =
    language === "pt"
      ? identity.aiInsights?.summaryPt ?? identity.aiInsights?.summary ?? ""
      : identity.aiInsights?.summaryEn ?? identity.aiInsights?.summary ?? "";
  const aiRationale =
    language === "pt"
      ? identity.aiInsights?.rationalePt ?? identity.aiInsights?.rationale ?? t.none
      : identity.aiInsights?.rationaleEn ?? identity.aiInsights?.rationale ?? t.none;
  const aiRisks =
    language === "pt"
      ? identity.aiInsights?.risksPt?.length
        ? identity.aiInsights.risksPt
        : identity.aiInsights?.risks ?? []
      : identity.aiInsights?.risksEn?.length
        ? identity.aiInsights.risksEn
        : identity.aiInsights?.risks ?? [];
  const aiRecommendations =
    language === "pt"
      ? identity.aiInsights?.recommendationsPt?.length
        ? identity.aiInsights.recommendationsPt
        : identity.aiInsights?.recommendations ?? []
      : identity.aiInsights?.recommendationsEn?.length
        ? identity.aiInsights.recommendationsEn
        : identity.aiInsights?.recommendations ?? [];

  return (
    <aside className="detail-panel">
      <div className="detail-title">
        <div>
          <span className="eyebrow">{t.accountContext}</span>
          <h2>{identity.accountName}</h2>
        </div>
        <RiskBadge level={identity.riskLevel} />
      </div>
      <dl>
        <dt>{t.confidence}</dt>
        <dd>{identity.confidenceScore}</dd>
        <dt>{t.owner}</dt>
        <dd>{identity.owner ?? t.missing}</dd>
        <dt>{t.sources}</dt>
        <dd>
          LDAP {identity.sources.ldap ? t.yes : t.no} / SailPoint {identity.sources.sailpoint ? t.yes : t.no}
        </dd>
        <dt>{t.riskSource}</dt>
        <dd>{identity.riskSource === "llama" ? "Llama" : "Rules"}</dd>
      </dl>
      <h3>{t.recommendations}</h3>
      <ul>
        {identity.recommendations.map((item) => (
          <li key={item}>{translateRecommendation(item, language)}</li>
        ))}
      </ul>
      <section className="ai-panel">
        <div className="ai-panel-title">
          <h3>{t.llamaAnalysis}</h3>
          {identity.aiInsights?.available && identity.aiInsights.riskLevel ? (
            <RiskBadge level={identity.aiInsights.riskLevel} />
          ) : null}
        </div>
        {identity.aiInsights?.available ? (
          <>
            <p>{aiSummary}</p>
            <dl>
              <dt>{t.aiRisk}</dt>
              <dd>{identity.aiInsights.riskScore ?? t.none}</dd>
              <dt>{t.ruleBasedRisk}</dt>
              <dd>{identity.ruleBasedRiskScore ?? identity.riskScore}</dd>
              <dt>{t.aiRationale}</dt>
              <dd>{aiRationale}</dd>
            </dl>
            <h3>{t.aiRisks}</h3>
            <ul>
              {aiRisks.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
            <h3>{t.aiRecommendations}</h3>
            <ul>
              {aiRecommendations.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </>
        ) : (
          <p>{identity.aiInsights?.rationale ?? t.aiUnavailable}</p>
        )}
      </section>
    </aside>
  );
}
