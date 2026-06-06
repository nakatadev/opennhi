import type { RiskLevel } from "../types/opennhi";

export function RiskBadge({ level }: { level: RiskLevel }) {
  return <span className={`risk-badge risk-${level}`}>{level}</span>;
}
