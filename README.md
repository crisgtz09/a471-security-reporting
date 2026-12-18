# A471 Security Reporting

Offline monthly alert aggregation for endpoint and email security operations. Normalized CSV input, deduplication, month filtering, categories and dispositions. Preserves the declared status; it never assumes an alert is mitigated.

```bash
python report.py examples/alerts.csv --month 2026-06
python -m unittest discover -s tests -v
```

Input columns: id, timestamp (ISO 8601 with timezone), source (endpoint/email), category and state (new/reviewed/contained/resolved/unknown). Month filtering uses the timestamp's supplied offset. IDs are unique per source within a month; conflicting duplicate records require reconciliation. Example data is invented and contains no organizational information.

The tool demonstrates reporting, triage and data-quality controls. It does not connect to Sophos or SentinelOne, classify actual malware, determine whether an alert is legitimate, or establish that containment succeeded. Production adapters require authorized test credentials and independent validation.

Portfolio: https://crisgtz09.github.io/#proyectos
