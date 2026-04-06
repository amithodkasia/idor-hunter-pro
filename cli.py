import argparse
from crawler import crawl
from auth import login
from idor_engine import scan

parser = argparse.ArgumentParser()
parser.add_argument("--url", required=True)
parser.add_argument("--username")
parser.add_argument("--password")
parser.add_argument("--cookie")
parser.add_argument("--token")

args = parser.parse_args()

session = login(args)
endpoints = crawl(args.url, session)
results = scan(endpoints, session)

print(results)