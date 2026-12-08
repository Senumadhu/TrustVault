
import hashlib
import json

from .models import AuditLog


def verify_audit_chain():

    previous_hash = "0" * 64

    logs = AuditLog.objects.order_by("id")

    for log in logs:

        if log.previous_hash != previous_hash:
            return False, f"Broken chain at log ID {log.id}"

        event_data = {
            "actor_id": log.actor_id,
            "document_id": log.document_id,
            "target_user_id": log.target_user_id,
            "action": log.action,
            "details": log.details,
            "timestamp": log.timestamp.isoformat(),
            "previous_hash": log.previous_hash,
        }

        event_string = json.dumps(
            event_data,
            sort_keys=True,
            separators=(",", ":")
        )

        calculated_hash = hashlib.sha256(
            event_string.encode("utf-8")
        ).hexdigest()

        if calculated_hash != log.event_hash:
            return False, f"Tampering detected at log ID {log.id}"

        previous_hash = log.event_hash

    return True, "Audit hash chain is valid."
