# Test cases

1. Build docker image - image should build without error.
2. Run container on port 4499 - wisecow page should open.
3. Refresh page few times - page should load every time.
4. Apply k8s files - namespace, deployment and service should create.
5. Check pods - 2 pods should be in Running state.
6. Open service using port-forward - wisecow page should open.
7. Delete one pod - new pod should come up automatically.
8. Push code to main branch - github actions should build and push image.
9. Check GHCR - my wisecow image should be present there.
10. Open domain with https after TLS setup - certificate should be valid.
11. Run system_health.py - cpu, memory, disk and processes should print.
12. Run app_health_checker.py with running app - it should show UP.
13. Run app_health_checker.py with stopped app - it should show DOWN.
