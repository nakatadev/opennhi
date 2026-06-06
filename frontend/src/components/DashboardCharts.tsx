import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import type { Translation } from "../i18n";
import type { NonHumanIdentity, RiskLevel } from "../types/opennhi";

const riskColors: Record<RiskLevel, string> = {
  low: "#22c55e",
  medium: "#eab308",
  high: "#f97316",
  critical: "#f43f5e",
};

export function DashboardCharts({ identities, t }: { identities: NonHumanIdentity[]; t: Translation }) {
  const riskData = (["low", "medium", "high", "critical"] as RiskLevel[]).map((level) => ({
    name: level,
    value: identities.filter((identity) => identity.riskLevel === level).length,
  }));

  const sourceData = [
    { name: "LDAP", value: identities.filter((identity) => identity.sources.ldap).length },
    { name: "SailPoint", value: identities.filter((identity) => identity.sources.sailpoint).length },
    { name: "Both", value: identities.filter((identity) => identity.sources.ldap && identity.sources.sailpoint).length },
  ];

  return (
    <section className="chart-grid">
      <div className="panel chart-panel">
        <div className="panel-heading">
          <div>
            <span className="eyebrow">{t.riskEvidence}</span>
            <h2>{t.riskDistribution}</h2>
          </div>
        </div>
        <ResponsiveContainer width="100%" height={260}>
          <BarChart data={riskData}>
            <CartesianGrid stroke="rgba(255,255,255,0.08)" vertical={false} />
            <XAxis dataKey="name" stroke="#9aa7bf" tickLine={false} axisLine={false} />
            <YAxis allowDecimals={false} stroke="#9aa7bf" tickLine={false} axisLine={false} />
            <Tooltip contentStyle={{ background: "#151928", border: "1px solid rgba(124,92,191,0.35)", color: "#eef4ff" }} />
            <Bar dataKey="value" radius={[6, 6, 0, 0]}>
              {riskData.map((entry) => (
                <Cell key={entry.name} fill={riskColors[entry.name]} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="panel chart-panel">
        <div className="panel-heading">
          <div>
            <span className="eyebrow">{t.detectedAccounts}</span>
            <h2>{t.sourceCoverage}</h2>
          </div>
        </div>
        <ResponsiveContainer width="100%" height={260}>
          <PieChart>
            <Pie data={sourceData} dataKey="value" nameKey="name" innerRadius={58} outerRadius={92} paddingAngle={4}>
              {sourceData.map((entry, index) => (
                <Cell key={entry.name} fill={["#38bdf8", "#7c5cbf", "#22c55e"][index]} />
              ))}
            </Pie>
            <Tooltip contentStyle={{ background: "#151928", border: "1px solid rgba(124,92,191,0.35)", color: "#eef4ff" }} />
          </PieChart>
        </ResponsiveContainer>
        <div className="chart-legend">
          {sourceData.map((item, index) => (
            <span key={item.name}>
              <i style={{ background: ["#38bdf8", "#7c5cbf", "#22c55e"][index] }} />
              {item.name}: {item.value}
            </span>
          ))}
        </div>
      </div>
    </section>
  );
}
