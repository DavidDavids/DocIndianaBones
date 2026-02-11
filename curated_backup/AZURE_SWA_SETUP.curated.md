<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/AZURE_SWA_SETUP.md
PROCESSED: 2026-01-17T04:30:17.074499
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.70), security/governance (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# Azure Static Web Apps Setup Guide

This document provides comprehensive guidance for deploying AuxiliumUX to Azure Static Web Apps (SWA) on the free tier, including built-in authentication configuration and automated deployment setup.

## Table of Contents

1. [Azure Static Web Apps Overview](#azure-static-web-apps-overview)
2. [Prerequisites](#prerequisites)
3. [Initial Azure SWA Setup](#initial-azure-swa-setup)
4. [Built-in Authentication Configuration](#built-in-authentication-configuration)
5. [GitHub Actions Integration](#github-actions-integration)
6. [Development Environment Setup](#development-environment-setup)
7. [Authentication Model Integration](#authentication-model-integration)
8. [Monitoring and Management](#monitoring-and-management)
9. [Troubleshooting](#troubleshooting)
10. [Next Steps](#next-steps)

## Azure Static Web Apps Overview

Azure Static Web Apps (SWA) provides a streamlined hosting solution for modern web applications with built-in features that align perfectly with AuxiliumUX requirements:

### Free Tier Benefits

- **100 GB bandwidth per month** - Sufficient for development and moderate production use
- **0.5 GB storage** - Adequate for Blazor WebAssembly applications
- **Built-in authentication** - No-code authentication with major providers
- **Custom domains** - Professional URLs for production deployments
- **Global CDN** - Fast content delivery worldwide
- **SSL certificates** - Automatic HTTPS with custom domains
- **Preview environments** - Automatic staging environments for pull requests

### Why Azure SWA for AuxiliumUX

- **Perfect for Blazor WebAssembly** - Optimized static hosting for .NET applications
- **Built-in auth integration** - Seamless Microsoft and Google authentication
- **GitHub Actions integration** - Automatic deployments from repository
- **Scalable architecture** - Aligns with cloud-first design principles
- **Cost-effective** - Free tier supports development and initial production needs

## Prerequisites

Before starting, ensure you have:

- Azure account (free tier available at [azure.microsoft.com](https://azure.microsoft.com))
- GitHub account with repository access
- Local development environment with:
  - .NET 9 SDK
  - Visual Studio Code or Visual Studio 2022
  - Azure CLI (optional but recommended)

## Initial Azure SWA Setup

### Step 1: Create Azure Static Web App

1. **Navigate to Azure Portal**
   - Go to [portal.azure.com](https://portal.azure.com)
   - Sign in with your Azure account

2. **Create New Resource**
   - Click "Create a resource"
   - Search for "Static Web Apps"
   - Select "Static Web Apps" and click "Create"

3. **Basic Configuration**
   ```
   Subscription: [Your Azure subscription]
   Resource Group: [Create new] "AuxiliumUX-RG"
   Name: "AuxiliumUX-Dev" (or "AuxiliumUX-Prod")
   Plan type: Free
   Region: [Choose closest to your users]
   ```

4. **GitHub Integration**
   ```
   Source: GitHub
   GitHub account: [Your GitHub account]
   Organization: DavidDavids
   Repository: AuxiliumUX
   Branch: main
   ```

5. **Build Configuration**
   ```
   Build Presets: Blazor
   App location: / (root of repository)
   Api location: (leave empty - no API in this repository)
   Output location: wwwroot
   ```

6. **Review and Create**
   - Review all settings
   - Click "Create" to deploy

### Step 2: Verify Initial Deployment

After creation (5-10 minutes):

1. Navigate to your Static Web App resource in Azure Portal
2. Note the auto-generated URL (format: `https://[random-name].azurestaticapps.net`)
3. Click the URL to verify the application loads correctly
4. Confirm all PWA features work (installation prompt, offline functionality)

## Built-in Authentication Configuration

Azure SWA provides flexible authentication options to meet different application needs. Choose between third-party identity providers or simpler authentication approaches.

### Option A: Third-Party Identity Providers (MS Entra/Google)

This option provides enterprise-grade authentication using established identity providers, ideal for applications requiring robust user management and social login features.

#### Step 1: Enable Authentication Providers

1. **In Azure Portal**
   - Navigate to your Static Web App resource
   - Go to "Authentication" in the left menu
   - Click "Manage providers"

2. **Configure Microsoft Authentication**
   - Click "Add" → "Microsoft"
   - **App registration options:**
     
     **Quick Setup (Recommended for development)**
     - Select "Use default Azure AD app registration"
     - This creates a basic app registration automatically
     
     **Custom App Registration (Recommended for production)**
     - Go to Azure AD → App registrations → New registration
     - Name: "AuxiliumUX Authentication"
     - Supported account types: "Accounts in any organizational directory and personal Microsoft accounts"
     - Redirect URI: `https://[your-swa-url]/.auth/login/aad/callback`
     - Copy the Application (client) ID and use in SWA configuration

3. **Configure Google Authentication**
   - Click "Add" → "Google"
   - **Google Cloud Console setup:**
     - Go to [console.cloud.google.com](https://console.cloud.google.com)
     - Create new project or select existing project
     - Enable Google+ API
     - Go to "Credentials" → "Create credentials" → "OAuth 2.0 Client ID"
     - Application type: "Web application"
     - Authorized redirect URIs: `https://[your-swa-url]/.auth/login/google/callback`
     - Copy Client ID and Client Secret
     - Enter in Azure SWA configuration

#### Step 2: Configure Authentication Rules

Create a `staticwebapp.config.json` file in the `wwwroot` folder:

```json
{
  "auth": {
    "rolesSource": "/api/GetRoles",
    "identityProviders": {
      "azureActiveDirectory": {
        "userDetailsClaim": "http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name",
        "registration": {
          "openIdIssuer": "https://login.microsoftonline.com/common/v2.0",
          "clientIdSettingName": "AZURE_CLIENT_ID",
          "clientSecretSettingName": "AZURE_CLIENT_SECRET"
        }
      },
      "google": {
        "registration": {
          "clientIdSettingName": "GOOGLE_CLIENT_ID",
          "clientSecretSettingName": "GOOGLE_CLIENT_SECRET"
        }
      }
    }
  },
  "routes": [
    {
      "route": "/login",
      "redirect": "/.auth/login/aad"
    },
    {
      "route": "/login/google",
      "redirect": "/.auth/login/google"
    },
    {
      "route": "/logout",
      "redirect": "/.auth/logout"
    },
    {
      "route": "/*",
      "allowedRoles": ["anonymous", "authenticated"]
    }
  ],
  "responseOverrides": {
    "401": {
      "redirect": "/login",
      "statusCode": 302
    }
  },
  "globalHeaders": {
    "content-security-policy": "default-src https: 'unsafe-eval' 'unsafe-inline'; object-src 'none'"
  },
  "mimeTypes": {
    ".json": "text/json"
  }
}
```

#### Step 3: Update Application Settings

In Azure Portal:
1. Go to your Static Web App → Configuration
2. Add application settings:
   ```
   AZURE_CLIENT_ID: [Your Azure AD app client ID]
   AZURE_CLIENT_SECRET: [Your Azure AD app client secret]
   GOOGLE_CLIENT_ID: [Your Google OAuth client ID]
   GOOGLE_CLIENT_SECRET: [Your Google OAuth client secret]
   ```

### Option B: Simple, Custom, or Anonymous Authentication

This option provides flexibility for applications that need simplified authentication flows, custom authentication logic, or anonymous access patterns. Choose this approach when you want to handle authentication in your application code or allow anonymous users.

#### Step 1: Choose Your Authentication Approach

**Anonymous Authentication**
- Allows all users to access the application without authentication
- Useful for public applications or development/testing scenarios
- Users are treated as "anonymous" role

**Simple Custom Authentication**
- Your application handles authentication logic
- Azure SWA provides basic routing and role management
- Useful for custom login forms, API key authentication, or integration with external systems

**Hybrid Approach**
- Combine anonymous access with optional authentication
- Allow both authenticated and anonymous users
- Progressively enhance user experience with authentication

#### Step 2: Configure Anonymous or Simple Authentication

Create a `staticwebapp.config.json` file in the `wwwroot` folder:

**For Full Anonymous Access:**
```json
{
  "routes": [
    {
      "route": "/*",
      "allowedRoles": ["anonymous"]
    }
  ],
  "responseOverrides": {
    "401": {
      "statusCode": 200,
      "redirect": "/"
    },
    "403": {
      "statusCode": 200,
      "redirect": "/"
    }
  },
  "globalHeaders": {
    "content-security-policy": "default-src https: 'unsafe-eval' 'unsafe-inline'; object-src 'none'"
  }
}
```

**For Hybrid Anonymous + Authenticated Access:**
```json
{
  "auth": {
    "rolesSource": "/api/GetRoles"
  },
  "routes": [
    {
      "route": "/admin/*",
      "allowedRoles": ["authenticated", "admin"]
    },
    {
      "route": "/profile/*",
      "allowedRoles": ["authenticated"]
    },
    {
      "route": "/api/protected/*",
      "allowedRoles": ["authenticated"]
    },
    {
      "route": "/*",
      "allowedRoles": ["anonymous", "authenticated"]
    }
  ],
  "responseOverrides": {
    "401": {
      "redirect": "/login",
      "statusCode": 302
    }
  },
  "globalHeaders": {
    "content-security-policy": "default-src https: 'unsafe-eval' 'unsafe-inline'; object-src 'none'"
  }
}
```

**For Custom App-Handled Authentication:**
```json
{
  "auth": {
    "rolesSource": "/api/GetRoles"
  },
  "routes": [
    {
      "route": "/api/auth/*",
      "allowedRoles": ["anonymous"]
    },
    {
      "route": "/login",
      "allowedRoles": ["anonymous"]
    },
    {
      "route": "/register",
      "allowedRoles": ["anonymous"]
    },
    {
      "route": "/protected/*",
      "allowedRoles": ["authenticated"]
    },
    {
      "route": "/*",
      "allowedRoles": ["anonymous", "authenticated"]
    }
  ],
  "responseOverrides": {
    "401": {
      "redirect": "/login",
      "statusCode": 302
    }
  }
}
```

#### Step 3: Disable Built-in Authentication Providers

If you want to completely disable built-in providers:

1. **In Azure Portal**
   - Navigate to your Static Web App resource
   - Go to "Authentication" in the left menu
   - Remove any configured providers (Microsoft, Google, etc.)
   - Or simply don't configure any providers

2. **Alternative: Keep providers disabled in configuration**
   - Don't include `identityProviders` section in your `staticwebapp.config.json`
   - Don't set authentication environment variables

#### Step 4: Implement Custom Authentication Logic

**For Custom Authentication in Blazor:**

1. **Create Custom Authentication Service**
   ```csharp
   public class CustomAuthenticationService
   {
       private readonly HttpClient _httpClient;
       private readonly IJSRuntime _jsRuntime;
       
       public CustomAuthenticationService(HttpClient httpClient, IJSRuntime jsRuntime)
       {
           _httpClient = httpClient;
           _jsRuntime = jsRuntime;
       }
       
       public async Task<bool> LoginAsync(string username, string password)
       {
           // Custom login logic
           var loginRequest = new { Username = username, Password = password };
           var response = await _httpClient.PostAsJsonAsync("/api/auth/login", loginRequest);
           
           if (response.IsSuccessStatusCode)
           {
               var token = await response.Content.ReadAsStringAsync();
               await _jsRuntime.InvokeVoidAsync("localStorage.setItem", "authToken", token);
               return true;
           }
           return false;
       }
       
       public async Task<bool> IsAuthenticatedAsync()
       {
           var token = await _jsRuntime.InvokeAsync<string>("localStorage.getItem", "authToken");
           return !string.IsNullOrEmpty(token);
       }
       
       public async Task LogoutAsync()
       {
           await _jsRuntime.InvokeVoidAsync("localStorage.removeItem", "authToken");
       }
   }
   ```

2. **Register Service in Program.cs**
   ```csharp
   builder.Services.AddScoped<CustomAuthenticationService>();
   ```

3. **Use in Components**
   ```razor
   @inject CustomAuthenticationService AuthService
   
   @if (isAuthenticated)
   {
       <MudButton OnClick="LogoutAsync" Color="Color.Primary">Logout</MudButton>
   }
   else
   {
       <MudButton Href="/login" Color="Color.Primary">Login</MudButton>
   }
   
   @code {
       private bool isAuthenticated = false;
       
       protected override async Task OnInitializedAsync()
       {
           isAuthenticated = await AuthService.IsAuthenticatedAsync();
       }
       
       private async Task LogoutAsync()
       {
           await AuthService.LogoutAsync();
           isAuthenticated = false;
       }
   }
   ```

#### Step 5: Toggle Between Authentication Modes

You can easily switch between authentication approaches by updating your `staticwebapp.config.json`:

**Development → Production Migration:**
1. Start with anonymous access for development
2. Add custom authentication for beta testing
3. Integrate third-party providers for production

**Runtime Configuration:**
Use Azure App Settings to control authentication behavior:

```json
{
  "auth": {
    "rolesSource": "/api/GetRoles"
  },
  "routes": [
    {
      "route": "/*",
      "allowedRoles": ["anonymous", "authenticated"]
    }
  ]
}
```

Then in your application:
```csharp
public class AuthConfiguration
{
    public bool RequireAuthentication { get; set; } = false;
    public bool AllowAnonymous { get; set; } = true;
    public string[] EnabledProviders { get; set; } = Array.Empty<string>();
}
```

#### Benefits of Option B

**Anonymous Authentication:**
- Fastest setup for development and testing
- No external dependencies
- Suitable for public content and demos
- Easy to add authentication later

**Custom Authentication:**
- Full control over user experience
- Integration with existing user systems
- Custom security requirements
- Specialized authentication flows (API keys, tokens, etc.)

**Flexibility:**
- Can be combined with built-in providers later
- Gradual migration path to enterprise authentication
- Supports complex business logic
- Environment-specific configuration

#### Use Cases

- **Development/Testing**: Start with anonymous access, add authentication incrementally
- **Public Applications**: Content that doesn't require user accounts
- **Custom Integration**: Legacy systems, API-based authentication, specialized requirements
- **Progressive Enhancement**: Begin anonymous, offer optional authentication for enhanced features
- **Microservice Architecture**: Each service handles its own authentication concerns



<!-- BLOCK_SEPARATOR -->

# GitHub Actions Integration

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.80), security/implementation (0.20)

> **TYPE**: detail

## GitHub Actions Integration

Azure SWA automatically creates a GitHub Actions workflow when you set up the resource. Here's how to customize it:

### Template Workflow (Currently Disabled)

A template workflow is provided at `.github/workflows/azure-swa-template.yml` but is **disabled by default** to prevent validation failures. This template:
- Only runs manually (`workflow_dispatch`) until Azure setup is complete
- Contains commented-out triggers for automatic deployment
- Serves as a reference for the actual workflow that Azure will create

### Generated Workflow Location

The actual workflow is created at `.github/workflows/azure-static-web-apps-[random-name].yml` when you set up Azure SWA.

### Enhanced Workflow Configuration

After Azure setup, update the generated workflow to include additional steps:

```yaml
name: Azure Static Web Apps CI/CD

on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    if: github.event_name == 'push' || (github.event_name == 'pull_request' && github.event.action != 'closed')
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v3
        with:
          submodules: true
      
      - name: Setup .NET
        uses: actions/setup-dotnet@v3
        with:
          dotnet-version: '8.0.x'  # Update to 9.0.x when migrating
      
      - name: Restore dependencies
        run: dotnet restore
      
      - name: Build application
        run: dotnet build --configuration Release --no-restore
      
      - name: Test application
        run: dotnet test --no-build --verbosity normal
      
      - name: Publish application
        run: dotnet publish --configuration Release --no-build --output ./publish
      
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN_[RANDOM_NAME] }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "/"
          api_location: ""
          output_location: "wwwroot"

  close_pull_request_job:
    if: github.event_name == 'pull_request' && github.event.action == 'closed'
    runs-on: ubuntu-latest
    name: Close Pull Request Job
    steps:
      - name: Close Pull Request
        id: closepullrequest
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN_[RANDOM_NAME] }}
          action: "close"
```

### Environment-Specific Deployments

For production and development environments:

1. **Create separate Azure SWA resources:**
   - `AuxiliumUX-Dev` (connected to `develop` branch)
   - `AuxiliumUX-Prod` (connected to `main` branch)

2. **Configure branch policies:**
   - Development deploys automatically from `develop` branch
   - Production requires manual approval or release pipeline

## Development Environment Setup

### Local Development with SWA CLI

Install and use the Azure Static Web Apps CLI for local development:

```bash
# Install SWA CLI
npm install -g @azure/static-web-apps-cli

# Start local development
swa start https://localhost:5001 --run "dotnet watch run"

# Access local app with authentication emulation
# App: http://localhost:4280
# Authentication emulator available at /.auth/login/aad
```

### Development Configuration

Create a `local.settings.json` file (git-ignored) for local development:

```json
{
  "Values": {
    "AZURE_CLIENT_ID": "your-dev-azure-client-id",
    "AZURE_CLIENT_SECRET": "your-dev-azure-client-secret",
    "GOOGLE_CLIENT_ID": "your-dev-google-client-id",
    "GOOGLE_CLIENT_SECRET": "your-dev-google-client-secret"
  }
}
```

### Testing Authentication Locally

1. Start the application with SWA CLI
2. Navigate to `http://localhost:4280/.auth/login/aad`
3. Sign in with your Microsoft account
4. Verify user information is available at `/.auth/me`

## Authentication Model Integration

### Current State Analysis

AuxiliumUX currently has:
- PWA capabilities implemented
- MudBlazor UI framework
- Placeholder authentication structure
- Azure Static Web Apps built-in authentication integration planned

### Integration Steps

1. **Update Blazor Application for SWA Authentication**

   Create `Services/AuthenticationService.cs`:
   ```csharp
   public class SwaAuthenticationService
   {
       private readonly HttpClient _httpClient;
       
       public SwaAuthenticationService(HttpClient httpClient)
       {
           _httpClient = httpClient;
       }
       
       public async Task<UserInfo?> GetUserInfoAsync()
       {
           try
           {
               var response = await _httpClient.GetFromJsonAsync<AuthResponse>("/.auth/me");
               return response?.ClientPrincipal;
           }
           catch
           {
               return null;
           }
       }
       
       public async Task<bool> IsAuthenticatedAsync()
       {
           var userInfo = await GetUserInfoAsync();
           return userInfo != null;
       }
   }
   
   public class AuthResponse
   {
       public UserInfo? ClientPrincipal { get; set; }
   }
   
   public class UserInfo
   {
       public string? IdentityProvider { get; set; }
       public string? UserId { get; set; }
       public string? UserDetails { get; set; }
       public IEnumerable<string> UserRoles { get; set; } = Array.Empty<string>();
   }
   ```

2. **Register Authentication Service**

   Update `Program.cs`:
   ```csharp
   builder.Services.AddScoped<SwaAuthenticationService>();
   ```

3. **Update Navigation Components**

   Modify navigation to show login/logout buttons:
   ```razor
   @inject SwaAuthenticationService AuthService
   
   @if (isAuthenticated)
   {
       <MudButton Href="/.auth/logout" Color="Color.Primary">Logout</MudButton>
   }
   else
   {
       <MudButton Href="/.auth/login/aad" Color="Color.Primary">Login with Microsoft</MudButton>
       <MudButton Href="/.auth/login/google" Color="Color.Secondary">Login with Google</MudButton>
   }
   ```

### Migration Timeline

1. **Phase 1: SWA Deployment** (Current)
   - Deploy to Azure SWA free tier
   - Configure basic authentication
   - Verify PWA functionality

2. **Phase 2: Authentication Integration** (Next Sprint)
   - Implement SWA authentication service
   - Update UI components
   - Test authentication flows

3. **Phase 3: Backend Integration** (Future)
   - Connect to EveAuxiliumAPI
   - Implement token forwarding
   - Add Eve Online SSO integration

## Monitoring and Management

### Azure Portal Monitoring

Monitor your application through Azure Portal:

1. **Overview Dashboard**
   - Request metrics
   - Bandwidth usage
   - Error rates

2. **Functions and Logs**
   - Application logs
   - Function execution (if using API)
   - Performance metrics

3. **Custom Domains**
   - Configure custom domain
   - SSL certificate management

### Cost Management

Monitor costs to stay within free tier limits:

- **Bandwidth**: 100 GB/month limit
- **Storage**: 0.5 GB limit
- **Function executions**: 125,000/month (if using API)

Set up Azure Cost Management alerts to notify when approaching limits.

## Troubleshooting

### Common Issues and Solutions

#### 1. Authentication Not Working

**Symptoms**: Login redirects fail or user information not available

**Solutions**:
- Verify redirect URIs in Azure AD and Google Console match exactly
- Check application settings in Azure Portal
- Ensure `staticwebapp.config.json` is in `wwwroot` folder
- Verify authentication providers are enabled in Azure Portal

#### 2. Build Failures

**Symptoms**: GitHub Actions workflow fails during build

**Solutions**:
- Check .NET version in workflow matches project target
- Verify all NuGet packages restore correctly
- Check for any compilation errors in local build
- Review build logs in GitHub Actions

#### 3. PWA Features Not Working

**Symptoms**: Installation prompt not showing, offline functionality broken

**Solutions**:
- Ensure HTTPS is enabled (automatic in Azure SWA)
- Verify `manifest.json` is accessible
- Check service worker registration
- Test in incognito mode to avoid cached issues

#### 4. Static Content Not Loading

**Symptoms**: CSS, JavaScript, or images return 404 errors

**Solutions**:
- Verify output location is set to `wwwroot` in build configuration
- Check file paths are relative, not absolute
- Ensure files are included in publish output
- Review Azure SWA routing configuration

### Debug Commands

```bash
# Check local build output
dotnet publish -c Release -o ./publish
ls -la ./publish/wwwroot

# Test authentication endpoint locally
curl http://localhost:4280/.auth/me

# Verify SWA configuration
swa --version
swa build --help
```

## Next Steps

### Immediate Actions (Week 1)

- [ ] Create Azure account and set up first SWA resource
- [ ] Deploy AuxiliumUX to development environment
- [ ] Configure Microsoft authentication provider
- [ ] Test basic authentication flow
- [ ] Document any deployment-specific configurations

### Short-term Goals (Month 1)

- [ ] Set up production environment with custom domain
- [ ] Implement Google authentication
- [ ] Create automated testing for authentication flows
- [ ] Integrate authentication with existing UI components
- [ ] Set up monitoring and alerting

### Long-term Objectives (Quarter 1)

- [ ] Complete integration with EveAuxiliumAPI backend
- [ ] Implement Eve Online SSO through backend
- [ ] Add role-based access control
- [ ] Optimize for cost and performance
- [ ] Document complete authentication architecture

### Architecture Evolution

As the application grows, consider these enhancements:

1. **API Integration**: Connect to Azure Functions or App Service for backend functionality
2. **Database Integration**: Add Azure Cosmos DB or SQL Database for user data
3. **CDN Optimization**: Implement Azure CDN for global performance
4. **Security Hardening**: Add additional security headers and monitoring
5. **Cost Optimization**: Implement staging slots and environment management

---

This guide provides a comprehensive foundation for deploying AuxiliumUX to Azure Static Web Apps. The combination of free tier hosting, built-in authentication, and seamless GitHub integration creates an ideal platform for the project's cloud-first architecture.

For questions or issues not covered in this guide, consult the [Azure Static Web Apps documentation](https://docs.microsoft.com/en-us/azure/static-web-apps/) or open an issue in the repository.
