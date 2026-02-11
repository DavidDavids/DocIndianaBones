<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/EveAuxiliumAPI/README.md
PROCESSED: 2026-01-17T16:55:22.976135
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.60), security/architecture (0.40)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# EveAuxiliumAPI

A comprehensive .NET 9.0 Web API for EVE Online ESI (EVE Swagger Interface) integration, designed to support the Eve Auxilium application ecosystem. This API provides structured access to EVE Online's extensive player and universe data through a clean, well-documented interface.

## Project Overview

EveAuxiliumAPI serves as a bridge between EVE Online's ESI API and client applications, offering:

- **Comprehensive ESI Model Coverage**: Well-documented C# models for characters, corporations, alliances, structures, solar systems, assets, and more
- **Type-Safe Data Access**: Strongly-typed models with extensive XML documentation explaining ESI endpoint relationships
- **Extensible Architecture**: Designed to accommodate future ESI services, clients, and controllers
- **Developer-Friendly**: Clean code structure with comprehensive documentation for easy contribution

## Quick Start Guide

### Prerequisites

- **.NET 9.0 SDK** or later ([Download here](https://dotnet.microsoft.com/download/dotnet/9.0))
- **Visual Studio 2022** or **Visual Studio Code** (recommended)
- **Git** for version control

### Setup and Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/DavidDavids/EveAuxiliumAPI.git
   cd EveAuxiliumAPI
   ```

2. **Restore dependencies**:
   ```bash
   dotnet restore
   ```

3. **Build the project**:
   ```bash
   dotnet build
   ```

4. **Run the application**:
   ```bash
   dotnet run
   ```
   
   The API will be available at:
   - HTTP: `http://localhost:5129`
   - HTTPS: `https://localhost:7058`

### DAPR Integration (Optional)

The API supports DAPR (Distributed Application Runtime) for distributed state management and microservices patterns:

1. **Install DAPR CLI**:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/dapr/cli/master/install/install.sh | /bin/bash
   ```

2. **Start with DAPR**:
   ```bash
   ./scripts/dapr/start-with-dapr.sh
   ```

3. **Access the application**:
   - Application: `http://localhost:5129`
   - DAPR sidecar: `http://localhost:3500`

For more details, see the [DAPR Integration Guide](docs/DAPR_INTEGRATION.md).

### Basic Testing

The project includes comprehensive validation and testing tools to ensure .NET 9 compatibility and functionality.

```bash
# Verify .NET 9 compliance (prevents .NET 8 regressions)
./scripts/validate-dotnet-version.sh

# Verify the build
dotnet build

# Run comprehensive endpoint tests (automatically starts/stops app)
./scripts/test-net9-endpoints.sh

# Run the application manually (Ctrl+C to stop)
dotnet run
```

The validation scripts ensure:
- ✅ All references target .NET 9 (no .NET 8 regressions)
- ✅ Application builds successfully on .NET 9
- ✅ All endpoints respond correctly
- ✅ Swagger UI is accessible
- ✅ Service dependency injection works properly

### Continuous Integration

The project includes automated .NET 9 validation via GitHub Actions:
- **Automatic validation** on all pull requests and pushes to main/develop
- **Prevents .NET 8 regressions** through automated script execution
- **Validates application functionality** by testing all endpoints
- **Ensures build compatibility** across different environments

See `.github/workflows/validate-dotnet.yml` for the complete CI configuration.

## Microsoft Entra ID External Authentication Setup

The EVE Auxilium API uses Microsoft Entra ID external for API authentication via JWT Bearer tokens. This approach provides secure, token-based authentication suitable for API clients without requiring interactive user flows.

### Prerequisites

- An Azure subscription ([get a free account](https://azure.microsoft.com/free/))
- Basic knowledge of Microsoft Entra ID concepts
- Understanding of JWT Bearer token authentication

### Microsoft Entra ID Tenant Setup

Follow these comprehensive steps to configure Microsoft Entra ID for both development and production environments.

#### 1. Access your Entra ID Tenant
- Go to the [Azure portal](https://portal.azure.com)
- Navigate to "Microsoft Entra ID" (formerly Azure Active Directory)
- Use an existing tenant or create a new one

#### 2. Register the Application
- In your Entra ID tenant, go to "App registrations"
- Click "New registration"
- **Name**: Use environment-specific naming:
  - Development: `EveAuxiliumAPI-Dev`
  - Production: `EveAuxiliumAPI-Prod`
- **Supported account types**: Choose based on your requirements:
  - **Single tenant** (recommended): "Accounts in this organizational directory only"
  - **Multi-tenant**: "Accounts in any organizational directory" (for broader access)
- **Redirect URI**: Leave blank (not needed for API authentication)
- Click "Register"

#### 3. Generate Client Secret (Required for Client Credentials Flow)
- In your app registration, go to "Certificates & secrets"
- Click "New client secret"
- **Description**: Use descriptive names:
  - `EveAuxiliumAPI-Dev-Secret`
  - `EveAuxiliumAPI-Prod-Secret`
- **Expires**: Choose appropriate expiration:
  - **Development**: 6 months or 12 months
  - **Production**: 12 months or 24 months (plan for rotation)
- Click "Add"
- **⚠️ IMPORTANT**: Copy the secret value immediately - it won't be shown again
- Store the secret securely (Azure Key Vault, password manager, etc.)

#### 4. Configure Application for API Access
- Go to "Expose an API"
- Click "Set" next to Application ID URI
  - **Default format**: `api://{your-client-id}`
  - **Custom format** (optional): `api://eveauxiliumapi-dev` or `api://eveauxiliumapi-prod`
- Click "Save"

#### 5. Add API Scopes (Optional but Recommended)
- In "Expose an API", click "Add a scope"
- **Scope name**: `access_as_user` or `api.read`
- **Who can consent**: "Admins only" (recommended for production)
- **Admin consent display name**: "Access EVE Auxilium API"
- **Admin consent description**: "Allows the application to access the EVE Auxilium API on behalf of the user"
- **State**: Enabled
- Click "Add scope"

#### 6. Configure API Permissions (If Using Microsoft Graph)
- In your app registration, go to "API permissions"
- Click "Add a permission"
- Select "Microsoft Graph" if you need to access user profile information
- Choose "Application permissions" for service-to-service scenarios
- Common permissions:
  - `User.Read.All` (to read user profiles)
  - `Directory.Read.All` (to read directory information)
- Click "Add permissions"
- **Grant admin consent** by clicking "Grant admin consent for [tenant]"

#### 7. Record Essential Information
From the app registration "Overview" page, note these values:
- **Application (client) ID**: Used as `AzureAd__ClientId`
- **Directory (tenant) ID**: Used as `AzureAd__TenantId`
- **Client secret**: The value you generated in step 3
- **Application ID URI**: Used for token audience validation

#### 8. Environment-Specific Considerations

**Development Environment**:
- Use shorter secret expiration periods for security
- Enable detailed logging for troubleshooting
- Consider using more permissive CORS settings
- Use `.env` files for local configuration

**Production Environment**:
- Implement secret rotation strategy
- Use Azure Key Vault for secret storage
- Enable Conditional Access policies
- Configure application monitoring
- Implement proper CORS policies
- Use managed identity where possible

### Local Configuration

#### Environment Variables Setup

The application automatically loads configuration from environment variables and `.env` files. All secrets are loaded from environment variables for better security, with `.env` files providing convenient local development support.

1. **Create local environment file**:
   ```bash
   # Copy the example file (if it exists) or create a new one
   cp .env.example .env
   # OR create a new .env file
   touch .env
   ```

2. **Update .env file** with your actual Microsoft Entra ID values:
   ```bash
   # Microsoft Entra ID Configuration
   AzureAd__Instance=https://login.microsoftonline.com/
   AzureAd__Domain=yourtenant.onmicrosoft.com
   AzureAd__TenantId=your-actual-tenant-id
   AzureAd__ClientId=your-actual-client-id
   AzureAd__Audience=your-actual-client-id
   
   # Development Environment
   ASPNETCORE_ENVIRONMENT=Development
   ```

3. **Replace placeholders** with your actual values:
   - `yourtenant`: Your Entra ID tenant name (e.g., `contoso`)
   - `your-actual-tenant-id`: Your Entra ID tenant ID (Directory ID)
   - `your-actual-client-id`: Application (client) ID from app registration
   - The `Audience` typically matches the `ClientId` for single-tenant scenarios

#### Alternative: Environment Variables

You can also set environment variables directly instead of using a .env file:

**Windows (PowerShell):**
```powershell
$env:AzureAd__Instance="https://login.microsoftonline.com/"
$env:AzureAd__Domain="yourtenant.onmicrosoft.com"
$env:AzureAd__TenantId="your-actual-tenant-id"
$env:AzureAd__ClientId="your-actual-client-id"
$env:AzureAd__Audience="your-actual-client-id"
```

**Linux/macOS:**
```bash
export AzureAd__Instance="https://login.microsoftonline.com/"
export AzureAd__Domain="yourtenant.onmicrosoft.com"
export AzureAd__TenantId="your-actual-tenant-id"
export AzureAd__ClientId="your-actual-client-id"
export AzureAd__Audience="your-actual-client-id"
```

#### VSCode Development

The project includes VSCode configuration files for easier development:
- `.vscode/launch.json`: Debug configurations that automatically load environment variables
- `.vscode/tasks.json`: Build, run, and watch tasks
- `.vscode/settings.json`: Recommended VSCode settings

To debug in VSCode:
1. Open the project in VSCode
2. Ensure your `.env` file is configured
3. Press F5 or use "Launch EveAuxiliumAPI" configuration

### Testing Authentication

1. **Start the application**:
   ```bash
   dotnet run
   ```

2. **Test authentication endpoints**:
   - **Status check**: `GET https://localhost:7058/api/auth/status`
   - **Authentication test harness** (requires JWT): `GET https://localhost:7058/api/auth/test-harness`
   - **Token validation** (requires JWT): `GET https://localhost:7058/api/auth/validate-token`
   - **User profile** (requires JWT): `GET https://localhost:7058/api/auth/profile`
   - **Protected endpoint**: `GET https://localhost:7058/api/userdata/characters`
   - **Public endpoint**: `GET https://localhost:7058/api/userdata/public-info`

### Using Swagger UI for Authentication Testing

The API includes an integrated Swagger UI that provides an interactive interface for testing authentication and API endpoints.

#### Accessing Swagger UI

1. **Start the application** in Development mode:
   ```bash
   dotnet run
   ```

2. **Open Swagger UI** in your browser:
   ```
   https://localhost:7058
   ```
   
   The Swagger UI will display all available endpoints with detailed documentation.

#### Testing Authentication with Swagger UI

1. **Obtain a JWT Token** using one of these methods:

   **Option A: Using curl (Client Credentials Flow)**
   ```bash
   curl -X POST https://login.microsoftonline.com/{your-tenant-id}/oauth2/v2.0/token \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "client_id={your-client-id}" \
     -d "client_secret={your-client-secret}" \
     -d "scope=api://{your-client-id}/.default" \
     -d "grant_type=client_credentials"
   ```

   **Option B: Using PowerShell**
   ```powershell
   $body = @{
       client_id = "{your-client-id}"
       client_secret = "{your-client-secret}"
       scope = "api://{your-client-id}/.default"
       grant_type = "client_credentials"
   }
   $response = Invoke-RestMethod -Uri "https://login.microsoftonline.com/{your-tenant-id}/oauth2/v2.0/token" -Method POST -Body $body
   $token = $response.access_token
   ```

2. **Authenticate in Swagger UI**:
   - Click the **"Authorize"** button (🔒) at the top of the Swagger UI
   - In the "Bearer" section, enter: `Bearer {your-access-token}`
   - Click **"Authorize"** to save the token
   - Click **"Close"** to return to the API documentation

3. **Test the Authentication Test Harness**:
   - Find the `GET /api/auth/test-harness` endpoint
   - Click **"Try it out"**
   - Click **"Execute"**
   - Verify you receive a 200 response with comprehensive authentication information

4. **Test Other Protected Endpoints**:
   - Try any endpoint marked with a 🔒 icon
   - These endpoints will use your Bearer token automatically
   - Verify successful authentication and data retrieval

#### Swagger UI Features for Authentication Testing

- **🔒 Lock Icons**: Indicate endpoints that require authentication
- **Authorization Button**: Global authentication setup for all requests
- **Response Codes**: 
  - `200`: Successful authentication and request
  - `401`: Authentication failed (invalid/missing token)
- **Interactive Testing**: Execute real API calls with your authentication token
- **Request/Response Examples**: See exactly what data is sent and received
- **Token Persistence**: Your Bearer token persists across browser sessions during development

#### Troubleshooting Swagger UI Authentication

- **401 Unauthorized**: Check that your token is valid and properly formatted as `Bearer {token}`
- **Token Expired**: Obtain a fresh token (typically valid for 1 hour)
- **CORS Issues**: Ensure you're accessing the API from the correct origin
- **HTTPS Required**: The API requires HTTPS in production environments

### Authentication Flows and Use Cases

The EVE Auxilium API supports multiple Microsoft Entra ID authentication flows. Choose the appropriate flow based on your use case:

#### 1. Client Credentials Flow (Recommended for API-to-API)

**Use Case**: Service-to-service authentication, background services, daemon applications

**When to Use**:
- Your application runs without user interaction
- You need to access the API from a server or background service
- You're building automation or monitoring tools

**Token Request Example**:
```bash
curl -X POST https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id={client-id}" \
  -d "client_secret={client-secret}" \
  -d "scope=api://{client-id}/.default" \
  -d "grant_type=client_credentials"
```

**PowerShell Example**:
```powershell
$body = @{
    client_id = "{client-id}"
    client_secret = "{client-secret}" 
    scope = "api://{client-id}/.default"
    grant_type = "client_credentials"
}
$response = Invoke-RestMethod -Uri "https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token" -Method POST -Body $body
$token = $response.access_token


<!-- BLOCK_SEPARATOR -->

# 1. Client Credentials Flow (Recommended for API-to-API)

> **TAGS**: security/implementation (1.00), operations/deployment (0.70), logic_flows/testing (0.30)

> **TYPE**: detail

```

#### 2. Authorization Code Flow (For User Authentication)

**Use Case**: Web applications where users sign in interactively

**When to Use**:
- Your application needs to act on behalf of a signed-in user
- You're building a web application with user authentication
- You need access to user-specific data

**Implementation Steps**:
1. **Authorization Request** - Redirect user to Microsoft login:
   ```
   https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/authorize?
     client_id={client-id}&
     response_type=code&
     redirect_uri={redirect-uri}&
     scope=api://{client-id}/access_as_user&
     state={state-value}
   ```

2. **Token Exchange** - Exchange authorization code for token:
   ```bash
   curl -X POST https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "client_id={client-id}" \
     -d "client_secret={client-secret}" \
     -d "code={authorization-code}" \
     -d "redirect_uri={redirect-uri}" \
     -d "grant_type=authorization_code"
   ```

#### 3. On-Behalf-Of Flow (For Middle-Tier Scenarios)

**Use Case**: When your API needs to call another API on behalf of a user

**When to Use**:
- Your API is a middle-tier service
- You need to maintain user context across multiple APIs
- Building microservices that need to chain authentication

**Token Exchange Example**:
```bash
curl -X POST https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id={client-id}" \
  -d "client_secret={client-secret}" \
  -d "assertion={user-token}" \
  -d "scope=api://{downstream-api}/.default" \
  -d "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer" \
  -d "requested_token_use=on_behalf_of"
```

#### 4. Device Code Flow (For Devices without Browsers)

**Use Case**: IoT devices, CLI tools, or applications without web browser access

**When to Use**:
- Building command-line tools
- IoT devices or embedded systems
- Applications running on devices without browsers

**Implementation Overview**:
1. Request device code
2. Display user code and verification URL
3. Poll for authentication completion
4. Receive access token

#### Flow Selection Guide

| Scenario | Recommended Flow | User Interaction | Token Lifetime |
|----------|------------------|------------------|----------------|
| Automated scripts/services | Client Credentials | None | 1 hour |
| Web applications | Authorization Code | Interactive login | 1 hour + refresh |
| Mobile applications | Authorization Code + PKCE | Interactive login | 1 hour + refresh |
| CLI tools | Device Code | Out-of-band login | 1 hour + refresh |
| API chaining | On-Behalf-Of | Inherited from user | 1 hour |

#### Token Scopes and Permissions

**Scope Configuration**:
- **Default scope**: `api://{client-id}/.default` (grants all configured permissions)
- **Custom scopes**: `api://{client-id}/scope-name` (grants specific permissions)
- **Microsoft Graph**: `https://graph.microsoft.com/.default` (for Graph API access)

**Permission Types**:
- **Application permissions**: Used with client credentials flow
- **Delegated permissions**: Used with user authentication flows

#### Security Considerations by Flow

**Client Credentials Flow**:
- ✅ No user credentials exposed
- ✅ Suitable for server-to-server communication
- ⚠️ Requires secure client secret storage
- ⚠️ Application-level permissions only

**Authorization Code Flow**:
- ✅ User credentials never exposed to application
- ✅ Supports refresh tokens for long-term access
- ⚠️ Requires secure redirect URI handling
- ⚠️ Vulnerable to authorization code interception (use PKCE)

**On-Behalf-Of Flow**:
- ✅ Maintains user context across services
- ✅ Supports delegated permissions
- ⚠️ Requires proper token validation
- ⚠️ Complex implementation and debugging

### API Authentication Features

The integration supports standard Microsoft Entra ID features:

- ✅ **JWT Bearer Token Validation**: Secure API access with tokens
- ✅ **Multi-Tenant Support**: Configure for single or multi-tenant scenarios
- ✅ **Role-Based Access**: Use Azure AD roles and groups for authorization
- ✅ **Scoped Access**: Define custom scopes for fine-grained permissions
- ✅ **Token Introspection**: Validate and inspect JWT claims
- ✅ **Service-to-Service Auth**: Client credentials flow for automated scenarios

### Production Configuration

Production deployments require enhanced security, monitoring, and scalability considerations beyond development environments.

#### Environment Variables Configuration

**Required Production Variables**:
```bash
# Microsoft Entra ID Configuration
AzureAd__Instance=https://login.microsoftonline.com/
AzureAd__Domain=yourprodtenant.onmicrosoft.com
AzureAd__TenantId=production-tenant-id
AzureAd__ClientId=production-client-id
AzureAd__Audience=production-client-id

# Application Configuration
ASPNETCORE_ENVIRONMENT=Production
ASPNETCORE_URLS=https://+:443;http://+:80
```

#### Secret Management Strategies

**1. Azure Key Vault Integration (Recommended)**
```csharp
// In Program.cs - Add Key Vault configuration
if (builder.Environment.IsProduction())
{
    var keyVaultUrl = builder.Configuration["KeyVaultUrl"];
    if (!string.IsNullOrEmpty(keyVaultUrl))
    {
        builder.Configuration.AddAzureKeyVault(
            new Uri(keyVaultUrl),
            new DefaultAzureCredential());
    }
}
```

**2. GitHub Secrets for CI/CD**
Configure these secrets in your GitHub repository:
- `AZURE_AD_INSTANCE`
- `AZURE_AD_DOMAIN` 
- `AZURE_AD_TENANT_ID`
- `AZURE_AD_CLIENT_ID`
- `AZURE_AD_CLIENT_SECRET` (if using client credentials)
- `AZURE_AD_AUDIENCE`

**3. Container Environment Variables**
For Docker/Kubernetes deployments:
```yaml
# docker-compose.yml
environment:
  - AzureAd__TenantId=${AZURE_AD_TENANT_ID}
  - AzureAd__ClientId=${AZURE_AD_CLIENT_ID}
  - AzureAd__Audience=${AZURE_AD_AUDIENCE}
```

#### Security Hardening

**Application Registration Security**:
- Use separate app registrations for production and development
- Implement certificate-based authentication where possible
- Enable Conditional Access policies
- Configure API permissions with principle of least privilege
- Set up application monitoring and alerting

**Network Security**:
```csharp
// Enhanced CORS policy for production
builder.Services.AddCors(options =>
{
    options.AddPolicy("ProductionPolicy", policy =>
    {
        policy.WithOrigins("https://yourdomain.com", "https://yourapp.azurewebsites.net")
              .AllowedHeaders("Authorization", "Content-Type")
              .AllowedMethods("GET", "POST")
              .AllowCredentials();
    });
});
```

**HTTPS Enforcement**:
```csharp
// In Program.cs
if (app.Environment.IsProduction())
{
    app.UseHsts();
    app.UseHttpsRedirection();
}
```

#### Certificate-Based Authentication (Enhanced Security)

**1. Generate Certificate**:
```bash
# Create self-signed certificate for development/testing
openssl req -x509 -newkey rsa:2048 -keyout private.key -out certificate.crt -days 365 -nodes

# For production, use certificates from trusted CA
```

**2. Upload Certificate to Azure**:
- Go to app registration → "Certificates & secrets"
- Click "Upload certificate"
- Upload the .crt file
- Note the certificate thumbprint

**3. Configure Application**:
```csharp
// Certificate-based authentication
services.AddAuthentication()
    .AddMicrosoftIdentityWebApi(options =>
    {
        Configuration.GetSection("AzureAd").Bind(options);
        options.ClientCertificates = new[]
        {
            new ClientCertificateCredential(
                options.TenantId,
                options.ClientId,
                certificate)
        };
    }, options =>
    {
        Configuration.GetSection("AzureAd").Bind(options);
    });
```

#### Monitoring and Logging

**Application Insights Integration**:
```csharp
// Add Application Insights
builder.Services.AddApplicationInsightsTelemetry(options =>
{
    options.ConnectionString = builder.Configuration["ApplicationInsights:ConnectionString"];
});
```

**Authentication Event Logging**:
```csharp
// Enhanced logging for authentication events
builder.Services.Configure<MicrosoftIdentityOptions>(options =>
{
    options.Events.OnAuthenticationFailed = context =>
    {
        // Log authentication failures
        var logger = context.HttpContext.RequestServices
            .GetRequiredService<ILogger<Program>>();
        logger.LogWarning("Authentication failed: {Error}", context.Exception?.Message);
        return Task.CompletedTask;
    };
});
```

#### Performance and Scalability

**Token Caching**:
```csharp
// Configure distributed token cache
builder.Services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = builder.Configuration.GetConnectionString("Redis");
});

builder.Services.AddAuthentication()
    .AddMicrosoftIdentityWebApi(builder.Configuration.GetSection("AzureAd"))
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();
```

**Rate Limiting**:
```csharp
// Add rate limiting middleware
builder.Services.AddRateLimiter(options =>
{
    options.AddFixedWindowLimiter("AuthPolicy", limiterOptions =>
    {
        limiterOptions.PermitLimit = 100;
        limiterOptions.Window = TimeSpan.FromMinutes(1);
    });
});
```

#### Health Checks

**Authentication Health Check**:
```csharp
// Custom health check for authentication
builder.Services.AddHealthChecks()
    .AddCheck<AuthenticationHealthCheck>("auth")
    .AddCheck("entra-id", () =>
    {
        // Verify connection to Microsoft Entra ID
        return HealthCheckResult.Healthy();
    });
```

#### Deployment Considerations

**Azure App Service**:
- Use managed identity for Azure resource access
- Configure custom domains with SSL certificates
- Enable Always On for production workloads
- Set up deployment slots for zero-downtime deployments

**Azure Container Instances/Kubernetes**:
- Use Azure Container Registry for image storage
- Implement proper resource limits and requests
- Configure horizontal pod autoscaling
- Use Azure AD Pod Identity for authentication

**Azure Functions** (if applicable):
- Use consumption plan for cost optimization
- Configure function app settings for authentication
- Implement proper retry policies
- Monitor function execution and performance

#### Security Checklist for Production

- [ ] Separate app registrations for each environment
- [ ] Client secrets stored in Azure Key Vault or secure secret management
- [ ] Certificate-based authentication configured (where applicable)
- [ ] Conditional Access policies enabled
- [ ] API permissions follow principle of least privilege
- [ ] CORS policies configured for specific origins only
- [ ] HTTPS enforced with valid SSL certificates
- [ ] Application monitoring and alerting configured
- [ ] Rate limiting implemented
- [ ] Health checks configured
- [ ] Backup and disaster recovery plans in place
- [ ] Security scanning integrated into CI/CD pipeline

### Troubleshooting

#### Common Authentication Issues

**❌ 401 Unauthorized - "The audience is invalid"**
- **Cause**: Token audience doesn't match the configured audience
- **Solution**: Ensure `AzureAd__Audience` matches your Application ID URI or Client ID
- **Check**: Verify the `aud` claim in your JWT token matches the expected audience

**❌ 401 Unauthorized - "The token is expired"**
- **Cause**: JWT token has exceeded its lifetime (typically 1 hour)
- **Solution**: Obtain a fresh token using the same authentication flow
- **Prevention**: Implement token refresh logic in your application

**❌ 401 Unauthorized - "The signature is invalid"**
- **Cause**: Token signature validation failed
- **Solutions**:
  - Verify tenant ID is correct in token endpoint URL
  - Ensure system clocks are synchronized (NTP)
  - Check that the token was issued by the correct tenant

**❌ 401 Unauthorized - "Bearer token not found"**
- **Cause**: Authorization header missing or malformed
- **Solution**: Ensure header format: `Authorization: Bearer {your-jwt-token}`
- **Check**: Token should not include quotation marks or extra spaces

**❌ 403 Forbidden - "Insufficient privileges"**
- **Cause**: Token doesn't contain required scopes or roles
- **Solutions**:
  - Verify API permissions are granted in Azure portal
  - Ensure admin consent has been provided
  - Check token scopes match API requirements

#### Configuration Issues

**❌ "Authority not found" or "Metadata retrieval failed"**
- **Cause**: Incorrect tenant ID or authority URL
- **Solutions**:
  - Verify `AzureAd__TenantId` is the correct Directory (tenant) ID
  - Ensure `AzureAd__Instance` is `https://login.microsoftonline.com/`
  - Check network connectivity to Microsoft endpoints

**❌ "Client authentication failed"**
- **Cause**: Invalid client ID or client secret
- **Solutions**:
  - Verify `client_id` matches the Application (client) ID
  - Ensure `client_secret` is current and not expired
  - Check for typos in configuration values

**❌ HTTPS/TLS Issues**
- **Cause**: Microsoft Entra ID requires HTTPS for production
- **Solutions**:
  - Use HTTPS endpoints in production
  - Configure valid SSL certificates
  - Enable HTTPS redirection in the application

#### Development Environment Issues

**❌ "Cross-origin request blocked" (CORS)**
- **Cause**: Browser security policy blocking API calls
- **Solutions**:
  - Configure CORS policies in the API
  - Use proper origins in CORS configuration
  - For development, consider allowing localhost origins

**❌ Environment variables not loading**
- **Cause**: `.env` file issues or environment variable precedence
- **Solutions**:
  - Verify `.env` file exists and has correct format
  - Check file encoding (should be UTF-8)
  - Ensure environment variables don't have quotes unless needed
  - Remember: System environment variables override `.env` file values

#### Token Validation Issues

**❌ "Invalid issuer"**
- **Cause**: Token issuer doesn't match expected tenant
- **Solution**: Verify the token was issued by the correct Microsoft Entra ID tenant
- **Check**: `iss` claim in JWT should be `https://login.microsoftonline.com/{tenant-id}/v2.0`

**❌ "Invalid audience"**
- **Cause**: Token wasn't issued for this API
- **Solution**: Ensure token request includes correct scope or audience
- **For client credentials**: Use `scope=api://{client-id}/.default`

#### Best Practices for Production

**🔒 Security Best Practices**:
- **Secret Rotation**: Implement regular client secret rotation (every 6-12 months)
- **Principle of Least Privilege**: Grant only necessary API permissions
- **Monitoring**: Enable authentication failure monitoring and alerting
- **Conditional Access**: Use Entra ID Conditional Access policies for additional security
- **Certificate Authentication**: Consider using certificates instead of secrets for higher security

**⚡ Performance Best Practices**:
- **Token Caching**: Cache valid tokens to reduce authentication calls
- **Connection Pooling**: Use HttpClient properly to avoid socket exhaustion
- **Rate Limiting**: Implement rate limiting to stay within Entra ID limits
- **Retry Logic**: Implement exponential backoff for transient failures

**🔧 Operational Best Practices**:
- **Health Checks**: Implement authentication health checks
- **Logging**: Log authentication events for audit and troubleshooting
- **Documentation**: Keep authentication flows and configurations documented
- **Testing**: Regularly test authentication flows in all environments



<!-- BLOCK_SEPARATOR -->

# Debugging Tools

> **TAGS**: memory/documentation (1.00), operations/implementation (0.80), security/governance (0.20)

> **TYPE**: ambiguous

#### Debugging Tools

**JWT Token Inspection**:
- Use [jwt.ms](https://jwt.ms) to decode and inspect JWT tokens
- Verify claims: `iss`, `aud`, `exp`, `iat`, `sub`
- Check token structure and signature

**Network Debugging**:
- Use Fiddler or browser developer tools to inspect HTTP requests
- Verify authorization headers are being sent correctly
- Check for any proxy or firewall issues

**Azure Portal Monitoring**:
- Monitor sign-in logs in Azure AD
- Check application registrations for any issues
- Review audit logs for configuration changes

#### Getting Help

If you encounter issues not covered here:
1. Check Azure service health status
2. Review Microsoft Entra ID documentation
3. Search Microsoft Q&A forums
4. Contact Azure support for tenant-specific issues


## Security and Configuration Management

### Environment Variable Approach

This project implements secure configuration management by:

1. **No Secrets in Code**: All sensitive values are loaded from environment variables
2. **Local Development**: Use `.env` files (excluded from version control)
3. **Production**: Use platform-specific environment variables or secret management services
4. **CI/CD**: Use GitHub Secrets for automated deployments

### Security Benefits

- ✅ **No secrets committed to version control**
- ✅ **Environment-specific configuration**
- ✅ **Easy rotation of secrets without code changes**
- ✅ **Compliance with security best practices**
- ✅ **Simplified deployment across environments**

### Secret Management Hierarchy

1. **Environment Variables** (highest priority)
2. **Configuration files** (appsettings.json) - non-sensitive defaults only
3. **Default values** - for non-sensitive settings

## Models/Esi Directory Structure

The heart of this project lies in the `Models/Esi/` directory, which contains comprehensive C# models representing EVE Online's game entities and ESI API responses.

### Key Model Categories

- **Characters & Entities**: `Character.cs`, `Corporation.cs`, `Alliance.cs`
- **Universe Data**: `SolarSystem.cs`, `Structure.cs`, `ItemType.cs`
- **Player Assets**: `Asset.cs`, `Skills.cs`, `WalletTransaction.cs`
- **Game Mechanics**: `Killmail.cs`, `MarketOrder.cs`, `FactionWarfareStats.cs`
- **Social Features**: `Contact.cs`, `Medal.cs`, `ChatChannel.cs`

### XML Documentation Excellence

Each model features comprehensive XML documentation that includes:

- **ESI Endpoint References**: Direct links to specific ESI API endpoints
- **Property Relationships**: How data relates to other ESI endpoints
- **Data Type Explanations**: Clear descriptions of what each property represents
- **Usage Context**: When and how the data is used in EVE Online

**Example from Structure.cs**:
```csharp
/// <summary>
/// Represents universe structure information from the EVE Online ESI API.
/// This model maps to data from the /universe/structures/{structure_id}/ endpoint.
/// Structures are player-built installations like citadels, engineering complexes, and refineries.
/// </summary>
public class Structure
{
    /// <summary>
    /// The unique identifier for this structure.
    /// This corresponds to the structure_id parameter used in ESI endpoints.
    /// </summary>
    public long StructureId { get; set; }
}
```

### Updating Models

When updating or adding ESI models:

1. **Follow the XML Documentation Pattern**: Include endpoint references and property explanations
2. **Reference Related Endpoints**: Document how properties link to other ESI data
3. **Use Appropriate Data Types**: Match ESI response types (`long` for structure IDs, `int` for most others)
4. **Include Null Handling**: Use nullable types where ESI responses may omit data
5. **Review ESI Documentation**: Always reference the latest ESI swagger documentation

## ESI Integration Architecture

The project follows a layered architecture designed for scalability and maintainability:

### Planned Structure

```
EveAuxiliumAPI/
├── Models/Esi/          # ✅ Data models (well-documented)
├── Services/            # 🔄 Business logic and ESI integration
├── Clients/            # 🔄 HTTP clients for ESI API communication
├── Controllers/        # 🔄 API endpoints and request handling
├── Configuration/      # 🔄 ESI client settings and authentication
└── Extensions/         # 🔄 Helper methods and utilities
```

### Service Layer (Planned)
- **Character Services**: Handle character data retrieval and caching
- **Corporation Services**: Manage corporation and alliance information
- **Universe Services**: Provide access to solar systems, structures, and static data
- **Market Services**: Handle market orders and transaction data

### Client Layer (Planned)
- **ESI HTTP Clients**: Configured HttpClient instances for ESI API calls
- **Authentication Handling**: OAuth2 flow management for authenticated endpoints
- **Rate Limiting**: Built-in ESI rate limit compliance
- **Caching Strategy**: Intelligent caching based on ESI cache headers

### Controller Layer (Planned)
- **RESTful Endpoints**: Clean API surface matching ESI capabilities
- **Authentication**: JWT-based authentication for user-specific data
- **Documentation**: Swagger/OpenAPI documentation generation
- **Error Handling**: Consistent error responses and logging

## Cloud Architecture Overview

Below is a high-level diagram of how the core services, authentication, and caching components fit together for scalable, cost-effective EVE Online profitability analysis:

```mermaid
flowchart TD
    subgraph Users
        U1(User)
    end

    subgraph Identity
        EntraID(Microsoft Entra ID)
        EVE(EVE SSO)
    end

    subgraph API
        API1(API Layer / Container App)
        FUNC(Azure Functions)
    end

    subgraph DAPR
        DAPR1(DAPR Sidecar)
        PubSub(Pub/Sub)
        State(State Store)
    end

    subgraph Storage
        Table(Azure Table Storage)
        Redis(Azure Cache for Redis)
    end

    U1-->|Login|EntraID
    U1-->|Link EVE|EVE
    EntraID-->|JWT Token|API1
    EVE-->|EVE Token|API1

    API1-->|Service-to-service calls|FUNC
    API1-->|DAPR APIs|DAPR1
    FUNC-->|DAPR APIs|DAPR1

    DAPR1-->|State|Table
    DAPR1-->|Hot Data|Redis
    DAPR1-->|Pub/Sub|PubSub

    FUNC-->|Background Polling|EVE
    FUNC-->|Update|Table
    FUNC-->|Update|Redis

    API1-->|Read/Write|Table
    API1-->|Read/Write|Redis
    API1-->|Publish/Subscribe|PubSub

    classDef ext fill:#cfc,stroke:#333,stroke-width:1px;
    class EntraID,EVE ext;
```

### Component Descriptions

- **Microsoft Entra ID**: Handles user authentication and JWT token validation for API access.
- **EVE SSO**: Manages OAuth2 flows for EVE Online character authentication and token refresh.
- **API Layer / Azure Container App**: Exposes REST endpoints for assets, profitability, and drill-down plans. Containerized for easy scaling.
- **Azure Functions**: Runs background jobs for polling ESI, refreshing caches, and processing profitability analytics.
- **DAPR**: Provides service invocation, state management, and pub/sub capabilities for distributed components.
- **Azure Table Storage**: Stores persistent and cached ESI data, profit plans, and summaries.
- **Azure Cache for Redis**: Delivers high-speed access to hot/ephemeral data (market prices, sessions, etc).

> **Note:** This approach leverages Azure's free quotas for Table Storage and scales compute to zero for minimal costs when idle.

---

_This diagram will be updated as the project evolves. Please see the issues board for current and planned architecture/process improvements._

## Running and Testing

### Development Server

```bash
# Run with file watching (restarts on changes)
dotnet watch run

# Run in specific environment
ASPNETCORE_ENVIRONMENT=Development dotnet run
```

### Testing Strategy

As the project grows, testing will include:

- **Unit Tests**: Model validation and service logic testing
- **Integration Tests**: ESI API integration testing
- **End-to-End Tests**: Full API workflow testing

Testing infrastructure will be added as ESI services are implemented.

## Documentation Roadmap

This living document tracks our documentation progress and identifies areas for improvement:

### ✅ Well-Documented Areas

- **ESI Models**: Comprehensive XML documentation with endpoint references
- **Project Structure**: Clear organization and naming conventions
- **Setup Instructions**: Complete development environment setup
- **Architecture Overview**: Planned structure and design patterns
- **Microsoft Entra ID External Authentication**: Complete setup guide and implementation

### 🔄 Areas Under Development

- **Service Implementation**: As ESI services are built, documentation will follow
- **API Endpoints**: Controller documentation and usage examples
- **Deployment Guide**: Production deployment and configuration

### 📋 Future Documentation Needs

- **Contributing Guidelines**: Detailed contribution process and standards
- **Code Style Guide**: Coding conventions and best practices
- **Performance Guidelines**: Optimization strategies and benchmarks
- **Security Practices**: Advanced authentication, authorization, and data protection
- **Troubleshooting Guide**: Common issues and solutions
- **ESI Integration Examples**: Real-world usage patterns and examples

## Contributing

We encourage contributors to help keep this documentation up to date! The EVE Online ESI landscape evolves continuously, and your contributions ensure this project remains current and useful.

### How to Help

- **Update Documentation**: Keep README and code comments current
- **Improve Examples**: Add practical usage examples and tutorials
- **Report Issues**: Document problems and propose solutions
- **Expand Coverage**: Add missing ESI endpoints and models
- **Enhance Architecture**: Contribute to service and client implementations

### Documentation Standards

- **XML Documentation**: Follow the established pattern for all public APIs
- **README Updates**: Keep this document current as features are added
- **Code Comments**: Explain complex logic and ESI-specific implementations
- **Endpoint References**: Always link back to official ESI documentation

## Documentation

### Architecture & Integration

- **[DAPR Integration Guide](docs/DAPR_INTEGRATION.md)**: Complete guide for distributed application runtime integration and microservices patterns

---

**Author**: David Davids  
**License**: To be determined  
**EVE Online**: This project is not affiliated with CCP Games or EVE Online

*This README is a living document that grows with the codebase. Last updated: 2024*

