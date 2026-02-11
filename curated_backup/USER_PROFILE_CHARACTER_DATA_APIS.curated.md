<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/EveAuxiliumAPI/docs/USER_PROFILE_CHARACTER_DATA_APIS.md
PROCESSED: 2026-01-17T04:30:17.083886
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: memory/architecture (1.00), logic_flows/implementation (0.80), state_management/integration (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# User Profile & Character Data APIs Documentation

This document describes the user profile storage and character data retrieval APIs implemented in PR #75.

## Overview

The APIs provide comprehensive user profile management and character data retrieval functionality with flexible storage backends (Azure Table Storage for production, in-memory stubs for development).

## Controllers

### UserProfileController

Manages user profiles and provides character data retrieval with ESI integration.

#### Endpoints

##### GET /api/userprofile/profile
Gets the current user's profile information from Azure AD claims and Azure Table Storage.

**Response:**
```json
{
  "objectId": "azure-ad-object-id",
  "displayName": "User Name", 
  "email": "user@example.com",
  "tenantId": "azure-tenant-id",
  "createdAt": "2024-01-01T00:00:00Z",
  "updatedAt": "2024-01-01T00:00:00Z",
  "isStubMode": false
}
```

##### GET /api/userprofile/characters
Gets all EVE characters linked to the current user with detailed information.

**Response:**
```json
{
  "success": true,
  "characterCount": 2,
  "characters": [
    {
      "characterId": 12345,
      "characterName": "Character Name",
      "corporationId": 67890,
      "corporationName": "Corp Name",
      "corporationTicker": "CORP",
      "allianceId": 11111,
      "allianceName": "Alliance Name",
      "securityStatus": 5.0,
      "birthday": "2010-01-01T00:00:00Z",
      "scopes": ["esi-characters.read_characters.v1"],
      "linkedAt": "2024-01-01T00:00:00Z",
      "updatedAt": "2024-01-01T00:00:00Z",
      "tokenExpiresAt": "2024-01-02T00:00:00Z",
      "isTokenExpired": false
    }
  ]
}
```

##### GET /api/userprofile/characters/{characterId}
Gets detailed information about a specific character including ESI data.

**Response:**
```json
{
  "characterId": 12345,
  "characterName": "Character Name",
  "linkedAt": "2024-01-01T00:00:00Z",
  "updatedAt": "2024-01-01T00:00:00Z",
  "scopes": ["esi-characters.read_characters.v1"],
  "tokenExpiresAt": "2024-01-02T00:00:00Z",
  "isTokenExpired": false,
  "character": {
    "securityStatus": 5.0,
    "birthday": "2010-01-01T00:00:00Z",
    "title": "Character Title"
  },
  "corporation": {
    "corporationId": 67890,
    "corporationName": "Corp Name",
    "ticker": "CORP",
    "memberCount": 100,
    "dateFounded": "2005-01-01T00:00:00Z"
  },
  "alliance": {
    "allianceId": 11111,
    "allianceName": "Alliance Name",
    "ticker": "ALLY",
    "dateFounded": "2008-01-01T00:00:00Z",
    "executorCorporationId": 67890
  }
}
```

## Services

### UserProfileService
Manages user profiles in Azure Table Storage.

- **GetUserProfileAsync**: Retrieves user profile by Azure AD Object ID
- **CreateOrUpdateUserProfileAsync**: Creates or updates user profile with claims data
- **DeleteUserProfileAsync**: Removes user profile

### AzureCharacterLinkService
Enhanced character link service using Azure Table Storage.

- Implements all ICharacterLinkService methods
- Maps between CharacterLinkEntity (storage) and CharacterLink (domain model)
- Supports soft delete via IsActive flag

### AzureConfigurationService
Configuration service using Azure Table Storage with fallback to default values.

- Stores configuration settings in Azure Table Storage
- Provides default values for cache TTL settings
- Supports typed configuration value retrieval

## Storage Models

### UserProfileEntity
Azure Table Storage entity for user profiles:
- **PartitionKey**: "UserProfile" (constant)
- **RowKey**: Azure AD Object ID
- Stores display name, email, tenant ID, and claims JSON

### CharacterLinkEntity  
Azure Table Storage entity for character links:
- **PartitionKey**: Azure AD Object ID
- **RowKey**: EVE Character ID
- Stores character details, tokens, and metadata

### ConfigurationEntity
Azure Table Storage entity for configuration settings:
- **PartitionKey**: "Configuration" (constant)  
- **RowKey**: Configuration key name
- Stores key-value pairs with descriptions

## Configuration

### Required Settings

```json
{
  "AzureTableStorage": {
    "ConnectionString": "DefaultEndpointsProtocol=https;AccountName=...;AccountKey=...;EndpointSuffix=core.windows.net"
  }
}
```

### Environment Variables

```bash
# For Azure production
AzureTableStorage__ConnectionString="DefaultEndpointsProtocol=https;AccountName=...;AccountKey=...;EndpointSuffix=core.windows.net"

# For local development with Azurite
AzureTableStorage__ConnectionString="UseDevelopmentStorage=true"
```

## Service Registration

The application automatically selects the appropriate services based on configuration:

- **Azure Table Storage available**: Uses UserProfileService, AzureCharacterLinkService, AzureConfigurationService
- **No Azure connection**: Falls back to stub implementations for development

## .NET 9 Compatibility

All components are fully compatible with .NET 9:
- Uses latest Azure.Data.Tables package (12.11.0)
- Leverages .NET 9 language features and performance improvements
- All package references target .NET 9 compatible versions

## Security Considerations

- All endpoints require Azure AD authentication
- Tokens stored in Azure Table Storage (TODO: implement encryption)
- User can only access their own character data
- Proper error handling with appropriate HTTP status codes
