"""
AI Product Owner - two dashboards (Client + Product Manager) on top of the n8n workflows.

How it works: n8n already serves every page (intake, clarification, status, review, backlog, dashboard).
This app is a thin gateway that
  * serves the CLIENT side under  /client/...   (no login, only client pages are reachable)
  * serves the PM side under      /pm/...       (needs the PM login of THIS app)
  * injects the n8n Basic Auth credentials on the server, so the browser never sees them
  * keeps the review tokens / version IDs automatic: they live inside the n8n pages (hidden inputs),
    so nothing has to be copied by hand.
All n8n pages use relative links, so they keep working through the proxy.
"""
import os
from flask import Flask, Response, request, redirect, abort, render_template_string, session
import secrets
import Ui_assets as UI
import requests

N8N = os.environ.get("N8N_WEBHOOK_BASE", "https://dev-automation-space.app.n8n.cloud/webhook").rstrip("/")   # production URL (workflows must be published)
N8N_PM_USER = os.environ.get("N8N_PM_USER", "")      # = the user of the n8n credential "PO Reviewer Basic Auth"
N8N_PM_PASS = os.environ.get("N8N_PM_PASS", "")
DASH_PM_USER = os.environ.get("DASH_PM_USER", "pm")  # login of THIS dashboard for the Product Manager
DASH_PM_PASS = os.environ.get("DASH_PM_PASS", "change-me")

CLIENT_PATHS = {"po-intake", "po-intake-submit", "po-status", "po-clarify", "po-clarify-submit", "po-transcript", "po-transcript-submit"}
PM_PATHS = {"po-dashboard", "po-review", "po-review-submit", "po-backlog-review", "po-backlog-action", "po-retry", "po-status"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 30 * 1024 * 1024
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(16)

LAYOUT = """<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{{t}}</title>
<style>body{margin:0}main{max-width:760px;margin:28px auto;background:#fff;padding:28px 34px}input{padding:9px;width:100%;box-sizing:border-box;margin:4px 0 10px}a.b,button{display:inline-block;color:#fff;text-decoration:none;border:0;font-size:15px;margin:6px 6px 0 0;cursor:pointer}.m{color:#6b7280;font-size:13px}</style>
{{css|safe}}</head><body>{{nav|safe}}<main>{{body|safe}}</main>{{js|safe}}</body></html>"""

def page(title, body, nav='', js=''): return render_template_string(LAYOUT, t=title, body=body, css=UI.CSS + UI.JS_COMMON, nav=nav, js=js)

def pm_guard():
    """Returns a response if the Product Manager is not logged in, otherwise None."""
    if session.get("pm"): return None
    if request.method == "GET": return redirect("/login?next=" + request.full_path.rstrip("?"))
    return Response("Session expired - please log in again at /login", 401)


def forward(path, auth=None):
    url = f"{N8N}/{path}"
    kw = {"params": request.args, "timeout": 330, "auth": auth, "allow_redirects": False}
    if request.method == "POST":
        if request.files:   # multipart (document / audio upload)
            kw["data"] = request.form.to_dict(flat=False)
            kw["files"] = {k: (f.filename, f.stream, f.mimetype) for k, f in request.files.items() if f.filename}
        else:
            kw["data"] = request.form.to_dict(flat=False)
    try:
        r = requests.request(request.method, url, **kw)
    except requests.RequestException as e:
        return Response(f"Cannot reach n8n at {N8N}: {e}", 502)
    ctype = r.headers.get("Content-Type", "text/html; charset=utf-8")
    body = r.content
    if "text/html" in ctype:
        is_pm = request.path.startswith("/pm/")
        nav = UI.NAV_PM if is_pm else UI.NAV_CLIENT
        js = UI.JS_PM if is_pm else UI.JS_CLIENT
        body = body.replace(b"</head>", (UI.CSS + UI.JS_COMMON).encode("utf-8") + b"</head>", 1)
        body = body.replace(b"<body>", b"<body>" + nav.encode("utf-8"), 1)
        body = body.replace(b"</body>", js.encode("utf-8") + b"</body>", 1)
    return Response(body, r.status_code, {"Content-Type": ctype})

@app.get("/")
def home():
    return page("AI Product Owner", """<h1>AI Product Owner</h1><p class=m>From an idea to an approved Jira backlog - with a human in control.</p>
<div class=po-hero>
<a class=po-big href='/client/'><span class=po-ico>&#128172;</span><h3>Client portal</h3><p>Describe your project idea, answer a few quick questions by tapping options, and follow progress live.</p></a>
<a class=po-big href='/pm/'><span class=po-ico pm>&#128202;</span><h3>Product Manager portal</h3><p>Review the generated documents, approve versions and backlogs, publish to Jira.</p></a></div>""")

# ---------------- CLIENT ----------------
@app.get("/client/")
def client_home():
    return page("Client portal", """<h1>Client portal</h1>
<div class=po-hero><a class=po-big href='/client/po-intake'><span class=po-ico>&#10133;</span><h3>Submit a new brief</h3><p>Describe your idea in your own words. The AI will follow up with quick multiple-choice questions.</p></a>
<div class=po-big style='cursor:default'><span class=po-ico pm>&#128161;</span><h3>How it works</h3>
<ol class=po-how><li>Send your brief</li><li>Tap the answers to a few questions</li><li>The Product Manager reviews</li><li>Your backlog is created in Jira</li></ol></div></div>
<h2>My projects</h2><div id=po-mine><p class=m>Loading...</p></div>
<details style='margin-top:22px'><summary class=m>Open a project by ID</summary>
<form action='/client/po-status' method=get>Project ID<input name=pid placeholder='PO-20261128-abc123'>Access code (t)<input name=t><button>Open status page</button></form></details>""",
 nav=UI.NAV_CLIENT, js=UI.JS_CLIENT)

@app.route("/client/<path:p>", methods=["GET", "POST"])
def client_proxy(p):
    if p not in CLIENT_PATHS: abort(404)
    return forward(p)


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    err = ""
    nxt = request.values.get("next", "/pm/")
    if not nxt.startswith("/pm/"): nxt = "/pm/"
    if request.method == "POST":
        if request.form.get("username") == DASH_PM_USER and request.form.get("password") == DASH_PM_PASS:
            session["pm"] = True
            return redirect(nxt)
        err = "<p style='color:#b91c1c'>Wrong username or password.</p>"
    return page("Product Manager login", f"""<h1>Product Manager login</h1>{err}
<form method=post><input type=hidden name=next value="{nxt}">Username<input name=username autofocus>Password<input name=password type=password><button>Log in</button></form>
<p class=m><a href='/'>Back</a></p>""")

@app.get("/logout")
def logout():
    session.clear(); return redirect("/")

# ---------------- PRODUCT MANAGER ----------------
@app.get("/pm/")
def pm_home():
    g = pm_guard()
    return g or redirect("/pm/po-dashboard")

@app.route("/pm/<path:p>", methods=["GET", "POST"])
def pm_proxy(p):
    g = pm_guard()
    if g: return g
    if p not in PM_PATHS: abort(404)
    return forward(p, auth=(N8N_PM_USER, N8N_PM_PASS) if N8N_PM_USER else None)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 7860))) 
 