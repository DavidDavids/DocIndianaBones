<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/EveAuxiliumAPI/copilot_instructions.md
PROCESSED: 2026-01-17T04:30:17.082306
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/security (0.60)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Copilot Instructions for EveAuxiliumAPI

This document provides comprehensive guidance for GitHub Copilot and all contributors working on the EveAuxiliumAPI project. These instructions ensure consistent code quality, security practices, and architectural standards.

## 1. .NET 9 Usage Policy

### Target Framework Requirements
- **Always target .NET 9.0**: All project files must specify `<TargetFramework>net9.0</TargetFramework>`
- **Reject .NET 8 regressions**: Never downgrade or reference .NET 8.x in any context
- **Use latest C# features**: Leverage C# 13 features and .NET 9 improvements

### Validation and Compliance
- **Required validation**: Run `./scripts/validate-dotnet-version.sh` before all commits
- **CI/CD integration**: Validation scripts must pass in all pull requests
- **Build verification**: Use `./scripts/test-net9-endpoints.sh` for endpoint testing

### Package Management
- Always use packages compatible with .NET 9.0
- Prefer packages with explicit .NET 9 support
- Document any compatibility constraints in code comments

## 2. Secure Secret and Configuration Management

### Core Security Principles
- **Never commit secrets**: No passwords, API keys, connection strings, or certificates in source code
- **Environment variables only**: All sensitive configuration through environment variables
- **IConfiguration pattern**: Always access configuration via dependency-injected `IConfiguration`
- **Principle of least privilege**: Minimize scope and lifetime of sensitive data access

### Local Development Setup
- **Use .env files**: Create local `.env` files for development (excluded from version control)
- **Reference .env.example**: Use provided template for required environment variables
- **Local secrets**: Store development secrets in `.env` files only
- **Never commit .env**: Ensure `.env` files are in `.gitignore`

```bash
# Copy and customize the example file
cp .env.example .env
# Edit with your actual values (never commit this file)
```

### Production Secret Management
- **Azure Key Vault**: Preferred for production secret storage
- **Managed Identity**: Use Azure Managed Identity where possible
- **Environment variables**: Platform-specific environment variable injection
- **Secret rotation**: Implement automated secret rotation strategies

### Configuration Access Pattern
```csharp
// ✅ Correct: Use IConfiguration dependency injection
public class MyService
{
    private readonly string _connectionString;
    
    public MyService(IConfiguration configuration)
    {
        _connectionString = configuration.GetConnectionString("DefaultConnection") 
            ?? throw new InvalidOperationException("Connection string not configured");
    }
}

// ❌ Incorrect: Hard-coded secrets
private const string ConnectionString = "Server=...;Password=secret123";
```

### Secret Management Hierarchy
1. **Environment Variables** (highest priority)
2. **Azure Key Vault** (production)
3. **Configuration files** (non-sensitive defaults only)
4. **Default values** (for non-sensitive settings)

### Required Environment Variables
- **Azure AD**: `AzureAd__Instance`, `AzureAd__TenantId`, `AzureAd__ClientId`, `AzureAd__Audience`
- **EVE SSO**: `EveSso__ClientId`, `EveSso__ClientSecret`, `EveSso__RedirectUri`
- **Azure Storage**: `AzureTableStorage__ConnectionString`
- **Environment**: `ASPNETCORE_ENVIRONMENT`, `ASPNETCORE_URLS`

## 3. Project and API Development Best Practices

### Dependency Injection
- **Register all services**: Use built-in DI container for all dependencies
- **Interface-based design**: Program against interfaces, not concrete implementations
- **Scoped lifetime**: Use appropriate service lifetimes (Singleton, Scoped, Transient)
- **Configuration binding**: Use strongly-typed configuration classes

```csharp
// ✅ Correct: Interface-based registration
builder.Services.AddScoped<IUserService, UserService>();
builder.Services.Configure<AzureAdOptions>(builder.Configuration.GetSection("AzureAd"));

// ❌ Incorrect: Direct instantiation
var userService = new UserService(connectionString);
```

### Authentication and Authorization
- **Azure AD JWT**: Use Microsoft.Identity.Web for JWT token validation
- **Authorize attributes**: Apply `[Authorize]` attributes appropriately
- **Claims-based**: Implement claims-based authorization patterns
- **Scoped permissions**: Use minimal required permissions for each endpoint

### RESTful API Design
- **HTTP verbs**: Use appropriate HTTP methods (GET, POST, PUT, DELETE, PATCH)
- **Resource naming**: Use plural nouns for resource endpoints (`/api/users`, not `/api/user`)
- **Status codes**: Return appropriate HTTP status codes
- **Consistent responses**: Use standardized response formats

```csharp
// ✅ Correct: RESTful endpoint design
[HttpGet("/api/users/{id}")]
[ProducesResponseType(typeof(UserResponse), StatusCodes.Status200OK)]
[ProducesResponseType(StatusCodes.Status404NotFound)]
public async Task<ActionResult<UserResponse>> GetUser(int id)
```

### Documentation Requirements
- **XML doc comments**: All public classes, methods, and properties must have XML documentation
- **Swagger integration**: Leverage Swashbuckle for API documentation
- **Parameter documentation**: Document all parameters, return values, and exceptions
- **Usage examples**: Provide code examples in complex scenarios

### Testing Strategy
- **Endpoint testing**: Use `./scripts/test-net9-endpoints.sh` for API validation
- **Health checks**: Implement comprehensive health check endpoints
- **Integration tests**: Test full request/response cycles
- **Unit tests**: Test business logic in isolation

### DAPR Compatibility
- **Optional integration**: Support both DAPR and non-DAPR deployment modes
- **State management**: Use DAPR state store for caching when available
- **Service invocation**: Implement DAPR service-to-service communication patterns
- **Environment detection**: Use `USE_DAPR` environment variable for conditional features

