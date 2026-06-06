import { AlertTriangle, Database, KeyRound, ShieldAlert, UsersRound } from "lucide-react";
import type { Translation } from "../i18n";
import type { Summary } from "../types/opennhi";

const items = [
  ["totalIdentities", "totalIdentities", UsersRound],
  ["nonHumanIdentities", "nonHumanIdentities", KeyRound],
  ["missingOwner", "missingOwners", AlertTriangle],
  ["privilegedAccounts", "privilegedAccounts", ShieldAlert],
  ["criticalRisk", "criticalRisk", Database],
] as const;

export function SummaryCards({ summary, t }: { summary: Summary | null; t: Translation }) {
  return (
    <section className="summary-grid">
      {items.map(([key, labelKey, Icon]) => (
        <div className="summary-card" key={key}>
          <div className="summary-icon">
            <Icon size={18} />
          </div>
          <span>{t[labelKey]}</span>
          <strong>{summary?.[key] ?? 0}</strong>
        </div>
      ))}
    </section>
  );
}
