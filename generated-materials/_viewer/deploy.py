"""Put the newest version of main on Render now: python3 generated-materials/_viewer/deploy.py

Render does this by itself after each merge, so it is needed only to deploy again or when automatic deploys are off.
With the service's deploy hook in the variable RENDER_DEPLOY_HOOK_URL, it asks Render directly. Without it, it starts
the GitHub action "Deploy to Render" through GitHub's program gh. The hook is a secret, so it is never printed.
"""
import os, subprocess, sys, urllib.error, urllib.request

VARIABLE, HOOKS = "RENDER_DEPLOY_HOOK_URL", "https://api.render.com/deploy/"
REPO, ACTION = "adamcatto/open-school", "deploy.yml"
MEANING = {401: "the address has no key. Copy the whole deploy hook again", 404: "Render does not know this deploy hook. Copy it again from the service's settings", 409: "the service is suspended, or may not be deployed now"}


def by_hook(hook):
    """Ask Render for a deploy, and say what it answered."""
    if not hook.startswith(HOOKS): sys.exit(f"{VARIABLE} is not a Render deploy hook. It starts with {HOOKS}")
    try: status = urllib.request.urlopen(urllib.request.Request(hook, method="POST"), timeout=60).status
    except urllib.error.HTTPError as e: sys.exit(f"Not deployed: {MEANING.get(e.code, 'Render refused')} ({e.code}).")
    except (OSError, ValueError) as e: sys.exit(f"Not deployed: Render could not be reached ({type(e).__name__}).")
    return "Render is busy with another deploy and will start this one after it." if status == 202 else "Render has started the deploy. Its dashboard shows when it is live."


def by_action():
    """Start the GitHub action, which has the hook as a secret."""
    try: r = subprocess.run(["gh", "workflow", "run", ACTION, "--repo", REPO, "--ref", "main"], capture_output=True, text=True)
    except FileNotFoundError: sys.exit(f"Set {VARIABLE} to the deploy hook of the Render service, or install GitHub's program gh and sign in.")
    if r.returncode: sys.exit(f"Not deployed: {r.stderr.strip()}")
    return f"The GitHub action has started. Follow it at https://github.com/{REPO}/actions/workflows/{ACTION}"


def main():
    hook = os.environ.get(VARIABLE, "").strip()
    if not hook and os.environ.get("GITHUB_ACTIONS"): sys.exit(f"The repository has no secret named {VARIABLE}. Add it under Settings, Secrets and variables, Actions.")
    print(by_hook(hook) if hook else by_action())


if __name__ == "__main__": main()
