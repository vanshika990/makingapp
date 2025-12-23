from flask import Flask
import subprocess

app = Flask(__name__)

def git_cmd(cmd):
    try:
        return subprocess.check_output(
            cmd,
            stderr=subprocess.DEVNULL
        ).decode().strip()
    except Exception:
        return "N/A"

@app.route("/")
def home():
    commit_id = git_cmd(["git", "rev-parse", "HEAD"])
    commit_msg = git_cmd(["git", "log", "-1", "--pretty=%B"])

    return f"""
    <h1>Hello World</h1>
    <p><b>Latest Git Commit ID:</b> {commit_id}</p>
    <p><b>Latest Git Commit Message:</b> {commit_msg}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
