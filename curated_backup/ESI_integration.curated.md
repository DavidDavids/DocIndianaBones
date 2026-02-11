<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/Auxilium-Eve.Online/docs/api/ESI_integration.md
PROCESSED: 2026-01-17T04:30:17.063644
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/security (0.80), tools/integration (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# ESI Integration Guide

## Overview

This document provides comprehensive guidance for integrating with the Eve Online ESI (EVE Swagger Interface) API in the Auxilium-Eve.Online project.

## ESI API Basics

The Eve Online ESI is a RESTful web service that provides access to Eve Online game data. It uses standard HTTP methods and returns JSON-formatted responses.

### Base URL
```
https://esi.evetech.net/latest/
```

### API Versioning
ESI uses semantic versioning with the following stability levels:
- **Latest**: Most current version (recommended for development)
- **Legacy**: Older versions maintained for backward compatibility
- **Dev**: Development versions (not recommended for production)

## Authentication

### OAuth 2.0 Flow

ESI uses OAuth 2.0 for authentication. The flow involves:

1. **Authorization Request**: Redirect user to Eve Online SSO
2. **Authorization Grant**: User grants permission
3. **Access Token**: Exchange authorization code for access token
4. **Refresh Token**: Obtain new access tokens when expired

### Implementation Example

```csharp
public class EsiAuthService
{
    private readonly HttpClient _httpClient;
    private readonly IConfiguration _config;

    public async Task<string> GetAuthorizationUrl(string state)
    {
        var clientId = _config["EveOnline:ClientId"];
        var redirectUri = _config["EveOnline:RedirectUri"];
        var scopes = "esi-characters.read_standings.v1 esi-characters.read_blueprints.v1";
        
        return $"https://login.eveonline.com/v2/oauth/authorize/" +
               $"?response_type=code" +
               $"&redirect_uri={Uri.EscapeDataString(redirectUri)}" +
               $"&client_id={clientId}" +
               $"&scope={Uri.EscapeDataString(scopes)}" +
               $"&state={state}";
    }

    public async Task<TokenResponse> ExchangeCodeForToken(string code)
    {
        // Implementation for token exchange
    }
}
```

## Rate Limiting

ESI implements rate limiting to ensure service stability:

- **Burst Rate**: 100 requests per 10-second window
- **Sustained Rate**: 20 requests per second
- **Headers**: Check `X-ESI-Error-Limit-Remain` and `X-ESI-Error-Limit-Reset`

### Rate Limiting Implementation

```csharp
public class EsiRateLimiter
{
    private readonly SemaphoreSlim _semaphore;
    private DateTime _lastRequest = DateTime.MinValue;
    
    public async Task WaitForRateLimit()
    {
        await _semaphore.WaitAsync();
        try
        {
            var elapsed = DateTime.UtcNow - _lastRequest;
            var minInterval = TimeSpan.FromMilliseconds(50); // 20 requests per second
            
            if (elapsed < minInterval)
            {
                await Task.Delay(minInterval - elapsed);
            }
            
            _lastRequest = DateTime.UtcNow;
        }
        finally
        {
            _semaphore.Release();
        }
    }
}
```

## Common ESI Endpoints

### Character Information
```http
GET /characters/{character_id}/
GET /characters/{character_id}/portrait/
GET /characters/{character_id}/corporation/
```

### Market Data
```http
GET /markets/{region_id}/orders/
GET /markets/{region_id}/history/
GET /markets/prices/
```

### Universe Data
```http
GET /universe/systems/{system_id}/
GET /universe/stations/{station_id}/
GET /universe/structures/{structure_id}/
```

## Error Handling

ESI returns standard HTTP status codes:

- **200**: Success
- **304**: Not Modified (when using ETags)
- **400**: Bad Request
- **401**: Unauthorized
- **403**: Forbidden
- **404**: Not Found
- **420**: Error Limited (rate limit exceeded)
- **500**: Internal Server Error

### Error Response Example

```json
{
  "error": "invalid_request",
  "error_description": "The request is missing a required parameter"
}
```

## Caching Strategy

### ETags
ESI supports ETags for efficient caching:

```csharp
public async Task<ApiResponse<T>> GetWithETag<T>(string endpoint, string etag = null)
{
    var request = new HttpRequestMessage(HttpMethod.Get, endpoint);
    if (!string.IsNullOrEmpty(etag))
    {
        request.Headers.IfNoneMatch.Add(new EntityTagHeaderValue(etag));
    }
    
    var response = await _httpClient.SendAsync(request);
    
    if (response.StatusCode == HttpStatusCode.NotModified)
    {
        return new ApiResponse<T> { NotModified = true };
    }
    
    // Handle successful response
}
```

### Data Expiration
Different endpoints have different cache expiration times:
- **Static Data**: 1-24 hours
- **Market Data**: 5-60 minutes  
- **Character Data**: 1-60 minutes

## Best Practices

1. **Use ETags**: Always use ETags for cacheable endpoints
2. **Respect Rate Limits**: Implement proper rate limiting
3. **Handle Errors Gracefully**: Implement retry logic with exponential backoff
4. **Cache Aggressively**: Cache responses to reduce API calls
5. **Use Appropriate Scopes**: Only request necessary OAuth scopes
6. **Monitor Usage**: Track API usage and performance metrics

## Security Considerations

- **Token Storage**: Store tokens securely (encrypted database, Azure Key Vault)
- **Token Refresh**: Implement automatic token refresh
- **Scope Validation**: Validate required scopes before API calls
- **Rate Limit Monitoring**: Monitor and alert on rate limit violations

## Testing

### Mock ESI Service
```csharp
public class MockEsiService : IEsiService
{
    public async Task<Character> GetCharacter(int characterId)
    {
        // Return mock data for testing
        return new Character
        {
            Id = characterId,
            Name = "Test Character",
            CorporationId = 1000001
        };
    }
}
```

## Troubleshooting

### Common Issues

1. **420 Error Limited**: Implement proper rate limiting
2. **401 Unauthorized**: Check token validity and scopes
3. **403 Forbidden**: Verify character has access to requested data
4. **Cache Issues**: Ensure proper ETag handling

### Debugging Tools

- **ESI Swagger Interface**: https://esi.evetech.net/ui/
- **Postman Collection**: Available for API testing
- **ESI Status**: Check https://status.eveonline.com/ for service status

## Related Documentation

- [System Architecture Documentation](../architecture/README.md)
- [API Rate Limiting and Monitoring](../infrastructure/monitoring/README.md)
- [Developer Onboarding Guidelines](../onboarding/README.md)
