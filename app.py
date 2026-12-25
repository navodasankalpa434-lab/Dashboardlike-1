import os
import secrets
import string
from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shadow ID Generator</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;padding:20px;background:#090b12;color:#f5f5ff;font-family:Arial,sans-serif}
main{width:min(620px,100%);background:#151827;border:1px solid #343b55;border-radius:20px;padding:25px;box-shadow:0 20px 60px #0008}
h1{margin:0 0 8px}p,.hint{color:#aab1c5;line-height:1.5}
label{display:block;margin:20px 0 8px;font-weight:bold}select,button{width:100%;padding:14px;border-radius:11px;font-size:16px}
select{background:#0c1020;color:white;border:1px solid #39415d}button{margin-top:15px;background:#7854ed;color:white;border:0;font-weight:bold;cursor:pointer}
.results{margin-top:22px;display:grid;gap:9px}.entry{display:flex;align-items:center;justify-content:space-between;gap:10px;background:#0d1221;padding:11px;border-radius:10px;border:1px solid #29314b}
.name{font-family:monospace;font-size:17px;overflow-wrap:anywhere}.copy{width:auto;margin:0;padding:8px 12px;font-size:13px}
</style>
</head>
<body><main>
<h1>Shadow ID Generator</h1>
<p>Generate random name ideas in the format <b>Shadow_Ab12X9</b>.</p>
<form method="post">
<label for="count">Number of names</label>
<select id="count" name="count">
{% for n in [1,5,10,25,50,100] %}<option value="{{n}}" {% if count==n %}selected{% endif %}>{{n}}</option>{% endfor %}
</select>
<button type="submit">Generate names</button>
</form>
{% if names %}
<div class="results">
{% for name in names %}
<div class="entry"><span class="name">{{name}}</span><button class="copy" type="button" onclick="navigator.clipboard.writeText('{{name}}')">Copy</button></div>
{% endfor %}
</div>
{% endif %}
<p class="hint">Names only. This does not create game accounts or connect to game servers.</p>
</main></body></html>
"""

ALPHANUM = string.ascii_letters + string.digits

def make_name():
    # Always starts with Shadow_ followed by a mixed random alphanumeric suffix.
    suffix = ''.join(secrets.choice(ALPHANUM) for _ in range(8))
    return f"Shadow_{suffix}"

@app.route("/", methods=["GET", "POST"])
def index():
    count = 10
    names = []
    if request.method == "POST":
        try:
            count = max(1, min(100, int(request.form.get("count", "10"))))
        except ValueError:
            count = 10
        names = [make_name() for _ in range(count)]
    return render_template_string(PAGE, count=count, names=names)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
