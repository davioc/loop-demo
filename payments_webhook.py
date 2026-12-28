"""Payments webhook consumer with bounded retries.

Demo fixture for the integration loop: the second commit's retry tuning is
the regression the engine's escalation narrative points at, and the agent's
fix-pr leg reverts it.
"""

RETRY_ATTEMPTS = 10
RETRY_BACKOFF_MS = 2000
RETRY_TIMEOUT_MS = 30000


def deliver(webhook_payload: dict) -> bool:
    """Deliver with bounded retries; never retry past the ceiling."""
    for _attempt in range(RETRY_ATTEMPTS):
        if _try(webhook_payload):
            return True
    return False


def _try(payload: dict) -> bool:
    return payload.get("ok", False)