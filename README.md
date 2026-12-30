# Wisecow on Kubernetes

This is my AccuKnox QA Trainee assessment work.

Wisecow is a small web server. It shows a random fortune message with
cowsay. Original app is from https://github.com/nyrahul/wisecow

## What I did

Problem 1:
- Dockerfile to build the wisecow image
- k8s files for namespace, deployment, service and ingress
- github actions file to build and push image to GHCR
- deploy job will update kubernetes if kubeconfig secret is added
- ingress file has TLS using cert-manager, domain needs to be changed
  to a real domain before using it

Problem 2 (selected 2):
- scripts/system_health.py
- scripts/app_health_checker.py

## Run locally

```
docker build -t wisecow .
docker run -p 4499:4499 wisecow
```

Then open http://localhost:4499

## Kubernetes

```
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl -n wisecow get pods,service
```

For TLS, first install nginx ingress and cert-manager in cluster.
Change domain in k8s/ingress.yaml and email in
k8s/cluster-issuer.yaml, then apply both files.

## Scripts

```
python3 scripts/system_health.py
python3 scripts/app_health_checker.py http://localhost:4499
```
