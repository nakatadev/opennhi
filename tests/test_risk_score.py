from opennhi.analysis.risk_score import score_identity
from opennhi.config.schema import Settings


def test_scores_critical_for_privileged_orphan_service_account():
    settings = Settings()
    identity = {
        "accountName": "svc_payment_sync",
        "owner": None,
        "description": "",
        "sources": {"ldap": True, "sailpoint": True},
        "ldap": {
            "passwordNeverExpires": True,
            "lastLogonDays": 45,
            "groups": ["GG_PAYMENT_PROD_ADMIN"],
            "hasSpn": True,
        },
        "sailpoint": {"accountFound": True, "identityId": None, "entitlements": []},
    }

    risk = score_identity(identity, settings)

    assert risk["score"] == 100
    assert risk["level"] == "critical"
