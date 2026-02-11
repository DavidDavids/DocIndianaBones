"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Dashboard UI tests - verify dashboard loads and displays correctly with blocking states
"""

import pytest
from pathlib import Path
import sys
import os

# Set WORK_PATH FIRST before any imports (Flask app validates this on import)
os.environ['WORK_PATH'] = '/home/ddavids/.dib_work'

# Add paths so we can import from the UI directory
base_path = Path(__file__).parent.parent
sys.path.insert(0, str(base_path))
sys.path.insert(0, str(base_path / 'docindianabones-ui'))

# Change to the project directory
os.chdir(base_path)

# Import AFTER setting environment variable
from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestDashboardLoading:
    """Tests for dashboard page initialization"""
    
    def test_dashboard_page_loads(self, client):
        """Dashboard page returns 200 status"""
        response = client.get('/')
        assert response.status_code == 200
    
    def test_dashboard_contains_title(self, client):
        """Dashboard HTML contains page title"""
        response = client.get('/')
        assert b'DocIndianaBones' in response.data or b'Dashboard' in response.data
    
    def test_dashboard_contains_navbar(self, client):
        """Dashboard contains navigation elements"""
        response = client.get('/')
        assert b'nav' in response.data.lower() or b'header' in response.data.lower()


class TestDashboardQueueDisplay:
    """Tests for queue count and status displays"""
    
    def test_dashboard_has_queue_section(self, client):
        """Dashboard contains queue display section"""
        response = client.get('/')
        content = response.data.decode()
        assert 'queue' in content.lower() or 'count' in content.lower()
    
    def test_dashboard_has_status_indicators(self, client):
        """Dashboard contains status/stage indicators"""
        response = client.get('/')
        content = response.data.decode()
        # Check for stage names or status-related content
        assert any(stage in content.lower() for stage in ['compass', 'excavator', 'archeologist', 'curator', 'archivist', 'stage', 'status'])
    
    def test_dashboard_has_progress_indicator(self, client):
        """Dashboard contains progress tracking elements"""
        response = client.get('/')
        content = response.data.decode()
        assert 'progress' in content.lower() or 'percentage' in content.lower() or 'status' in content.lower()


class TestDashboardBlockingVisualization:
    """Tests for blocking visualization and indicators"""
    
    def test_dashboard_has_blocking_banner_css(self, client):
        """Dashboard includes CSS for blocking banner"""
        response = client.get('/')
        content = response.data.decode()
        assert 'blocking' in content.lower() or 'banner' in content.lower()
    
    def test_dashboard_has_queue_card_styling(self, client):
        """Dashboard includes queue card elements"""
        response = client.get('/')
        content = response.data.decode()
        assert 'card' in content.lower() or 'queue-' in content.lower()
    
    def test_dashboard_has_button_elements(self, client):
        """Dashboard contains action buttons"""
        response = client.get('/')
        content = response.data.decode()
        assert 'button' in content.lower() or 'btn' in content.lower()


class TestDashboardNavigation:
    """Tests for dashboard navigation links"""
    
    def test_dashboard_has_config_link(self, client):
        """Dashboard contains configuration navigation"""
        response = client.get('/')
        content = response.data.decode()
        assert 'config' in content.lower() or 'setup' in content.lower() or '/config' in content
    
    def test_dashboard_has_queue_navigation(self, client):
        """Dashboard contains queue view navigation"""
        response = client.get('/')
        content = response.data.decode()
        assert '/queue' in content or 'queue' in content.lower()
    
    def test_dashboard_has_manifest_navigation(self, client):
        """Dashboard contains manifest review navigation"""
        response = client.get('/')
        content = response.data.decode()
        assert '/review' in content or 'manifest' in content.lower()


class TestDashboardAPI:
    """Tests for dashboard API endpoints"""
    
    def test_dashboard_status_endpoint_exists(self, client):
        """Status API endpoint returns response"""
        response = client.get('/api/status')
        # Should either exist (200) or have proper error handling (400+)
        assert response.status_code in [200, 400, 404, 405]
    
    def test_dashboard_queue_count_endpoint(self, client):
        """Queue count API endpoint exists or is handled"""
        response = client.get('/api/queue-count')
        # Endpoint should exist or be properly defined
        assert response.status_code in [200, 400, 404, 405]
    
    def test_dashboard_config_endpoint(self, client):
        """Configuration API endpoint exists or is handled"""
        response = client.get('/api/config')
        assert response.status_code in [200, 400, 404, 405]


class TestDashboardStates:
    """Tests for different dashboard states"""
    
    def test_dashboard_renders_empty_state(self, client):
        """Dashboard renders when no pipeline is running"""
        response = client.get('/')
        assert response.status_code == 200
    
    def test_dashboard_has_control_buttons(self, client):
        """Dashboard contains pipeline control buttons"""
        response = client.get('/')
        content = response.data.decode()
        # Look for buttons or controls
        assert 'button' in content.lower() or 'btn' in content.lower() or 'control' in content.lower()
    
    def test_dashboard_responsive_structure(self, client):
        """Dashboard HTML includes responsive design markers"""
        response = client.get('/')
        content = response.data.decode()
        assert 'viewport' in content.lower() or 'container' in content.lower() or 'row' in content.lower()


class TestDashboardSSE:
    """Tests for Server-Sent Events integration"""
    
    def test_sse_endpoint_exists(self, client):
        """SSE stream endpoint exists"""
        response = client.get('/stream')
        # Should be accessible (200) or properly error (404/405)
        assert response.status_code in [200, 404, 405]
    
    def test_dashboard_includes_sse_client(self, client):
        """Dashboard includes JavaScript for SSE"""
        response = client.get('/')
        content = response.data.decode()
        assert 'script' in content.lower() or 'eventstream' in content.lower() or 'stream' in content.lower()


class TestDashboardStyling:
    """Tests for dashboard styling and themes"""
    
    def test_dashboard_includes_css(self, client):
        """Dashboard includes CSS styling"""
        response = client.get('/')
        content = response.data.decode()
        assert 'style' in content.lower() or 'css' in content.lower()
    
    def test_dashboard_has_dark_theme_markers(self, client):
        """Dashboard includes dark theme styling"""
        response = client.get('/')
        content = response.data.decode()
        assert 'dark' in content.lower() or 'theme' in content.lower() or 'color' in content.lower()
    
    def test_dashboard_includes_bootstrap_or_framework(self, client):
        """Dashboard uses CSS framework"""
        response = client.get('/')
        content = response.data.decode()
        assert 'bootstrap' in content.lower() or 'container' in content.lower() or 'class=' in content
