import { useEffect, useMemo, useState } from "react";
import { DemoBanner } from "../components/DemoBanner";
import { FindingList } from "../components/FindingList";
import { IdentityTable } from "../components/IdentityTable";
import { SummaryCards } from "../components/SummaryCards";
import { DashboardCharts } from "../components/DashboardCharts";
import { getFindings, getIdentities, getMetadata, getSummary } from "../services/dataService";
import type { Language } from "../i18n";
import { translations } from "../i18n";
import type { Finding, Metadata, NonHumanIdentity, Summary } from "../types/opennhi";
import { IdentityDetail } from "./IdentityDetail";

function getInitialLanguage(): Language {
  const stored = localStorage.getItem("opennhi-language");
  if (stored === "pt" || stored === "en") {
    return stored;
  }
  return navigator.language.toLowerCase().startsWith("pt") ? "pt" : "en";
}

export function Dashboard() {
  const [summary, setSummary] = useState<Summary | null>(null);
  const [metadata, setMetadata] = useState<Metadata | null>(null);
  const [identities, setIdentities] = useState<NonHumanIdentity[]>([]);
  const [findings, setFindings] = useState<Finding[]>([]);
  const [selectedName, setSelectedName] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [language, setLanguage] = useState<Language>(getInitialLanguage);
  const t = translations[language];

  useEffect(() => {
    Promise.all([getSummary(), getMetadata(), getIdentities(), getFindings()])
      .then(([summaryData, metadataData, identityData, findingData]) => {
        setSummary(summaryData);
        setMetadata(metadataData);
        setIdentities(identityData);
        setFindings(findingData);
        setSelectedName(identityData[0]?.accountName ?? null);
      })
      .catch((err: Error) => setError(err.message));
  }, []);

  const selected = useMemo(
    () => identities.find((identity) => identity.accountName === selectedName) ?? null,
    [identities, selectedName]
  );

  function toggleLanguage() {
    const next = language === "en" ? "pt" : "en";
    localStorage.setItem("opennhi-language", next);
    setLanguage(next);
  }

  return (
    <main>
      <DemoBanner metadata={metadata} t={t} />
      <header className="app-header">
        <div>
          <span className="eyebrow">{t.identityAnalytics}</span>
          <h1>OpenNHI</h1>
          <p>{t.subtitle}</p>
        </div>
        <div className="header-actions">
          <button className="language-toggle" type="button" onClick={toggleLanguage} aria-label="Change language">
            <span className={language === "en" ? "active" : ""}>EN</span>
            <span className={language === "pt" ? "active" : ""}>PT</span>
          </button>
          <div className="scan-meta">
            <span>{t.scan}</span>
            <strong>{metadata?.scanId ?? t.loading}</strong>
          </div>
        </div>
      </header>
      {error ? <div className="error-box">{error}</div> : null}
      <SummaryCards summary={summary} t={t} />
      <DashboardCharts identities={identities} t={t} />
      <section className="workspace">
        <div className="panel table-panel">
          <div className="panel-heading">
            <div>
              <span className="eyebrow">{t.detectedAccounts}</span>
              <h2>{t.identities}</h2>
            </div>
            <span className="panel-count">{identities.length}</span>
          </div>
          <IdentityTable
            identities={identities}
            selected={selectedName}
            onSelect={(identity) => setSelectedName(identity.accountName)}
            t={t}
            language={language}
          />
        </div>
        <IdentityDetail identity={selected} t={t} language={language} />
      </section>
      <FindingList findings={findings} t={t} language={language} />
      <footer className="brand-footer">
        <div>
          <strong>{t.footerProduct}</strong>
          <span>{t.footerDescription}</span>
        </div>
        <span>{t.madeBy}</span>
      </footer>
    </main>
  );
}
