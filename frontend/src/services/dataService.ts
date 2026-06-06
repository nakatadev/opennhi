import type { Finding, Metadata, NonHumanIdentity, Summary } from "../types/opennhi";

async function getJson<T>(path: string): Promise<T> {
  const separator = path.includes("?") ? "&" : "?";
  const response = await fetch(`${path}${separator}v=${Date.now()}`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Unable to load ${path}`);
  }
  return response.json() as Promise<T>;
}

export function getSummary() {
  return getJson<Summary>("/dashboard-data/summary.json");
}

export function getIdentities() {
  return getJson<NonHumanIdentity[]>("/dashboard-data/identities.json");
}

export function getFindings() {
  return getJson<Finding[]>("/dashboard-data/findings.json");
}

export function getRecommendations() {
  return getJson<{ accountName: string; recommendations: string[] }[]>("/dashboard-data/recommendations.json");
}

export function getMetadata() {
  return getJson<Metadata>("/dashboard-data/metadata.json");
}
