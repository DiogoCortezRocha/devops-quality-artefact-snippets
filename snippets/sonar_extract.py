import requests


def fetch_metrics(host: str, token: str, project_key: str) -> dict:
    """
    Retrieve quality metrics for a project from the SonarQube REST API.

    :param host: SonarQube server base URL (e.g. 'https://sonarqube.example.com').
    :param token: SonarQube authentication token.
    :param project_key: SonarQube project key identifier.
    :returns: Dict mapping metric name to its current value.
    :raises requests.HTTPError: if the server returns a non-2xx status code.
    """
    metrics = "coverage,ncloc,bugs,vulnerabilities,security_hotspots"
    url = f"{host}/api/measures/component"

    resp = requests.get(
        url,
        params={"component": project_key, "metricKeys": metrics},
        auth=(token, ""),
        timeout=30,
    )
    resp.raise_for_status()

    return {
        m["metric"]: m["value"]
        for m in resp.json()["component"]["measures"]
    }