## 4. C# Coding Standards

### Naming Conventions
- **PascalCase**: Public classes, methods, properties, constants
- **camelCase**: Private fields, parameters, local variables
- **Interface prefix**: Use 'I' prefix for interfaces (`IUserService`)
- **Async suffix**: Add 'Async' suffix to async methods (`GetUserAsync`)

```csharp
// ✅ Correct naming conventions
public class UserService : IUserService
{
    private readonly HttpClient _httpClient;
    
    public async Task<User> GetUserAsync(int userId)
    {
        var response = await _httpClient.GetAsync($"/users/{userId}");
        // ...
    }
}
```

### Code Quality Standards
- **Const and readonly**: Use `const` for compile-time constants, `readonly` for runtime constants
- **Expression-bodied members**: Use expression-bodied syntax for simple members
- **Nullable reference types**: Enable nullable reference types in all projects
- **Exception handling**: Use specific exception types and meaningful messages

```csharp
// ✅ Correct: Expression-bodied property
public string FullName => $"{FirstName} {LastName}";

// ✅ Correct: Nullable reference types
public string? OptionalProperty { get; set; }

// ✅ Correct: Specific exception handling
catch (HttpRequestException ex) when (ex.Message.Contains("404"))
{
    throw new UserNotFoundException($"User {userId} not found", ex);
}
```

### Logging and Monitoring
- **Structured logging**: Use Microsoft.Extensions.Logging with structured data
- **Log levels**: Use appropriate log levels (Debug, Information, Warning, Error, Critical)
- **Sensitive data**: Never log passwords, tokens, or personal information
- **Performance logging**: Log operation durations for monitoring

```csharp
// ✅ Correct: Structured logging
_logger.LogInformation("User {UserId} retrieved successfully in {Duration}ms", userId, duration);

// ❌ Incorrect: Logging sensitive data
_logger.LogDebug("User password: {Password}", password);
```

### Security Practices
- **Exception filters**: Use exception filters to prevent sensitive data exposure
- **Input validation**: Validate all inputs and sanitize user data
- **Authorization checks**: Verify permissions before data access
- **Secure defaults**: Use secure configuration defaults

## 5. Pull Request & Contribution Guidelines

### Pre-submission Requirements
- **Validation scripts**: All PRs must pass `.NET 9` validation scripts
- **Build verification**: Code must build successfully on .NET 9
- **Documentation updates**: Update relevant documentation for new features
- **Code review**: All code must be reviewed by at least one team member

### Validation Checklist
- [ ] Run `./scripts/validate-dotnet-version.sh` and ensure no .NET 8 regressions
- [ ] Run `./scripts/test-net9-endpoints.sh` and verify all endpoints work
- [ ] Execute `dotnet build` and confirm successful compilation
- [ ] Verify no secrets are committed (check with `git diff --cached`)
- [ ] Update XML documentation for new public APIs
- [ ] Test both DAPR and non-DAPR modes if applicable

### Code Review Standards
- **Security focus**: Review for potential security vulnerabilities
- **Performance**: Consider performance implications of changes
- **Maintainability**: Ensure code is readable and maintainable
- **Standards compliance**: Verify adherence to coding standards

### Feature Requirements
- **Standard compliance**: All features must comply with documented standards
- **Error handling**: Implement proper error handling and logging
- **Configuration**: Use environment variables for all configurable values
- **Testing**: Include appropriate test coverage

## 6. References and Documentation

### Official Microsoft Documentation
- **[.NET 9 Documentation](https://docs.microsoft.com/en-us/dotnet/core/whats-new/dotnet-9)**: Latest .NET 9 features and APIs
- **[C# 13 Language Reference](https://docs.microsoft.com/en-us/dotnet/csharp/)**: C# language features and syntax
- **[ASP.NET Core 9.0](https://docs.microsoft.com/en-us/aspnet/core/)**: Web API development patterns
- **[Microsoft.Identity.Web](https://docs.microsoft.com/en-us/azure/active-directory/develop/microsoft-identity-web)**: Azure AD authentication

### Architecture and Design
- **[REST API Guidelines](https://github.com/Microsoft/api-guidelines)**: Microsoft REST API design guidelines
- **[Dependency Injection](https://docs.microsoft.com/en-us/dotnet/core/extensions/dependency-injection)**: .NET dependency injection patterns
- **[Configuration](https://docs.microsoft.com/en-us/dotnet/core/extensions/configuration)**: Configuration providers and patterns
- **[Logging](https://docs.microsoft.com/en-us/dotnet/core/extensions/logging)**: Structured logging best practices

### Security Resources
- **[Azure Key Vault](https://docs.microsoft.com/en-us/azure/key-vault/)**: Secret management in Azure
- **[Managed Identity](https://docs.microsoft.com/en-us/azure/active-directory/managed-identities-azure-resources/)**: Azure Managed Identity documentation
- **[Security Best Practices](https://docs.microsoft.com/en-us/aspnet/core/security/)**: ASP.NET Core security guidelines

### DAPR Documentation
- **[DAPR Official Docs](https://docs.dapr.io/)**: Complete DAPR documentation
- **[DAPR .NET SDK](https://docs.dapr.io/developing-applications/sdks/dotnet/)**: .NET-specific DAPR integration
- **[State Management](https://docs.dapr.io/developing-applications/building-blocks/state-management/)**: DAPR state store patterns
- **[Service Invocation](https://docs.dapr.io/developing-applications/building-blocks/service-invocation/)**: Service-to-service communication

---

**Remember**: These guidelines ensure code quality, security, and maintainability. When in doubt, prioritize security and follow established patterns in the existing codebase.
