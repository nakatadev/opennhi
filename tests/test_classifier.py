from opennhi.analysis.classifier import classify_identity
from opennhi.config.schema import Settings


def test_classifies_service_account_by_keywords_and_missing_human_attributes():
    settings = Settings()
    settings.ldap.service_account_ous = ["OU=Service Accounts,DC=company,DC=local"]
    record = {
        "sAMAccountName": "svc_payment_sync",
        "distinguishedName": "CN=svc_payment_sync,OU=Service Accounts,DC=company,DC=local",
        "mail": None,
        "manager": None,
        "employeeID": None,
        "employeeNumber": None,
        "passwordNeverExpires": True,
    }

    result = classify_identity(record, settings)

    assert result["classification"] == "service_account"
    assert result["confidenceScore"] >= 60


def test_reduces_confidence_for_human_attributes():
    settings = Settings()
    record = {
        "sAMAccountName": "john.smith",
        "displayName": "John Smith",
        "mail": "john.smith@company.local",
        "manager": "Jane Manager",
        "employeeID": "123",
        "department": "Finance",
        "title": "Analyst",
    }

    result = classify_identity(record, settings)

    assert result["classification"] == "human_or_unknown"
