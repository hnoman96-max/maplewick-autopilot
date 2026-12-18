"""Re-authorise the channel owner's YouTube access without putting secrets in chat or git.

  python3 engine/reauth.py url              -> prints the Google consent URL
  python3 engine/reauth.py code <CODE>      -> exchanges the one-time code; the refresh token is written
                                               to TOKEN_FILE (chmod 600) and never printed
The owner then copies the token from that file into the environment variable YT_REFRESH_TOKEN.
upload.access_token() also reads TOKEN_FILE as a fallback so the current session works immediately.
"""
import json, os, sys, urllib.parse
import requests

SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.force-ssl",
          "https://www.googleapis.com/auth/youtube",
          "https://www.googleapis.com/auth/youtube.readonly",
          "https://www.googleapis.com/auth/yt-analytics.readonly"]
REDIRECT = "http://localhost"
TOKEN_FILE = os.path.expanduser("~/.config/maplewick/yt_token.json")

def url():
    q = {"client_id": os.environ["YT_CLIENT_ID"], "redirect_uri": REDIRECT, "response_type": "code",
         "scope": " ".join(SCOPES), "access_type": "offline", "prompt": "consent"}
    print("https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(q))

def code(c):
    c = urllib.parse.parse_qs(urllib.parse.urlparse(c).query).get("code", [c])[0] if "code=" in c else c
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "code": c, "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "redirect_uri": REDIRECT, "grant_type": "authorization_code"}, timeout=30)
    if r.status_code != 200:
        sys.exit(f"exchange failed {r.status_code}: {r.json().get('error')} {r.json().get('error_description', '')}")
    d = r.json()
    os.makedirs(os.path.dirname(TOKEN_FILE), exist_ok=True)
    fd = os.open(TOKEN_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump({"refresh_token": d.get("refresh_token"), "scope": d.get("scope")}, f)
    print("saved; scopes:", d.get("scope"))

if __name__ == "__main__":
    (url if sys.argv[1] == "url" else lambda: code(sys.argv[2]))()
