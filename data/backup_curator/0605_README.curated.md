<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn_Docs/Archive/echo/admin/README.md
PROCESSED: 2026-01-17T16:55:28.617809
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: operations/implementation (1.00), technical_architecture/architecture (0.70), security/security (0.30)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

# Echo Memory Admin Interface

Modern web-based admin interface for managing Echo Memory agents and memories.

## Features

- 🎨 **Dark/Light Theme** - Automatic theme detection with manual toggle
- 👥 **Agent Management** - Create, view, and delete agents with API keys
- 💾 **Memory Browser** - View, search, edit, and delete memory entries
- 📊 **Dashboard** - Real-time statistics and activity monitoring
- 🔍 **Semantic Search** - Search memories using natural language
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- 🔐 **Secure API Keys** - One-time display with copy-to-clipboard
- 🌐 **Browser Compatible** - Optimized for Chrome, Safari, and other modern browsers

## Quick Start

### Using Docker Compose (Recommended)

The admin interface is included in the main Echo system:

```bash
# From the project root
docker compose up -d echo-admin

# Access at http://localhost:5000
```

### Manual Installation

```bash
cd Echo_Admin

# Install dependencies
pip install -r requirements.txt

# Set Echo Memory API URL (optional, defaults to http://localhost:9000)
export ECHO_MEMORY_API=http://localhost:9000

# Run the server
python app.py

# Access at http://localhost:5000
```

## Screenshots

### Dashboard
- Agent count, memory count, namespace statistics
- API latency monitoring
- Recent activity feed

### Agent Management
- Create new agents with configuration
- View agent details and creation dates
- Secure API key generation (shown once)
- Delete agents to revoke access

### Memory Browser
- List all memories with namespace filtering
- Semantic search across all content
- View and edit memory values
- Delete individual memories

## Configuration

### Environment Variables

- `ECHO_MEMORY_API` - Echo Memory API URL (default: `http://localhost:9000`)
- `PORT` - Server port (default: `5000`)

### Docker Configuration

```yaml
echo-admin:
  build:
    context: .
    dockerfile: Echo_Admin/Dockerfile
  ports:
    - "5000:5000"
  environment:
    - ECHO_MEMORY_API=http://echo-memory:8000
```

## API Integration

The admin interface communicates with Echo Memory via REST API:

- `GET /api/v1/health` - Health check
- `GET /api/v1/agents` - List agents
- `POST /api/v1/agents` - Create agent
- `DELETE /api/v1/agents/{id}` - Delete agent
- `GET /api/v1/list` - List memory keys
- `POST /api/v1/store` - Store memory
- `POST /api/v1/load` - Load memory
- `POST /api/v1/delete` - Delete memory
- `POST /api/v1/search` - Search memories

## Theme Support

The interface automatically detects your system theme preference and applies it. You can also manually toggle between light and dark themes using the moon/sun button in the header.

### CSS Variables

Themes are controlled via CSS custom properties:

```css
:root {
    --bg-primary: #ffffff;
    --text-primary: #212529;
    --primary-color: #0066cc;
    /* ... */
}

@media (prefers-color-scheme: dark) {
    :root {
        --bg-primary: #1a1d23;
        --text-primary: #e9ecef;
        --primary-color: #4d9fff;
        /* ... */
    }
}
```

## Browser Compatibility

### Supported Browsers
- ✅ Chrome/Chromium 90+
- ✅ Safari 14+ (macOS/iOS)
- ✅ Firefox 88+
- ✅ Edge 90+

### Required Features
- CSS Grid
- CSS Custom Properties
- Fetch API
- ES6+ JavaScript
- `prefers-color-scheme` media query

## Development

### Project Structure

```
Echo_Admin/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Container definition
├── templates/            # HTML templates
│   ├── index.html       # Dashboard
│   ├── agents.html      # Agent management
│   └── memories.html    # Memory browser
└── static/
    ├── css/
    │   └── admin.css    # Styles
    └── js/
        ├── common.js    # Shared utilities
        ├── dashboard.js # Dashboard logic
        ├── agents.js    # Agent management
        └── memories.js  # Memory browser
```

### Adding Features

1. **New Page**: Add HTML template in `templates/`, create corresponding JS in `static/js/`
2. **New Styles**: Extend `admin.css` with new components
3. **New Route**: Add route in `app.py`

### Testing

```bash
# Run development server
python app.py

# Run with debug mode
export FLASK_DEBUG=1
python app.py

# Access at http://localhost:5000
```

## Security Considerations

### API Keys
- API keys are shown only once during agent creation
- Keys are stored as SHA256 hashes in the backend
- Use the copy button to save keys securely

### Network Security
- Admin interface should be behind authentication in production
- Use HTTPS in production environments
- Consider firewall rules to restrict access

### Docker Security
- Admin runs on isolated network
- No direct database access
- All operations via Echo Memory API

## Troubleshooting

### "Failed to load agents"
- Check Echo Memory API is running: `curl http://localhost:9000/api/v1/health`
- Verify `ECHO_MEMORY_API` environment variable
- Check Docker network connectivity

### Theme not persisting
- Check browser localStorage is enabled
- Clear browser cache and cookies
- Try manual theme toggle

### API key not copying
- Check clipboard permissions in browser
- Try manually selecting and copying
- Use different browser if issue persists

## Future Enhancements

- [ ] Multi-user authentication
- [ ] Role-based access control (RBAC)
- [ ] Memory export/import
- [ ] Advanced search filters
- [ ] Memory analytics and insights
- [ ] Agent activity logs
- [ ] Bulk operations
- [ ] Keyboard shortcuts

## Support

- **Documentation**: [../echo_docs/](../echo_docs/)
- **API Docs**: http://localhost:9000/docs
- **Issues**: GitHub Issues

## License

MIT - See LICENSE file for details

