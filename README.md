# Wisecow on Kubernetes

AccuKnox QA Trainee practical assessment.

Wisecow is a small web server. When we open it in a browser, it shows a
random fortune message using cowsay. The original application is from
https://github.com/nyrahul/wisecow and its Apache-2.0 licence is kept
in this repository.

## What is done

Problem Statement 1:

- `Dockerfile` builds the Wisecow container image.
- `k8s/deployment.yaml` runs 2 replicas of the application.
- `k8s/service.yaml` exposes the application inside Kubernetes.
- `.github/workflows/ci-cd.yml` builds and pushes the image to GitHub
  Container Registry (GHCR) on every push to `main`.
- The deploy job updates Kubernetes when a `KUBE_CONFIG` GitHub secret
  is available.
- `k8s/ingress.yaml` and `k8s/cluster-issuer.yaml` provide HTTPS/TLS
  using NGINX Ingress and cert-manager with Let's Encrypt.

Problem Statement 2, selected objectives:

1. System Health Monitoring Script: `scripts/system_health.py`
4. Application Health Checker: `scripts/app_health_checker.py`

## Run with Docker

```bash
docker build -t wisecow .
docker run --rm -p 4499:4499 wisecow
```

Open http://localhost:4499

## Deploy on Kubernetes

```bash
kubectl apply -k k8s/
kubectl -n wisecow get pods,service
kubectl -n wisecow port-forward service/wisecow-service 8080:80
```

Open http://localhost:8080

For a local cluster, the image can also be built and loaded into the
cluster instead of pulling it from GHCR.

## CI/CD

On every push to `main`, GitHub Actions:

1. Checks out the code.
2. Logs in to GHCR using `GITHUB_TOKEN`.
3. Builds the Docker image.
4. Pushes `latest` and commit-SHA tags.
5. If the `KUBE_CONFIG` secret is set, applies the Kubernetes files,
   updates the deployment image and waits for the rollout.

`KUBE_CONFIG` should contain the base64-encoded kubeconfig file.
No password or kubeconfig is stored in this repository.

## TLS

1. Install NGINX Ingress Controller and cert-manager in the cluster.
2. Point a real domain to the ingress controller.
3. Replace `wisecow.example.com` in `k8s/ingress.yaml`.
4. Replace the email in `k8s/cluster-issuer.yaml`.
5. Apply both files:

```bash
kubectl apply -f k8s/cluster-issuer.yaml
kubectl apply -f k8s/ingress.yaml
kubectl -n wisecow get ingress,certificate
```

cert-manager creates the `wisecow-tls` secret and renews the
certificate automatically.

## Scripts

System health:

```bash
python3 scripts/system_health.py
python3 scripts/system_health.py --cpu-limit 80 --memory-limit 80 --disk-limit 80
```

It prints CPU, memory, disk and process count. If a value crosses its
limit, it prints an alert, writes it to `system_health.log` and exits
with code 1.

Application health:

```bash
python3 scripts/app_health_checker.py http://localhost:4499
```

HTTP 200-399 means the application is UP. No response or another status
after the retries means it is DOWN and the script exits with code 1.

## Project structure

```text
.
├── .github/workflows/ci-cd.yml
├── Dockerfile
├── k8s/
│   ├── cluster-issuer.yaml
│   ├── deployment.yaml
│   ├── ingress.yaml
│   ├── kustomization.yaml
│   ├── namespace.yaml
│   └── service.yaml
├── scripts/
│   ├── app_health_checker.py
│   └── system_health.py
├── TEST_CASES.md
├── wisecow.sh
└── README.md
```
