from opennhi.analysis.recommendations import attach_recommendations, recommendation_for


def test_known_recommendation():
    assert "owner" in recommendation_for("missing_owner").lower()


def test_attach_recommendations_to_identity_and_findings():
    identities = [{"accountName": "svc_payment_sync"}]
    findings = [{"accountName": "svc_payment_sync", "type": "missing_owner", "recommendation": ""}]

    updated_identities, updated_findings, recommendations = attach_recommendations(identities, findings)

    assert updated_findings[0]["recommendation"]
    assert updated_identities[0]["recommendations"]
    assert recommendations[0]["accountName"] == "svc_payment_sync"
