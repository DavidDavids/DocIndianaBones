<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/deployment/K8S_DEPLOYMENT.md
PROCESSED: 2026-01-17T04:30:18.492788
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), security/governance (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Kubernetes Deployment Guide

## Overview

Echo_Memory v1.0.0 is production-ready for Kubernetes deployment with:
- **Liveness Probes**: Detects if the pod needs restart
- **Readiness Probes**: Controls traffic routing to healthy pods
- **ConfigMap**: Externalized configuration
- **PersistentVolumeClaim**: Data persistence across pod restarts
- **Resource Limits**: Memory and CPU controls
- **Security Context**: Non-root user, dropped capabilities
- **Graceful Shutdown**: Proper termination handling

## Configuration

Echo_Memory supports the following environment variables:

### API Configuration
- `API_HOST` - Bind address (default: `0.0.0.0`)
- `API_PORT` - HTTP port (default: `8000`)
- `LOG_LEVEL` - Logging level (default: `INFO`)

### Memory Configuration
- `MEMORY_STORAGE_PATH` - JSON storage file path (default: `/data/memory.json`)
- `MEMORY_INDEX_DIR` - Whoosh index directory (default: `/data/index`)
- `MEMORY_PERSISTENCE_ENABLED` - Enable persistence (default: `true`)
- `MEMORY_USE_INDEXING` - Enable full-text search (default: `true`)

## Quick Start

### 1. Build Docker Image

```bash
docker build -t echo-memory:1.0.0 -f Dockerfile .
```

If using a registry:
```bash
docker tag echo-memory:1.0.0 your-registry.com/echo-memory:1.0.0
docker push your-registry.com/echo-memory:1.0.0
```

### 2. Update Deployment

Edit `k8s-deployment.yaml` and update the image reference:

```yaml
spec:
  containers:
  - name: echo-memory
    image: your-registry.com/echo-memory:1.0.0  # Update this
```

### 3. Deploy to Kubernetes

```bash
kubectl apply -f k8s-deployment.yaml
```

This creates:
- ConfigMap: `echo-memory-config`
- PersistentVolumeClaim: `echo-memory-data` (1Gi)
- Deployment: `echo-memory` (1 replica)
- Service: `echo-memory` (ClusterIP on port 9000)

### 4. Verify Deployment

```bash
# Check pod status
kubectl get pods -l app=echo-memory

# Check deployment
kubectl get deployment echo-memory

# View logs
kubectl logs -f deployment/echo-memory

# Check readiness
kubectl exec deployment/echo-memory -- curl -s http://localhost:8000/api/v1/ready
```

## Health Checks

### Liveness Probe
- **Endpoint**: `GET /api/v1/health`
- **Purpose**: Detects if pod is alive
- **K8s Action**: Restarts pod on failure
- **Config**: `initialDelaySeconds: 10, periodSeconds: 30`

### Readiness Probe
- **Endpoint**: `GET /api/v1/ready`
- **Purpose**: Checks if pod can accept traffic
- **K8s Action**: Removes from service endpoints on failure
- **Config**: `initialDelaySeconds: 5, periodSeconds: 10`

## Configuration Management

### Modify Configuration

Edit the ConfigMap and restart pods:

```bash
kubectl edit configmap echo-memory-config
kubectl rollout restart deployment/echo-memory
```

### Example: Disable Indexing

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: echo-memory-config
data:
  MEMORY_USE_INDEXING: "false"  # Changed from true
  # ... other config
```

Then restart:
```bash
kubectl apply -f k8s-deployment.yaml
kubectl rollout restart deployment/echo-memory
```

## Accessing the Service

### From Within Cluster

```bash
# Service DNS name
curl http://echo-memory:9000/api/v1/health

# Full FQDN
curl http://echo-memory.default.svc.cluster.local:9000/api/v1/ready
```

### Port Forward (Development)

```bash
kubectl port-forward service/echo-memory 9000:9000
curl http://localhost:9000/api/v1/health
```

### Ingress (Production)

Create an Ingress resource:

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: echo-memory
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  tls:
  - hosts:
    - memory.example.com
    secretName: echo-memory-tls
  rules:
  - host: memory.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: echo-memory
            port:
              number: 9000
```

## Monitoring

### Check Pod Health

```bash
# Pod status
kubectl get pods -l app=echo-memory

# Detailed pod info
kubectl describe pod -l app=echo-memory

# Check readiness
kubectl get endpoints echo-memory
```

### View Logs

```bash
# Current logs
kubectl logs -l app=echo-memory

# Follow logs
kubectl logs -f -l app=echo-memory

# Previous container logs (after restart)
kubectl logs -l app=echo-memory --previous
```

### Resource Usage

```bash
# CPU and memory usage
kubectl top pod -l app=echo-memory

# Resource limits
kubectl describe pod -l app=echo-memory | grep -A 5 "Limits:"
```

## Troubleshooting

### Pod Not Ready

Check readiness probe:
```bash
kubectl get pods -l app=echo-memory
kubectl describe pod -l app=echo-memory | grep -A 10 "Readiness:"
kubectl logs -l app=echo-memory --tail=50
```

Common issues:
- Memory client initialization failed
- Insufficient permissions on `/data` directory
- ConfigMap not properly mounted

### Pod Restarting

Check liveness probe:
```bash
kubectl describe pod -l app=echo-memory | grep -A 10 "Liveness:"
kubectl logs -l app=echo-memory --previous
```

Common issues:
- Memory pressure (increase limits)
- Health endpoint timeout (check network)
- Application crashes (check logs)

### Storage Issues

Check PVC status:
```bash
kubectl get pvc echo-memory-data
kubectl describe pvc echo-memory-data
```

Verify mount:
```bash
kubectl exec deployment/echo-memory -- ls -la /data
kubectl exec deployment/echo-memory -- df -h /data
```

### Configuration Not Applied

```bash
# Verify ConfigMap
kubectl get configmap echo-memory-config -o yaml

# Check environment in pod
kubectl exec deployment/echo-memory -- env | grep MEMORY

# Restart deployment
kubectl rollout restart deployment/echo-memory
```

## Scaling Considerations

**Current Limitation**: Echo_Memory uses file-based storage and is **not designed for horizontal scaling** with multiple replicas.

For high availability:
1. Use `replicas: 1` with anti-affinity rules
2. Configure PVC with a StorageClass that supports `ReadWriteMany` if needed
3. Consider implementing a shared storage backend (Redis, PostgreSQL) for multi-replica support

## Security Best Practices

Current security configuration:
- ✅ Non-root user (UID 1000)
- ✅ All capabilities dropped
- ✅ No privilege escalation
- ✅ Resource limits enforced

Additional recommendations:
1. Use NetworkPolicies to restrict traffic
2. Enable Pod Security Standards (restricted)
3. Use secrets for sensitive configuration
4. Enable RBAC with minimal permissions
5. Regular security scanning of images

## Production Checklist

- [ ] Image pushed to private registry
- [ ] Storage class configured for PVC
- [ ] Resource limits tuned for workload
- [ ] Monitoring and alerting configured
- [ ] Backup strategy for PVC implemented
- [ ] Ingress with TLS certificate
- [ ] NetworkPolicy defined
- [ ] Pod Security Policy/Standards enforced
- [ ] Log aggregation configured
- [ ] Disaster recovery tested

## Next Steps

1. **Metrics**: Add Prometheus metrics endpoint
2. **Distributed Storage**: Implement Redis/PostgreSQL backend
3. **Horizontal Scaling**: Multi-replica support
4. **Observability**: Add OpenTelemetry tracing
5. **Backup**: Automated PVC snapshots

