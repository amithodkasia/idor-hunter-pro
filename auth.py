import requests

def login(args):
    session = requests.Session()

    if args.cookie:
        session.headers.update({"Cookie": args.cookie})

    if args.token:
        session.headers.update({"Authorization": f"Bearer {args.token}"})

    return session