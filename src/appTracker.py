import sqlite3
import sys

DB_FILE = r"C:\Users\jtmil\appTracker\applications.db"


def init_db():
    """Create the applications table if it doesn't exist."""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL,
            date_applied TEXT,
            location TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_application(company, role, status, date_applied, location):
    """Insert a new application into the database."""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO applications (company, role, status, date_applied, location) VALUES (?, ?, ?, ?, ?)",
        (company, role, status, date_applied, location)
    )
    conn.commit()
    conn.close()
    print(f"✅ Added application: {company} - {role} ({status}) on {date_applied} @ {location}")


def list_applications():
    """List all applications with full details."""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT * FROM applications")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No applications found.")
    else:
        print("\nApplications in database:")
        for row in rows:
            app_id, company, role, status, date_applied, location = row
            print(f"[{app_id}] {company} - {role} ({status}) on {date_applied} @ {location}")


def list_ids():
    """List only IDs with company + role (for quick delete reference)."""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT id, company, role FROM applications")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No applications found.")
    else:
        print("\nApplication IDs:")
        for app_id, company, role in rows:
            print(f"[{app_id}] {company} - {role}")


def update_status(company, new_status):
    """Update the status of all applications for a given company."""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("UPDATE applications SET status = ? WHERE company = ?", (new_status, company))
    conn.commit()
    changed = cur.rowcount
    conn.close()

    if changed > 0:
        print(f"Updated {changed} application(s) for {company} to status: {new_status}")
    else:
        print(f"No application found for company: {company}")


if __name__ == "__main__":
    init_db()

    # list all applications
    if len(sys.argv) == 2 and sys.argv[1].lower() == "list":
        list_applications()

    # list only IDs
    elif len(sys.argv) == 2 and sys.argv[1].lower() == "list-ids":
        list_ids()

    # add application
    elif len(sys.argv) == 6:
        _, company, role, status, date_applied, location = sys.argv
        print(f"Args received -> Company: {company}, Role: {role}, Status: {status}, Date: {date_applied}, Location: {location}")
        add_application(company, role, status, date_applied, location)

    # delete by ID
    elif len(sys.argv) == 3 and sys.argv[1].lower() == "delete":
        app_id = sys.argv[2]
        conn = sqlite3.connect(DB_FILE)
        cur = conn.cursor()
        cur.execute("DELETE FROM applications WHERE id = ?", (app_id,))
        conn.commit()
        if cur.rowcount > 0:
            print(f"Deleted application with ID {app_id}")
        else:
            print(f"No application found with ID {app_id}")
        conn.close()

    # update with wrong usage
    elif len(sys.argv) == 3 and sys.argv[1].lower() == "update":
        print("Usage: appTracker update <company> <new_status>")

    # update with company + new_status
    elif len(sys.argv) == 4 and sys.argv[1].lower() == "update":
        _, _, company, new_status = sys.argv
        update_status(company, new_status)

    else:
        print("Usage:")
        print("  appTracker <company> <role> <status> <date_applied> <location>")
        print("  appTracker list")
        print("  appTracker list-ids")
        print("  appTracker delete <id>")
        print("  appTracker update <company> <new_status>")
