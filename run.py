import argparse
from backend.server import serve
from backend.database.setup import initialize
from backend.apache_setup import setup


def main():
    parser = argparse.ArgumentParser(description="EduAdapt launcher")
    parser.add_argument("--init", action="store_true", help="Create or update database tables")
    parser.add_argument("--apache", action="store_true", help="Generate XAMPP Apache configuration")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.init:
        initialize()
    if args.apache:
        setup()
    if not args.init and not args.apache:
        serve(args.port)


if __name__ == "__main__":
    main()
