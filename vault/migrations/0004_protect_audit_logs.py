
from django.db import migrations


def protect_audit_logs(apps, schema_editor):

    vendor = schema_editor.connection.vendor

    if vendor == "sqlite":

        schema_editor.execute("""
            CREATE TRIGGER prevent_audit_update
            BEFORE UPDATE ON vault_auditlog
            BEGIN
                SELECT RAISE(ABORT, 'Audit logs cannot be modified');
            END;
        """)

        schema_editor.execute("""
            CREATE TRIGGER prevent_audit_delete
            BEFORE DELETE ON vault_auditlog
            BEGIN
                SELECT RAISE(ABORT, 'Audit logs cannot be deleted');
            END;
        """)

    elif vendor == "postgresql":

        schema_editor.execute("""
            CREATE FUNCTION prevent_audit_changes()
            RETURNS trigger AS $$
            BEGIN
                RAISE EXCEPTION 'Audit logs are append-only';
            END;
            $$ LANGUAGE plpgsql;
        """)

        schema_editor.execute("""
            CREATE TRIGGER protect_audit_log
            BEFORE UPDATE OR DELETE OR TRUNCATE
            ON vault_auditlog
            FOR EACH STATEMENT
            EXECUTE FUNCTION prevent_audit_changes();
        """)

    else:
        raise RuntimeError("Unsupported audit database backend")


def remove_protection(apps, schema_editor):

    vendor = schema_editor.connection.vendor

    if vendor == "sqlite":

        schema_editor.execute(
            "DROP TRIGGER IF EXISTS prevent_audit_update"
        )

        schema_editor.execute(
            "DROP TRIGGER IF EXISTS prevent_audit_delete"
        )

    elif vendor == "postgresql":

        schema_editor.execute("""
            DROP TRIGGER IF EXISTS protect_audit_log
            ON vault_auditlog;
        """)

        schema_editor.execute("""
            DROP FUNCTION IF EXISTS prevent_audit_changes();
        """)


class Migration(migrations.Migration):

    dependencies = [
        (
            "vault",
            "0003_alter_auditlog_actor_alter_auditlog_document_and_more"
        ),
    ]

    operations = [
        migrations.RunPython(
            protect_audit_logs,
            remove_protection
        ),
    ]
