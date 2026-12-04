import os


def test_api_token_is_configured():
    # Needs a repository secret. The fix is configuration, not code.
    assert os.environ["CALC_API_TOKEN"], "CALC_API_TOKEN must be set in CI secrets"
