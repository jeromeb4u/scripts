import sys, json, subprocess, os

token = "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"
repos = [
    "hooklab-micro-saas",
    "delta-trader-portal",
    "delta-trader-ui",
    "perp-risk-lab",
    "delta-trader-bot",
    "bio-gen-ai",
    "caption-ai",
    "carousel-ai",
    "clip-gen-ai",
    "cold-mail-pro",
    "content-repurpose",
    "course-builder",
    "creator-bounty",
    "creator-bridge",
    "creator-fund",
    "creator-vault",
    "email-sequence",
    "faceless-youtube-studio",
    "gig-tracker",
    "hook-gen-ai",
    "invoice-hero",
    "keyword-pilot",
    "linkedin-loop",
    "local-leads",
    "micro-rental",
    "news-site",
    "niche-boost",
    "niche-finder",
    "niche-spy",
    "profile-pro",
    "profit-track",
    "reel-hook",
    "reel-score",
    "review-reply",
    "saas-spend",
    "script-flow",
    "seo-buddy",
    "shorts-ai",
    "shorts-extractor",
    "shorts-reels-scheduler",
    "sound-scout",
    "soundbite-ai",
    "subtitle-gen",
    "thread-ripper",
    "thumb-test",
    "thumbnail-generator-pro",
    "timestamp-ai",
    "title-lab",
    "trend-alert",
    "trend-spotter",
    "tweet-gen-ai",
    "venuesync",
    "vid-gen-ai",
    "video-chapters",
    "voice-clone-ai",
    "audience-iq",
    "backdrop-ai",
    "blog2short",
    "clip-board",
    "community-pulse",
    "descript-ai",
    "faceless-academy",
    "MissionControl",
    "node_modules",
]

for repo in repos:
    url = f"https://api.github.com/repos/jeromeb4u/{repo}"
    r = subprocess.run(["curl.exe", "-s", "-H", f"Authorization: token {token}", url], capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
        sz = d.get("size", -1)
        pushed = d.get("pushed_at", "never")
        desc = d.get("description", "")
        empty = "EMPTY" if sz == 0 else "has_content"
        print(f"{repo}|{empty}|size={sz}|pushed={pushed}")
    except:
        print(f"{repo}|ERROR|{r.stdout[:100]}")