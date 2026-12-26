"""One link and QR code for each shop in a CSV file with the columns name and tag.

    GO2MYAPP_KEY=… python links_from_csv.py shops.csv

Needs nothing but Python 3.9 or later.
"""
import csv
import json
import os
import sys
import urllib.error
import urllib.request

API = 'https://go2myapp.com/api/v1/links'
APP = {
    'link_type': 'universal',
    'ios_url': 'https://apps.apple.com/app/id123456789',
    'android_url': 'https://play.google.com/store/apps/details?id=com.example.app',
    'fallback_url': 'https://example.com/app',
}


def make(name, tag):
    request = urllib.request.Request(API, method='POST', data=json.dumps({**APP, 'name': name, 'tags': [tag] if tag else []}).encode(), headers={
        'Authorization': f'Bearer {os.environ["GO2MYAPP_KEY"]}', 'Content-Type': 'application/json', 'User-Agent': 'go2myapp-examples'})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main(path):
    with open(path, newline='', encoding='utf-8-sig') as file:
        for row in csv.DictReader(file):
            try:
                link = make(row['name'], row.get('tag', ''))
            except urllib.error.HTTPError as error:
                sys.exit(f'{row["name"]}: {error.code} {error.read().decode()}')
            print(f'{row["name"]}\t{link["short_url"]}\thttps://go2myapp.com/qr/{link["slug"]}.svg')


if __name__ == '__main__':
    main(sys.argv[1])
