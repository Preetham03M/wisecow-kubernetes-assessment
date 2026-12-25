# Wisecow Test Cases

| ID | Test case | Steps | Expected result |
|---|---|---|---|
| TC-01 | Docker image builds | Run `docker build -t wisecow .` | Image builds without error |
| TC-02 | Container starts | Run `docker run --rm -p 4499:4499 wisecow` | Log shows wisdom is served on port 4499 |
| TC-03 | Application response | Open `http://localhost:4499` | A cowsay fortune message is displayed |
| TC-04 | Refresh response | Refresh the page a few times | The page loads successfully each time |
| TC-05 | Kubernetes deployment | Run `kubectl apply -k k8s/` | Namespace, deployment and service are created |
| TC-06 | Pod health | Run `kubectl -n wisecow get pods` | Both pods are Running and Ready |
| TC-07 | Service access | Port-forward the service and open it in a browser | Wisecow page opens through the service |
| TC-08 | Pod recovery | Delete one pod and check pods again | Kubernetes creates a replacement pod |
| TC-09 | CI image build | Push a change to `main` | GitHub Actions builds and pushes a new GHCR image |
| TC-10 | CD rollout | Push with `KUBE_CONFIG` secret configured | Deployment updates and rollout succeeds |
| TC-11 | TLS access | Open the configured domain using HTTPS | Certificate is valid and Wisecow page opens |
| TC-12 | HTTP redirect | Open the configured domain using HTTP | Request redirects to HTTPS |
| TC-13 | System health script | Run `python3 scripts/system_health.py` | CPU, memory, disk and processes are printed |
| TC-14 | System health alert | Run with a very low limit, for example `--cpu-limit 0` | Alert is printed and written to the log |
| TC-15 | App health - UP | Run checker against a running Wisecow URL | Output shows UP with HTTP status |
| TC-16 | App health - DOWN | Run checker against a stopped URL | Output shows DOWN and exit code is 1 |
