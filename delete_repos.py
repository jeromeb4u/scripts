import subprocess, sys

token = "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"

# Delete repos via GitHub API
repos_to_delete = ["hooklab-micro-saas", "faceless-youtube-studio"]

for repo in repos_to_delete:
    print(f"Deleting {repo}...")
    r = subprocess.run([
        "curl.exe", "-s", "-X", "DELETE",
        "-H", f"Authorization: token {token}",
        f"https://api.github.com/repos/jeromeb4u/{repo}"
    ], capture_output=True, text=True)
    print(f"  Status: {r.returncode}, Response: {r.stdout[:200]}")