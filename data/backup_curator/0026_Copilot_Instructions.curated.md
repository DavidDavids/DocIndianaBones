<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/Auxilium-Eve.Online/docs/onboarding/Copilot_Instructions.md
PROCESSED: 2026-01-17T16:55:22.812503
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: polaris/implementation (1.00), tools/integration (0.80), business_vision/requirements (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Copilot Instructions

## Overview

This document provides instructions and best practices for using GitHub Copilot effectively within the Auxilium-Eve.Online project development workflow.

## Getting Started with Copilot

### Prerequisites
- GitHub Copilot subscription (individual or organization)
- Visual Studio Code or Visual Studio with Copilot extension
- Familiarity with the project structure and coding standards

### Installation
1. Install the GitHub Copilot extension in your IDE
2. Sign in with your GitHub account
3. Verify Copilot is enabled for the repository

## Project-Specific Context

### Key Technologies
When working with Copilot, provide context about our technology stack:

```csharp
// Auxilium-Eve.Online project using .NET 8, ASP.NET Core, Entity Framework
// This service handles Eve Online ESI API integration
public class EsiService
{
    // Copilot will understand the context better with these comments
}
```

### Domain Knowledge
Help Copilot understand Eve Online concepts:

```csharp
// Eve Online specific entities: Character, Corporation, Alliance, System, Station
// ESI API endpoints follow RESTful patterns with rate limiting
public class CharacterService
{
    // Copilot can now suggest Eve Online-appropriate method names and logic
}
```

## Effective Prompting Strategies

### 1. Descriptive Comments
Write clear, descriptive comments to guide Copilot:

```csharp
// Create a method that fetches character information from ESI API
// Handle rate limiting and cache the response for 5 minutes
// Return null if character doesn't exist, throw exception for other errors
public async Task<Character> GetCharacterAsync(int characterId)
{
    // Copilot will generate appropriate implementation
}
```

### 2. Function Signatures
Start with well-defined function signatures:

```csharp
// Copilot will suggest implementation based on the signature and context
public async Task<List<MarketOrder>> GetMarketOrdersAsync(
    int regionId, 
    int typeId, 
    OrderType orderType = OrderType.All,
    CancellationToken cancellationToken = default)
{
    // Implementation will be suggested here
}
```

### 3. Test-Driven Development
Write tests first to guide implementation:

```csharp
[Test]
public async Task GetCharacterAsync_ValidId_ReturnsCharacter()
{
    // Given
    var characterId = 95465499;
    var expected = new Character { Id = characterId, Name = "Test Character" };
    
    // When
    var result = await _characterService.GetCharacterAsync(characterId);
    
    // Then
    Assert.That(result.Id, Is.EqualTo(characterId));
    // Copilot can now suggest appropriate service implementation
}
```

## Code Quality Guidelines

### 1. Use Meaningful Names
```csharp
// Good - Copilot can understand the intent
public async Task RefreshCharacterSkillsAsync(int characterId)

// Avoid - Unclear intent
public async Task ProcessAsync(int id)
```

### 2. Add Context Comments
```csharp
// ESI returns different status codes for different error conditions
// 404: Character not found, 403: Private character, 420: Rate limited
public async Task<ApiResponse<Character>> FetchCharacterFromEsi(int characterId)
{
    // Copilot will suggest appropriate error handling
}
```

### 3. Leverage Design Patterns
```csharp
// Repository pattern for data access - Copilot understands this pattern
public interface ICharacterRepository
{
    Task<Character> GetByIdAsync(int id);
    Task<Character> CreateAsync(Character character);
    Task UpdateAsync(Character character);
    Task DeleteAsync(int id);
}
```

## Common Use Cases

### 1. API Endpoint Implementation
```csharp
[HttpGet("characters/{characterId}")]
public async Task<ActionResult<CharacterDto>> GetCharacter(int characterId)
{
    // Get character from ESI API with proper error handling
    // Map to DTO and return appropriate HTTP status codes
    // Handle rate limiting and caching
}
```

### 2. Database Queries
```csharp
// Entity Framework query to get characters with their corporation info
// Include related data and apply proper filtering
public async Task<List<Character>> GetCorporationMembersAsync(int corporationId)
{
    // Copilot will suggest appropriate LINQ queries
}
```

### 3. Background Services
```csharp
// Background service to update market data every 5 minutes
// Handle ESI rate limits and error recovery
public class MarketDataUpdateService : BackgroundService
{
    // Copilot will suggest appropriate implementation pattern
}
```

## Best Practices

### 1. Review Generated Code
- Always review Copilot suggestions carefully
- Test thoroughly, especially for Eve Online-specific logic
- Ensure compliance with ESI rate limits and terms of service

### 2. Maintain Consistency
- Use existing project patterns and conventions
- Follow established error handling practices
- Maintain consistent naming conventions

### 3. Security Considerations
```csharp
// When handling sensitive data like access tokens
// Copilot should not log or expose sensitive information
public async Task<string> RefreshAccessToken(string refreshToken)
{
    // Ensure proper token handling without logging sensitive data
}
```

### 4. Performance Optimization
```csharp
// Optimize for Eve Online ESI API characteristics
// Cache frequently accessed data, batch requests when possible
public async Task<List<MarketOrder>> GetBulkMarketDataAsync(
    List<int> typeIds, 
    int regionId)
{
    // Copilot can suggest efficient batching strategies
}
```

## Troubleshooting

### Common Issues

1. **Incorrect Eve Online Logic**
   - Provide more specific comments about Eve Online mechanics
   - Reference ESI documentation in comments

2. **Inappropriate Suggestions**
   - Add context about project constraints
   - Specify performance or security requirements

3. **Generic Implementations**
   - Provide domain-specific examples
   - Reference existing project patterns

### Debugging with Copilot

```csharp
// Debug ESI API response parsing issues
// Log request/response details but avoid sensitive data
// Handle different response formats and error conditions
public void DebugEsiResponse(HttpResponseMessage response)
{
    // Copilot can suggest appropriate debugging code
}
```

## Advanced Techniques

### 1. Custom Instructions
Create project-specific instruction files:

```markdown
<!-- .copilot-instructions.md -->
This is an Eve Online auxiliary application using:
- .NET 8 and ASP.NET Core
- Entity Framework for data access
- ESI API for Eve Online data
- Rate limiting is critical for ESI compliance
- Follow repository pattern for data access
```

### 2. Context Building
```csharp
namespace Auxilium.EveOnline.Core.Services
{
    /// <summary>
    /// Service for interacting with Eve Online ESI API
    /// Handles authentication, rate limiting, and caching
    /// </summary>
    public class EsiService : IEsiService
    {
        // Copilot now has full context about the service purpose
    }
}
```

### 3. Documentation Generation
```csharp
/// <summary>
/// Retrieves market orders for a specific item type in a region
/// </summary>
/// <param name="regionId">Eve Online region ID (e.g., 10000002 for The Forge)</param>
/// <param name="typeId">Item type ID from Eve Online static data</param>
/// <returns>List of active market orders</returns>
public async Task<List<MarketOrder>> GetMarketOrdersAsync(int regionId, int typeId)
{
    // Copilot can generate implementation based on the detailed documentation
}
```

## Integration with Development Workflow

### 1. Code Reviews
- Include Copilot-generated code in normal review process
- Verify Eve Online domain logic accuracy
- Check for proper error handling and rate limiting

### 2. Testing
- Write tests for Copilot-generated code
- Mock ESI API responses for consistent testing
- Validate Eve Online business logic

### 3. Continuous Improvement
- Collect feedback on Copilot effectiveness
- Update instructions based on common issues
- Share effective prompting strategies with team

## Related Documentation

- [Development Setup Guide](README.md)
- [ESI API Integration Guidelines](../api/ESI_integration.md)
- [System Architecture Overview](../architecture/README.md)
- [Testing and Deployment Standards](../deployment/README.md)
