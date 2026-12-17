# Student Toolkit | DevOps Cloud Project

A Flask web application for IMSciences Cloud Computing: weighted GPA, attendance and marks calculators. No database or personal data collection is needed. A `/health` endpoint reports the release and exact pipeline build ID.

## Local setup (Windows PowerShell)

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -v
python app.py
```
Open http://127.0.0.1:5000. Press Ctrl+C to stop.

## Docker

Use Docker Desktop with Linux containers. `docker build -t student-toolkit:local .` then `docker run --rm -p 8081:8000 --name student-toolkit student-toolkit:local`. Open http://localhost:8081. Use `docker logs student-toolkit`, `docker stop student-toolkit` from another terminal. The Dockerfile packages Flask and Gunicorn. Create a public Docker Hub repository named `student-toolkit` (source has no secrets). Use a Docker Hub access token for publishing.

## Azure target and credentials (configure before enabling deployment)

Create a **separate** Linux custom-container Web App, not the previous code-only portfolio app. Use classic container mode (`az webapp create --sitecontainers-app false ... --container-image-name ...`); set `WEBSITES_PORT=8000`, disable registry auto-deploy, enable HTTPS. Try F1 if the subscription permits container hosting; otherwise review Basic B1 cost before creating. Use an approved public Docker Hub image. Set the same Azure app and resource group in both pipelines. For GitHub, configure an Entra federated credential for repository main branch and grant Website Contributor scoped to the Web App. Add repo secrets AZURE_CLIENT_ID, AZURE_TENANT_ID, AZURE_SUBSCRIPTION_ID and DOCKERHUB_TOKEN; repo variables DOCKERHUB_USERNAME, AZURE_APP, AZURE_RG. Set DEPLOY_ENABLED=true only after setup. Jenkins uses a separate scoped service principal with a client secret. Never commit credentials.

## Pipelines

- `.github/workflows/ci.yml`: push, pull request, reusable test workflow.
- `.github/workflows/deploy.yml`: main push or manual trigger; tests, Docker build and publish, Azure OIDC, deploy and check exact build.
- `Jenkinsfile`: SCM checkout, dependency installation, build, testing, Docker build, publishing, Azure deployment and verification. Use a Pipeline from SCM job for main, with Git and Pipeline plugins and Credentials Binding. Configure Jenkins credentials `dockerhub` (username/token) and `azure-sp` (client ID/client secret). Supply parameters for Docker Hub username, Azure app, group, tenant and subscription. Poll SCM triggers on changes; configure defaults for automated runs. Keep Jenkins and GitHub deploy runs separate during verification to prevent races on the same target.
- `jenkins/Dockerfile`: optional local Jenkins controller with Docker CLI. Mount Docker Desktop socket only on a trusted lab machine; socket grants powerful host access. Bind Jenkins UI to localhost. Do not expose it publicly or run untrusted repositories.

## Demonstration checklist

Invite real collaborators; assign issues and use a project board, feature branches and approved pull requests. Demonstrate the Git commands and a simulated merge conflict. Capture actual screenshots of local app, Docker logs/image, both successful pipelines and Azure URL. For failure, deliberately change a test expectation on a controlled branch and capture failure, then fix it. For a release, add a meaningful feature in a PR. For recovery, redeploy a prior immutable image tag and verify `/health`. Explore Azure logs, Monitor metrics and health endpoint. Record actual contributions rather than inventing them.

Deployment is not configured until the account-specific setup is complete.
