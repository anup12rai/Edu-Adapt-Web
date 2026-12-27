import argparse
import sys
from backend.server import serve
from backend.database.setup import initialize
from backend.database.connection import Database, DatabaseError
from backend.apache_setup import setup


def main():
    parser = argparse.ArgumentParser(description="Start EduAdapt")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--init", action="store_true", help="Create or update MySQL tables")
    modes.add_argument("--check", action="store_true", help="Check the MySQL connection")
    modes.add_argument("--apache", action="store_true", help="Generate XAMPP Apache configuration")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    try:
        if args.init:
            initialize()
        elif args.check:
            Database().script("SELECT 1;", use_database=False)
            print("MySQL connection is working.")
        elif args.apache:
            setup()
        else:
            serve(args.port)
    except (DatabaseError, ValueError, OSError) as exc:
        print(f"EduAdapt: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
