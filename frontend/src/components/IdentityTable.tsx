import type { Language, Translation } from "../i18n";
import { translateFinding } from "../i18n";
import type { NonHumanIdentity } from "../types/opennhi";
import { RiskBadge } from "./RiskBadge";

export function IdentityTable({
  identities,
  selected,
  onSelect,
  t,
  language,
}: {
  identities: NonHumanIdentity[];
  selected: string | null;
  onSelect: (identity: NonHumanIdentity) => void;
  t: Translation;
  language: Language;
}) {
  return (
    <div className="table-shell">
      <table>
        <thead>
          <tr>
            <th>{t.account}</th>
            <th>{t.confidence}</th>
            <th>{t.risk}</th>
            <th>LDAP</th>
            <th>SailPoint</th>
            <th>{t.mainFinding}</th>
          </tr>
        </thead>
        <tbody>
          {identities.map((identity) => (
            <tr
              key={identity.accountName}
              className={selected === identity.accountName ? "selected" : ""}
              onClick={() => onSelect(identity)}
            >
              <td>{identity.accountName}</td>
              <td>{identity.confidenceScore}</td>
              <td>
                <RiskBadge level={identity.riskLevel} />
              </td>
              <td>{identity.sources.ldap ? t.yes : t.no}</td>
              <td>{identity.sources.sailpoint ? t.yes : t.no}</td>
              <td>{identity.mainFinding ? translateFinding(identity.mainFinding, language) : t.none}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
