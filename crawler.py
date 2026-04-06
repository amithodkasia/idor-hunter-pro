import requests
import re

def crawl(url, session):
    endpoints = []
    r = session.get(url)
    matches = re.findall(r"https?://[^\"' ]+", r.text)
    endpoints.extend(matches)
    return list(set(endpoints))