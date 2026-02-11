<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumAdministration/README.md
PROCESSED: 2026-01-17T16:55:22.833504
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: admin/implementation (1.00), technical_architecture/architecture (0.70), operations/deployment (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# AuxiliumAdministration

A Blazor WebAssembly administrative interface for user monitoring and ban management.

## Project Structure

- `src/AuxiliumAdministration.Web/` - Main Blazor WebAssembly application
- `AuxiliumAdministration.sln` - Solution file

## Features

- **Dashboard** - Overview of the administrative interface
- **User Management** - User monitoring and management (integration with EveAuxiliumAPI planned)
- **Ban Management** - Ban management system (integration with EveAuxiliumAPI planned)

## Getting Started

### Prerequisites

- .NET 8.0 SDK

### Running the Application

1. Clone the repository
2. Navigate to the project directory
3. Build the solution:
   ```bash
   dotnet build
   ```
4. Run the application:
   ```bash
   cd src/AuxiliumAdministration.Web
   dotnet run
   ```
5. Open your browser and navigate to `http://localhost:5000`

## Development

The application is built using:
- Blazor WebAssembly
- .NET 8.0
- Bootstrap for styling

### Future Integration

The application is prepared for integration with EveAuxiliumAPI for:
- User data retrieval and management
- Ban creation and management
- Real-time monitoring capabilities
