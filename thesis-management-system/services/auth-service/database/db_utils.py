import os
import getpass
from sqlalchemy import text
from models.user import db, Role, UserAccount
from werkzeug.security import generate_password_hash

def initialize_database(app):
    """Creates the database folder and tables."""
    db_dir = os.path.dirname(os.path.abspath(__file__))
    if not os.path.exists(db_dir):
        os.makedirs(db_dir)
        print(f"[DB-UTILS] Created directory: {db_dir}")

    with app.app_context():
        db.create_all()
        print("[DB-UTILS] All tables created.")

def seed_roles(app):
    """Seeds the initial roles into the database by executing a SQL file."""
    db_dir = os.path.dirname(os.path.abspath(__file__))
    sql_file_path = os.path.join(db_dir, 'seed_data.sql')

    if not os.path.exists(sql_file_path):
        print(f"[DB-UTILS] Warning: Seed file not found at {sql_file_path}")
        return

    with app.app_context():
        try:
            with open(sql_file_path, 'r') as f:
                sql_script = f.read()

            # Fix: Get the underlying raw sqlite3 connection to use executescript
            # This allows multiple statements separated by semicolons
            raw_conn = db.engine.raw_connection()
            cursor = raw_conn.cursor()
            cursor.executescript(sql_script)
            raw_conn.commit()
            cursor.close()
            raw_conn.close()
            
            print(f"[DB-UTILS] Role seeding complete using {sql_file_path}")
        except Exception as e:
            print(f"[DB-UTILS] Error during seeding: {e}")

def prompt_super_admin(app):
    """Creates a Super Admin if no users exist.

    Behavior:
    - If ADMIN_EMAIL and ADMIN_PASSWORD env vars are set, create admin automatically.
    - If running in an interactive terminal (TTY), prompt the user for credentials.
    - If non-interactive and no env vars present, skip prompting to avoid blocking service startup.
    """
    import sys

    with app.app_context():
        if UserAccount.query.first() is None:
            # 1) Try environment-driven creation
            admin_email = os.getenv('ADMIN_EMAIL')
            admin_password = os.getenv('ADMIN_PASSWORD')

            if admin_email and admin_password:
                print("[DB-UTILS] Creating Super Admin from environment variables.")
                try:
                    admin_role = Role.query.filter_by(role_name='admin').first()

                    new_admin = UserAccount(
                        username=admin_email,
                        email=admin_email,
                        password=generate_password_hash(admin_password),
                        first_name="Super",
                        last_name="Admin",
                        status='active'
                    )

                    if admin_role:
                        new_admin.roles.append(admin_role)
                        print(f"[DB-UTILS] Linked user to role: {admin_role.role_name}")
                    else:
                        print("[DB-UTILS] Warning: Admin role not found in database!")

                    db.session.add(new_admin)
                    db.session.commit()
                    print("\n[SUCCESS] Super Admin account created from environment variables!")
                    print("="*50 + "\n")
                except Exception as e:
                    db.session.rollback()
                    print(f"\n[ERROR] Failed to create admin from env vars: {e}")
                return

            # 2) If not interactive, skip prompting to avoid blocking (e.g., in CI or run.bat)
            if not sys.stdin.isatty():
                print("[DB-UTILS] Non-interactive environment detected; skipping Super Admin prompt.")
                return

            # 3) Interactive prompt fallback
            print("\n" + "="*50)
            print("  NO USERS DETECTED - INITIAL SETUP REQUIRED")
            print("="*50)

            email = input("Enter Admin Email: ").strip()
            while not email:
                email = input("Email cannot be empty: ").strip()

            password = getpass.getpass("Enter Admin Password: ")

            try:
                admin_role = Role.query.filter_by(role_name='admin').first()

                new_admin = UserAccount(
                    username=email,
                    email=email,
                    password=generate_password_hash(password),
                    first_name="Super",
                    last_name="Admin",
                    status='active'
                )

                if admin_role:
                    new_admin.roles.append(admin_role)
                    print(f"[DB-UTILS] Linked user to role: {admin_role.role_name}")
                else:
                    print("[DB-UTILS] Warning: Admin role not found in database!")

                db.session.add(new_admin)
                db.session.commit()
                print("\n[SUCCESS] Super Admin account created!")
                print("="*50 + "\n")
            except Exception as e:
                db.session.rollback()
                print(f"\n[ERROR] Failed to create admin: {e}")