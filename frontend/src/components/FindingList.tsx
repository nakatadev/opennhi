import { useState } from "react";
import type { Language, Translation } from "../i18n";
import { translateEvidence, translateFinding, translateRecommendation } from "../i18n";
import type { Finding } from "../types/opennhi";
import { RiskBadge } from "./RiskBadge";

function CollapsibleText({ text, t }: { text: string; t: Translation }) {
  const [expanded, setExpanded] = useState(false);
  const shouldCollapse = text.length > 150;
  const visibleText = shouldCollapse && !expanded ? `${text.slice(0, 150).trim()}...` : text;

  return (
    <p className="finding-evidence">
      {visibleText}
      {shouldCollapse ? (
        <button className="read-more-button" type="button" onClick={() => setExpanded((value) => !value)}>
          {expanded ? t.showLess : t.readMore}
        </button>
      ) : null}
    </p>
  );
}

export function FindingList({ findings, t, language }: { findings: Finding[]; t: Translation; language: Language }) {
  return (
    <section className="panel">
      <div className="panel-heading">
        <div>
          <span className="eyebrow">{t.riskEvidence}</span>
          <h2>{t.findings}</h2>
        </div>
        <span className="panel-count">{findings.length}</span>
      </div>
      <div className="finding-list">
        {findings.map((finding) => (
          <article key={finding.id} className="finding-item">
            <div>
              <strong>{finding.accountName}</strong>
              <span>{translateFinding(finding.type, language)}</span>
            </div>
            <RiskBadge level={finding.severity} />
            <CollapsibleText text={translateEvidence(finding.type, finding.evidence, language)} t={t} />
            <small>{translateRecommendation(finding.type, language)}</small>
          </article>
        ))}
      </div>
    </section>
  );
}
