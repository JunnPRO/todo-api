# Todo API with CI/CD

A small FastAPI REST API that is tested, packaged and deployed automatically.

## Tools
- **CI/CD platform:** GitHub Actions
- **Artifact:** Docker image, stored in GitHub Container Registry (GHCR)
- **Deployment target:** Render (image-backed web service)

## Endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Status and deployed commit |
| GET | `/todos` | List todos |
| POST | `/todos` | Create, body `{"title": "Study"}` |
| PATCH | `/todos/{id}/done` | Mark as done |
| DELETE | `/todos/{id}` | Delete |

Interactive docs are at `/docs`. Data is kept in memory and resets on restart.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --reload    # http://localhost:8000/docs
```

## What the pipeline does
File: `.github/workflows/ci-cd.yml`

**Push to main → Unit tests → Integration tests → Build Docker → Smoke test → Save artifact → Push to GHCR → Deploy to Render → Health check**

1. **Trigger:** push to `main` or `feature/**`, a pull request to `main`, or a manual run.
2. **test:** installs dependencies and runs unit, then integration tests. A failure stops the pipeline.
3. **build:** builds the image, starts it and calls `/health`, then uploads it as a workflow artifact.
4. **deploy (main only):** pushes that same image to GHCR and calls the Render deploy hook.
5. **Verification:** polls `/health` until it reports the new commit SHA (at least 10 minutes), otherwise fails.

## Manually trigger the pipeline
On GitHub: **Actions → CI/CD → Run workflow**, choose a branch, then **Run workflow**.
Choosing `main` also deploys. With the GitHub CLI: `gh workflow run ci-cd.yml --ref main`

## One-time setup
1. Create a GitHub repository and push these files to `main`, including the `.github` folder.
   ```bash
   git init -b main
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR-USERNAME/todo-api.git
   git push -u origin main
   ```
2. Wait for the run in the **Actions** tab. It pushes the image and warns that Render is not set up.
3. On GitHub, open the package (your profile → **Packages**) → **Package settings** → change visibility to **Public**.
4. On Render: **New → Web Service → Existing Image**, enter `ghcr.io/your-username/todo-api:latest` (all lowercase) and pick the Free instance.
5. In the Render service **Settings**, copy the **Deploy Hook** URL. Keep it secret.
6. In the GitHub repo: **Settings → Secrets and variables → Actions**
   - **Secrets** tab: `RENDER_DEPLOY_HOOK_URL` = the hook URL
   - **Variables** tab: `APP_URL` = your service URL, such as `https://todo-api-xxxx.onrender.com`
7. Run the workflow manually once and check that all jobs pass.

## Live demo
1. Open `APP_URL/health` and note the `version`.
2. Make a small change, for example add `"message": "hello class"` to the `health` response in `app/main.py`.
3. `git commit -am "Demo change"` then `git push`.
4. Show the jobs running in the **Actions** tab.
5. Reload `/health`: the message appears and `version` matches the new commit.

To show the gate, push a failing test: `build` and `deploy` are skipped.

**Before presenting:** free Render services sleep after 15 idle minutes and take about a minute to wake, so open the URL a few minutes early. Rehearse the whole demo once.
