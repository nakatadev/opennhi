from opennhi.analysis.correlator import correlate, normalize_identifier


def test_normalize_identifier_removes_domain_prefix():
    assert normalize_identifier("COMPANY\\SVC_PAYMENT_SYNC") == "svc_payment_sync"


def test_correlates_ldap_and_sailpoint_by_account_name():
    rows = correlate(
        [{"sAMAccountName": "svc_payment_sync", "memberOf": []}],
        [{"nativeIdentity": "SVC_PAYMENT_SYNC", "attributes": {}, "entitlements": []}],
        [],
        {"svc_payment_sync": {"classification": "service_account", "confidenceScore": 90}},
    )

    assert rows[0]["sources"] == {"ldap": True, "sailpoint": True}
    assert rows[0]["type"] == "service_account"
