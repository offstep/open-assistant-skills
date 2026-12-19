---
name: docker-containers
description: Build secure, reproducible, efficient Docker images and container-based development and deployment workflows.
version: 1.0.0
---

# Docker & Containers

## Use when
Creating or debugging Dockerfiles, Compose stacks, images, networking, volumes, health checks, or container release workflows.

## Workflow
1. Inspect existing Docker and Compose configuration, ignore rules, base images, deployment target, architecture, and build process.
2. Define the process contract: command, port, health endpoint, writable paths, configuration, dependencies, and shutdown behavior.
3. Prefer multi-stage builds and copy only runtime artifacts into the final image.
4. Use a maintained, appropriately small base image. Pin versions or digests according to the update policy.
5. Run as a non-root user with explicit working directory, ownership, and minimal runtime packages.
6. Exclude VCS data, local environments, secrets, caches, tests, and unnecessary large files from build context.
7. Keep secrets out of image layers, build arguments, source files, and logs. Inject them through approved runtime secret facilities.
8. Add health checks only when they measure meaningful readiness or liveness.
9. In Compose, use readiness-aware dependencies, narrowly scoped networks, and persistent volumes only for data that must survive recreation.
10. Build and run locally; inspect logs, health, shutdown, and image contents.

## Safety
- Never mount the container runtime socket into an application container by default.
- Avoid privileged containers and broad Linux capabilities.
- Treat host bind mounts as access to host data; scope paths narrowly.
- Prefer read-only root filesystems where practical and explicitly define writable paths.
- Use exec-form commands so signals reach the application.
- Before deleting volumes, explain data-loss consequences and obtain explicit approval.
- Do not present containers as a complete security boundary against a hostile host or kernel.

## Output
Report changed files, image configuration, ports and volumes, security choices, commands run, and verification evidence. Never claim an image was built or deployed unless confirmed.