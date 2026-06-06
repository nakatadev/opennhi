import type { Metadata } from "../types/opennhi";
import type { Translation } from "../i18n";

export function DemoBanner({ metadata, t }: { metadata: Metadata | null; t: Translation }) {
  if (metadata?.mode !== "demo") {
    return null;
  }
  return <div className="demo-banner">{t.demoBanner}</div>;
}
