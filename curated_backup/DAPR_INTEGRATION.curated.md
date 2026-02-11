<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/EveAuxiliumAPI/docs/DAPR_INTEGRATION.md
PROCESSED: 2026-01-17T04:30:17.082755
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/integration (1.00), operations/deployment (0.70), security/governance (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# DAPR Integration Guide

This document explains how to use and extend the DAPR integration in the EveAuxiliumAPI project.

## Overview

DAPR (Distributed Application Runtime) has been integrated to provide distributed state management for the caching layer. This enables the API to scale horizontally while maintaining shared state across instances.

## Architecture

### Current Integration

- **State Management**: The `ICacheService` can now use DAPR state store instead of in-memory storage
- **Service Implementation**: `DaprCacheService` implements the same interface as `CacheService`
- **Configuration**: DAPR integration is controlled via the `USE_DAPR` environment variable
- **State Store**: Redis is configured as the default state store backend

### Service Selection

The application automatically selects the appropriate cache service:

```csharp
var useDapr = Environment.GetEnvironmentVariable("USE_DAPR")?.ToLowerInvariant() == "true";
if (useDapr)
{
    builder.Services.AddDapr();
    builder.Services.AddScoped<ICacheService, DaprCacheService>();
}
else
{
    builder.Services.AddMemoryCache();
    builder.Services.AddScoped<ICacheService, CacheService>();
}
```

## Development Setup

### Prerequisites

1. **DAPR CLI**: Install the DAPR CLI
   ```bash
   curl -fsSL https://raw.githubusercontent.com/dapr/cli/master/install/install.sh | /bin/bash
   ```

2. **Docker**: Required for Redis state store
   ```bash
   # Install Docker if not already installed
   ```

3. **DAPR Initialization**: Initialize DAPR runtime
   ```bash
   dapr init
   ```

### Starting with DAPR

Use the provided script to start the application with DAPR:

```bash
./scripts/dapr/start-with-dapr.sh
```

This script will:
- Check DAPR installation and initialization
- Start Redis container for state store
- Set environment variables
- Launch the application with DAPR sidecar

### Starting without DAPR

For regular development without DAPR:

```bash
dotnet run
```

The application will automatically use in-memory caching.

### Stopping DAPR

To stop the DAPR environment:

```bash
./scripts/dapr/stop-dapr.sh
```

## Configuration Files

### dapr.yaml

Main DAPR configuration file specifying:
- App ID: `eveauxiliumapi`
- App port: `5129`
- Components path: `./dapr/components`

### dapr/components/statestore.yaml

Redis state store component configuration:
- Component name: `statestore`
- Type: `state.redis`
- Redis host: `localhost:6379`

## Extending DAPR Integration

### Adding New Components

1. Create component YAML files in `dapr/components/`
2. Reference components in your services via DaprClient
3. Update documentation with usage examples

### Example: Adding a Pub/Sub Component

```yaml
# dapr/components/pubsub.yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: pubsub
spec:
  type: pubsub.redis
  version: v1
  metadata:
  - name: redisHost
    value: localhost:6379
```

### Using DAPR Client in Services

Inject `DaprClient` and use DAPR APIs:

```csharp
public class MyService
{
    private readonly DaprClient _daprClient;
    
    public MyService(DaprClient daprClient)
    {
        _daprClient = daprClient;
    }
    
    public async Task PublishEvent(string topic, object data)
    {
        await _daprClient.PublishEventAsync("pubsub", topic, data);
    }
}
```

## Production Deployment

### Environment Variables

- `USE_DAPR=true`: Enable DAPR integration
- Redis connection details should be configured in production

### Kubernetes Deployment

When deploying to Kubernetes with DAPR:

1. Install DAPR on your cluster
2. Apply component configurations
3. Add DAPR annotations to your deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: eveauxiliumapi
spec:
  template:
    metadata:
      annotations:
        dapr.io/enabled: "true"
        dapr.io/app-id: "eveauxiliumapi"
        dapr.io/app-port: "5129"
```

## Testing DAPR Integration

### Validation

The existing validation scripts work with both DAPR and non-DAPR modes:

```bash
# Validate .NET 9 compatibility
./scripts/validate-dotnet-version.sh

# Test endpoints (works with DAPR enabled)
./scripts/test-net9-endpoints.sh
```

### Cache Testing

The cache service maintains the same interface, so existing code works unchanged:

```csharp
// This works with both CacheService and DaprCacheService
_cacheService.Set("key", "value", TimeSpan.FromMinutes(30));
var cached = _cacheService.Get<string>("key");
```

## Benefits

### Scalability
- Shared state across multiple application instances
- Horizontal scaling without losing cached data

### Resilience
- Redis persistence options for cache durability
- DAPR handles connection management and retries

### Observability
- DAPR provides built-in metrics and tracing
- Standardized service-to-service communication

## Future Extensions

This DAPR integration provides a foundation for:

1. **Service-to-Service Communication**: Add HTTP/gRPC service invocation
2. **Event-Driven Architecture**: Implement pub/sub for decoupled services  
3. **Secret Management**: Use DAPR secret stores for configuration
4. **Binding Components**: Integrate with external systems
5. **Actor Framework**: Implement stateful actor patterns

## Troubleshooting

### Common Issues

1. **DAPR not initialized**: Run `dapr init`
2. **Redis not running**: Check `docker ps` and start Redis container
3. **Port conflicts**: Ensure ports 3500, 50001, and 6379 are available
4. **Component errors**: Check component YAML syntax and Redis connectivity

### Logs

Check DAPR sidecar logs:
```bash
docker logs dapr_eveauxiliumapi
```

### Health Checks

DAPR provides health endpoints:
- `http://localhost:3500/v1.0/healthz`
- Application health: `http://localhost:5129/health`

---

**Note**: This integration maintains backward compatibility. Existing code works unchanged whether DAPR is enabled or not.
