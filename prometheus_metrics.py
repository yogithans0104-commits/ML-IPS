
from prometheus_client import Counter, Gauge, start_http_server
import logging

logger = logging.getLogger("ips.prometheus")

# Total detected attacks, grouped by attack type
IPS_ALERTS = Counter(
    "ips_alerts_total",
    "Total number of detected attacks",
    ["attack_type"]
)

# Total number of alerts received by the exporter
IPS_ALERT_STATUS = Gauge(
    "ips_last_alert_timestamp",
    "Unix timestamp of the most recent detected attack"
)

# Exporter status
IPS_EXPORTER_UP = Gauge(
    "ips_exporter_up",
    "Whether the IPS metrics exporter is running"
)


def record_alert(alert):
    attack_type = str(
        alert.get("attack_type", "Unknown")
    )

    IPS_ALERTS.labels(
        attack_type=attack_type
    ).inc()

    import time
    IPS_ALERT_STATUS.set(time.time())


def start_ips_metrics(port=8000):
    start_http_server(port)
    IPS_EXPORTER_UP.set(1)

    logger.info(
        "Prometheus metrics available at http://localhost:%s/metrics",
        port
    )
