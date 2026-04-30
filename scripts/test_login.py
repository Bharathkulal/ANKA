#!/usr/bin/env python3
import re
import sys
try:
    import requests
except Exception as e:
    print('ERROR: requests not installed:', e)
    sys.exit(2)

import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--roll','-r', default='1BM22CS001')
parser.add_argument('--password','-p', default='01-01-2000')
parser.add_argument('--url','-u', default='http://127.0.0.1:8000/login/')
args = parser.parse_args()

s = requests.Session()
print('GET', args.url)
r = s.get(args.url)
print('GET status', r.status_code)

m = re.search(r'name=["\']csrfmiddlewaretoken["\'] value=["\']([^"\']+)["\']', r.text)
if m:
    token = m.group(1)
    print('Found csrf token in form:', token)
else:
    token = s.cookies.get('csrftoken')
    print('csrf token from cookie:', token)

payload = {
    'rollnumber': args.roll,
    'password': args.password,
}
# include csrf token in form data if available
if token:
    payload['csrfmiddlewaretoken'] = token

headers = {'Referer': args.url}
print('POSTing login...')
r2 = s.post(args.url, data=payload, headers=headers, allow_redirects=True)
print('POST status', r2.status_code)
print('Final URL:', r2.url)
print('History details:')
for i, h in enumerate(r2.history):
    print(f'  [{i}] status={h.status_code} location={h.headers.get("Location")} set-cookie={h.headers.get("Set-Cookie")}')

print('\nSession cookies after POST:')
print(s.cookies.get_dict())

print('\nResponse body snippet:\n')
print(r2.text[:800])

# Directly request /student/ to see authentication state (no redirects)
print('\nDirect GET /student/ (no redirects):')
rs = s.get('http://127.0.0.1:8000/student/', allow_redirects=False)
print('status', rs.status_code, 'location', rs.headers.get('Location'))
print('body snippet:', rs.text[:400])

# Call debug endpoint to inspect request.user as seen by server
print('\nCall debug endpoint /debug-user/:')
rd = s.get('http://127.0.0.1:8000/debug-user/', allow_redirects=False)
print('debug status', rd.status_code)
try:
    print('debug json:', rd.json())
except Exception:
    print('debug body:', rd.text[:400])
