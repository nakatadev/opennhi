from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


DEFAULT_KEYWORDS = [
    "svc",
    "svc_",
    "svc-",
    "service",
    "service_account",
    "user_service",
    "usr_svc",
    "app",
    "bot",
    "robot",
    "rpa",
    "batch",
    "job",
    "api",
    "integration",
    "sync",
    "scheduler",
    "automation",
    "etl",
    "backup",
    "sql",
    "sap",
    "jenkins",
    "gitlab",
    "github",
]


class AppConfig(BaseModel):
    name: str = "OpenNHI"
    output_dir: str = ".opennhi"
    dashboard_port: int = 8585
    auto_open_browser: bool = True
    mode: str = "local"


class SearchConfig(BaseModel):
    service_account_keywords: list[str] = Field(default_factory=lambda: DEFAULT_KEYWORDS.copy())
    exclude_keywords: list[str] = Field(default_factory=lambda: ["employee", "contractor", "human", "pessoa"])
    min_confidence_score: int = 60


class LdapConfig(BaseModel):
    enabled: bool = True
    host: str = "ldap://dc01.company.local"
    port: int = 389
    use_ssl: bool = False
    base_dn: str = "DC=company,DC=local"
    service_account_ous: list[str] = Field(
        default_factory=lambda: [
            "OU=Service Accounts,DC=company,DC=local",
            "OU=Applications,DC=company,DC=local",
            "OU=Robots,DC=company,DC=local",
            "OU=Integrations,DC=company,DC=local",
            "OU=Technical Users,DC=company,DC=local",
        ]
    )
    search_filter: str = "(objectClass=user)"
    attributes: list[str] = Field(default_factory=list)


class SailPointConfig(BaseModel):
    enabled: bool = True
    tenant_url: str = "https://company.api.identitynow.com"
    search_sources: list[str] = Field(default_factory=list)
    identity_filters: dict[str, Any] = Field(default_factory=dict)
    account_filters: dict[str, Any] = Field(default_factory=dict)


class RiskConfig(BaseModel):
    weights: dict[str, int] = Field(
        default_factory=lambda: {
            "missing_owner": 25,
            "missing_description": 10,
            "password_never_expires": 20,
            "inactive_90_days": 10,
            "inactive_180_days": 20,
            "privileged_group": 30,
            "found_in_ldap_not_in_sailpoint": 30,
            "found_in_sailpoint_not_in_ldap": 15,
            "has_spn": 15,
            "no_recent_review": 20,
            "too_many_groups": 10,
            "orphan_account": 25,
        }
    )
    privileged_group_keywords: list[str] = Field(
        default_factory=lambda: [
            "admin",
            "domain admins",
            "enterprise admins",
            "privileged",
            "root",
            "superuser",
            "operator",
            "production",
            "prod_admin",
            "security",
            "sql_admin",
            "sap_admin",
        ]
    )


class RecommendationsConfig(BaseModel):
    enabled: bool = True
    mode: str = "rule_based"


class AiConfig(BaseModel):
    enabled: bool = True
    provider: str = "ollama"
    model: str = "llama3.2:3b"
    endpoint: str = "http://localhost:11434"
    timeout_seconds: int = 180
    max_identities_per_scan: int = 10
    store_ai_outputs: bool = False


class Settings(BaseModel):
    app: AppConfig = Field(default_factory=AppConfig)
    search: SearchConfig = Field(default_factory=SearchConfig)
    ldap: LdapConfig = Field(default_factory=LdapConfig)
    sailpoint: SailPointConfig = Field(default_factory=SailPointConfig)
    risk: RiskConfig = Field(default_factory=RiskConfig)
    recommendations: RecommendationsConfig = Field(default_factory=RecommendationsConfig)
    ai: AiConfig = Field(default_factory=AiConfig)
