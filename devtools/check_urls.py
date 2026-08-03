import urllib.request
import urllib.error

urls = [
    'https://online-admission-portal-eight.vercel.app/',
    'https://onlineadmissionportal-nht5.onrender.com/'
]

for u in urls:
    try:
        r = urllib.request.urlopen(u, timeout=15)
        print(f"{u} -> {r.getcode()}")
    except urllib.error.HTTPError as e:
        print(f"{u} -> HTTPError {e.code}: {e.reason}")
    except Exception as e:
        print(f"{u} -> ERROR: {e}")
