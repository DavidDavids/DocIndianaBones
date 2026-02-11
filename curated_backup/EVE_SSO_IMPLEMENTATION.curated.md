<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/EveAuxiliumAPI/docs/EVE_SSO_IMPLEMENTATION.md
PROCESSED: 2026-01-17T04:30:17.083748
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

# EVE SSO Authentication Implementation

This implementation provides a complete EVE Online SSO authentication flow and character linking system with stubbed dependencies for development and testing.

## Features

### EVE SSO Authentication Flow
- **Authorization URL Generation**: Generate URL to redirect users to EVE SSO
- **Token Exchange**: Handle callback and exchange authorization code for tokens
- **Character Verification**: Verify character identity using EVE SSO tokens

### Character Linking
- **Link Characters**: Associate EVE characters with authenticated users
- **Manage Links**: View and unlink characters from user accounts
- **Corporation/Alliance Info**: Automatically retrieve and cache character's corp/alliance details

### Stub Implementation
- **No Azure Dependencies**: Works without Azure Table Storage setup
- **In-Memory Storage**: Character links and configuration stored in memory
- **Development Ready**: Fully functional for testing and development

## API Endpoints

### EVE SSO Flow

#### 1. Initiate Authentication
```http
GET /api/eve/authorize?scopes[]=esi-characters.read_characters.v1
Authorization: Bearer {Azure-AD-Token}
```
Returns authorization URL to redirect user to EVE SSO.

#### 2. Handle Callback
```http
POST /api/eve/callback?code={auth-code}&state={user-object-id}
```
Exchanges authorization code for tokens and links character to user.

#### 3. Get Linked Characters
```http
GET /api/eve/characters
Authorization: Bearer {Azure-AD-Token}
```
Returns list of characters linked to the authenticated user.

#### 4. Unlink Character
```http
DELETE /api/eve/characters/{characterId}
Authorization: Bearer {Azure-AD-Token}
```
Removes character link from user account.

### Service Health
```http
GET /api/service/health
```
Returns health status of all registered services.

## Configuration

### Required Environment Variables

```bash
# EVE SSO Configuration (from https://developers.eveonline.com/applications)
EveSso__ClientId=your-eve-client-id
EveSso__ClientSecret=your-eve-client-secret
EveSso__RedirectUri=http://localhost:5000/api/eve/callback

# Azure AD Configuration (for user authentication)
AzureAd__TenantId=your-tenant-id
AzureAd__ClientId=your-client-id
AzureAd__Audience=your-client-id
```

### EVE Developer Application Setup

1. Go to https://developers.eveonline.com/applications
2. Create a new application
3. Set the callback URL to match your `EveSso__RedirectUri`
4. Request scopes: `esi-characters.read_characters.v1`, `esi-clones.read_clones.v1`, etc.
5. Copy Client ID and Secret to your configuration

## Usage Example

### 1. User Authentication Flow
```javascript
// 1. User authenticates with Azure AD first
// 2. Call authorize endpoint to get EVE SSO URL
const response = await fetch('/api/eve/authorize', {
    headers: { 'Authorization': `Bearer ${azureAdToken}` }
});
const { authorizationUrl } = await response.json();

// 3. Redirect user to EVE SSO
window.location.href = authorizationUrl;

// 4. EVE SSO redirects back to /api/eve/callback
// 5. Backend handles token exchange and character linking
```

### 2. Managing Character Links
```javascript
// Get user's linked characters
const characters = await fetch('/api/eve/characters', {
    headers: { 'Authorization': `Bearer ${azureAdToken}` }
}).then(r => r.json());

// Unlink a character
await fetch(`/api/eve/characters/${characterId}`, {
    method: 'DELETE',
    headers: { 'Authorization': `Bearer ${azureAdToken}` }
});
```

## Development Notes

### Stub Services
The implementation uses stub services for development:
- **Character Links**: Stored in memory, lost on restart
- **Configuration**: Uses default values and in-memory overrides
- **Tokens**: Stored as "[STUBBED]" for security

### Production Considerations
For production deployment, replace stub services with:
- Azure Table Storage or database for character links
- Azure Key Vault for configuration management
- Proper token encryption and refresh handling

### ESI Integration
- Character data cached to reduce ESI API calls
- Corporation and alliance information automatically retrieved
- Graceful error handling for ESI service unavailability

## Testing

### Health Check
```bash
curl http://localhost:5000/api/service/health
```

### Build and Run
```bash
dotnet build
dotnet run --urls "http://localhost:5000"
```

The application will start with stub services and log warnings about in-memory storage.

## Security

- EVE SSO tokens are never logged in production
- Stub implementation marks tokens as "[STUBBED]" for development
- All endpoints require proper Azure AD authentication
- Character ownership verified through EVE SSO
