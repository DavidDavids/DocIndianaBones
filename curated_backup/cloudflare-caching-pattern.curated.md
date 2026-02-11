<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/DevDocs/cloudflare-caching-pattern.md
PROCESSED: 2026-01-17T04:30:17.078146
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.40), security/temporal (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Cloudflare Caching Pattern

← [Back to README](../README.md)

## Overview

This document describes the edge caching implementation pattern for EveAuxilium, inspired by Troy Hunt's architectural approach for "Have I Been Pwned". The strategy follows the principle of "cache at the edge, minimize backend calls" to optimize performance and reduce infrastructure costs.

## Core Philosophy: Cache at the Edge, Minimize Backend Calls

### The Troy Hunt Model

Troy Hunt's "Have I Been Pwned" service demonstrates the effectiveness of aggressive edge caching for high-traffic applications. Key principles include:

- **Maximize Cache Hit Ratios**: Serve as much content as possible from edge locations
- **Intelligent Cache Invalidation**: Strategic cache purging for data freshness without performance impact
- **Cost Optimization**: Reduce origin server load and associated cloud compute costs
- **Global Performance**: Leverage CDN edge locations for optimal user experience worldwide

### Application to EveAuxilium

EveAuxilium adapts this model for Eve Online utility applications by caching:

- Static web assets (CSS, JavaScript, images)
- API responses for frequently requested game data
- Aggregated statistics and public information
- User interface components and templates

## Implementation Steps

### 1. CDN Cache Rules Configuration

#### Cloudflare Page Rules Setup

```
Static Assets:
Pattern: *.css, *.js, *.png, *.jpg, *.woff2
Cache Level: Cache Everything
Edge Cache TTL: 1 month
Browser Cache TTL: 1 week

API Responses:
Pattern: /api/public/*
Cache Level: Cache Everything
Edge Cache TTL: 5 minutes
Browser Cache TTL: 1 minute

API Aggregated Data:
Pattern: /api/aggregate/*
Cache Level: Cache Everything
Edge Cache TTL: 15 minutes
Browser Cache TTL: 5 minutes
```

#### Cache Purging Strategy

```
Immediate Purge:
- Critical game data updates
- Security-related information changes

Scheduled Purge:
- Daily market data refresh
- Weekly statistics compilation
```

### 2. API Cache Headers Implementation

#### HTTP Cache Headers for Static Content

```http
Cache-Control: public, max-age=31536000, immutable
ETag: "hash-of-content"
Expires: Mon, 01 Jan 2025 00:00:00 GMT
Vary: Accept-Encoding
```

#### HTTP Cache Headers for API Responses

```http
# Public API Data (5 minutes)
Cache-Control: public, max-age=300, s-maxage=300
ETag: "response-hash"
Last-Modified: Wed, 15 Nov 2023 10:00:00 GMT

# Aggregate Data (15 minutes)
Cache-Control: public, max-age=900, s-maxage=900
ETag: "aggregate-hash"
Vary: Accept, Accept-Encoding

# Real-time Data (30 seconds)
Cache-Control: public, max-age=30, s-maxage=30, must-revalidate
ETag: "realtime-hash"
```

#### Example ASP.NET Core Implementation

```csharp
// In API Controllers
[HttpGet]
[ResponseCache(Duration = 300, Location = ResponseCacheLocation.Any)]
public async Task<IActionResult> GetPublicData()
{
    Response.Headers.Add("Cache-Control", "public, max-age=300, s-maxage=300");
    Response.Headers.Add("Vary", "Accept, Accept-Encoding");
    
    var data = await _dataService.GetPublicDataAsync();
    var etag = GenerateETag(data);
    Response.Headers.Add("ETag", etag);
    
    return Ok(data);
}
```

### 3. Sensitive Data Handling

#### Never Cache at Edge

**Private User Data:**
- Authentication tokens
- Personal settings
- Private character information
- Account-specific data

**Security-Critical Information:**
- API keys
- Session data
- User credentials
- Private communications

#### Implementation Safeguards

```http
# Headers for Private Data
Cache-Control: private, no-cache, no-store, must-revalidate
Pragma: no-cache
Expires: 0
```

```csharp
// In ASP.NET Core
[ResponseCache(NoStore = true, Location = ResponseCacheLocation.None)]
public async Task<IActionResult> GetPrivateUserData()
{
    Response.Headers.Add("Cache-Control", "private, no-cache, no-store, must-revalidate");
    Response.Headers.Add("Pragma", "no-cache");
    Response.Headers.Add("Expires", "0");
    
    // Return private data
}
```

## Cache Invalidation Strategies

### Automatic Invalidation

- **Time-based Expiration**: Natural cache expiry based on TTL values
- **Version-based Purging**: Cache busting through asset versioning
- **Event-driven Invalidation**: Webhook-triggered cache purges for critical updates

### Manual Invalidation

```bash
# Cloudflare API Cache Purge
curl -X POST "https://api.cloudflare.com/client/v4/zones/{zone_id}/purge_cache" \
  -H "Authorization: Bearer {api_token}" \
  -H "Content-Type: application/json" \
  --data '{"files":["https://example.com/api/public/data"]}'
```

## Monitoring and Optimization

### Key Metrics

- **Cache Hit Ratio**: Target >90% for static assets, >70% for API responses
- **Origin Server Load**: Monitor for significant reduction in direct requests
- **Response Times**: Track global performance improvements
- **Bandwidth Savings**: Measure reduction in origin bandwidth consumption

### Performance Monitoring

```javascript
// Client-side cache performance tracking
const performanceData = {
  cacheHit: response.headers.get('cf-cache-status') === 'HIT',
  responseTime: performance.now() - startTime,
  endpoint: request.url
};

// Send to analytics
analytics.track('cache_performance', performanceData);
```

## Benefits and Expected Outcomes

### Performance Improvements

- **Reduced Latency**: 60-80% improvement in response times for cached content
- **Global Consistency**: Uniform performance across geographic regions
- **Offline Resilience**: Service worker integration with edge caching for offline capabilities

### Cost Optimization

- **Reduced Origin Costs**: Decreased compute and bandwidth usage on backend services
- **Predictable Scaling**: Edge caching provides natural traffic spike protection
- **Infrastructure Efficiency**: Lower server resource requirements for equivalent user load

## References and Further Reading

### Troy Hunt's Resources

- [Troy Hunt's Azure Architecture Posts](https://www.troyhunt.com/tag/azure/)
- [Building a Cloud-Based Service](https://www.troyhunt.com/serverless-to-the-max-implementing-a-static-website/)
- [Azure Cost Management Strategies](https://www.troyhunt.com/how-i-got-pwned-by-my-cloud-costs/)
- [Have I Been Pwned Architecture Deep Dive](https://www.troyhunt.com/working-with-154-million-records-on/)

### Cloudflare Documentation

- [Cloudflare Cache Control](https://developers.cloudflare.com/cache/concepts/cache-control/)
- [Page Rules Configuration](https://developers.cloudflare.com/rules/page-rules/)
- [Cache API Documentation](https://developers.cloudflare.com/api/operations/zone-purge)
- [Performance Best Practices](https://developers.cloudflare.com/fundamentals/speed/)

### Related Project Documentation

- [Architecture Guidance](architecture-guidance.md) - Overall architectural principles
- [CDN Choice](cdn-choice.md) - Rationale for Cloudflare selection

---

*This caching pattern will evolve based on real-world usage data and performance metrics from the EveAuxilium deployment.*
