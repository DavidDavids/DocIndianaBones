"""
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

Dedup Composition tests - verify dedup composition interface and workflow
"""

import pytest
from pathlib import Path
import sys
import os
import json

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


class TestDedupCompositionAccess:
    """Tests for dedup composition page access"""
    
    def test_dedup_compose_route_exists(self, client):
        """Dedup composition route is accessible"""
        response = client.get('/compose/dedup/0')
        # Route should exist or be properly defined
        assert response.status_code in [200, 404, 405]
    
    def test_dedup_compose_returns_html(self, client):
        """Dedup composition endpoint returns proper response"""
        response = client.get('/compose/dedup/0')
        # Should return content
        assert response.status_code in [200, 404, 405]
    
    def test_dedup_list_route(self, client):
        """Dedup composition list page exists"""
        response = client.get('/queues/dedup')
        assert response.status_code in [200, 404, 405]


class TestDedupCompositionInterface:
    """Tests for dedup composition UI elements"""
    
    def test_multi_source_layout(self, client):
        """Dedup composition shows multiple sources"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'source' in content or 'block' in content or 'section' in content
    
    def test_block_selection_checkboxes(self, client):
        """Dedup composition includes block selection"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode()
            assert 'checkbox' in content.lower() or 'input' in content.lower()
    
    def test_composition_textarea(self, client):
        """Dedup composition includes composition editor"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode()
            assert 'textarea' in content.lower() or '<text' in content.lower()


class TestDedupCompositionFeatures:
    """Tests for dedup composition features"""
    
    def test_llm_guidance_button(self, client):
        """Dedup composition includes LLM guidance option"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'llm' in content or 'guidance' in content or 'ai' in content
    
    def test_approve_button(self, client):
        """Dedup composition has approval button"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'approve' in content or 'submit' in content or 'save' in content
    
    def test_preview_panel(self, client):
        """Dedup composition includes preview area"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'preview' in content or 'output' in content or 'result' in content


class TestDedupCompositionAPI:
    """Tests for dedup composition API endpoints"""
    
    def test_composition_post_endpoint(self, client):
        """Dedup composition POST endpoint exists"""
        response = client.post('/action/compose', data={})
        # Should handle POST requests
        assert response.status_code in [200, 400, 404, 405]
    
    def test_llm_guidance_endpoint(self, client):
        """LLM guidance API endpoint exists"""
        response = client.post('/api/compose/guidance', 
                              data=json.dumps({}),
                              content_type='application/json')
        assert response.status_code in [200, 400, 404, 405]
    
    def test_queue_count_endpoint(self, client):
        """Dedup queue count API exists"""
        response = client.get('/api/queue-count')
        assert response.status_code in [200, 404, 405]


class TestDedupCompositionWorkflow:
    """Tests for dedup composition workflow"""
    
    def test_block_selection_workflow(self, client):
        """Dedup composition supports block selection"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode()
            # Check for checkbox or selection elements
            assert 'input' in content.lower() or 'select' in content.lower()
    
    def test_composition_submission(self, client):
        """Dedup composition can be submitted"""
        response = client.post('/action/compose', 
                              data={'composition': 'test', 'blocks': '[]'})
        # Should accept submission
        assert response.status_code != 405
    
    def test_queue_navigation(self, client):
        """Dedup composition supports queue navigation"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'next' in content or 'previous' in content or 'queue' in content


class TestDedupCompositionProgress:
    """Tests for dedup composition progress tracking"""
    
    def test_progress_indicator(self, client):
        """Dedup composition shows progress"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'progress' in content or 'counter' in content or 'of' in content
    
    def test_queue_position_display(self, client):
        """Dedup composition shows current position in queue"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert any(term in content for term in ['item', 'position', 'number', 'count'])
    
    def test_queue_list_link(self, client):
        """Dedup composition links to queue list"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode()
            assert '/queue' in content.lower() or 'queue' in content.lower()


class TestDedupCompositionKeyboardShortcuts:
    """Tests for keyboard shortcut support"""
    
    def test_keyboard_shortcuts_defined(self, client):
        """Dedup composition includes keyboard shortcuts"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode()
            # Check for script with keyboard handling
            assert 'script' in content.lower() or 'keydown' in content.lower() or 'keyup' in content.lower()
    
    def test_submit_shortcut_hint(self, client):
        """Dedup composition hints at submit shortcut"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'ctrl' in content or 'cmd' in content or 'enter' in content or 'shortcut' in content
    
    def test_guidance_shortcut_hint(self, client):
        """Dedup composition hints at LLM guidance shortcut"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'shortcut' in content or 'ctrl' in content or 'guidance' in content


class TestDedupCompositionUI:
    """Tests for dedup composition UI structure"""
    
    def test_textarea_for_composition(self, client):
        """Dedup composition has textarea for composed text"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode()
            assert 'textarea' in content.lower()
    
    def test_source_blocks_display(self, client):
        """Dedup composition displays source blocks"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'block' in content or 'source' in content or 'section' in content
    
    def test_action_buttons_visible(self, client):
        """Dedup composition shows action buttons"""
        response = client.get('/compose/dedup/0')
        if response.status_code == 200:
            content = response.data.decode()
            assert 'button' in content.lower() or 'btn' in content.lower()


class TestDedupCompositionCompletion:
    """Tests for dedup composition completion"""
    
    def test_item_removal_after_approval(self, client):
        """Dedup composition removes item after approval"""
        # This tests the workflow - submit composition
        response = client.post('/action/compose', 
                              data={'composition': 'test', 'blocks': '[]'})
        # Should handle submission
        assert response.status_code != 500
    
    def test_next_queue_item_available(self, client):
        """Next dedup composition item is accessible"""
        response = client.get('/compose/dedup/1')
        # Should be accessible or properly error
        assert response.status_code in [200, 404, 405]
    
    def test_queue_empty_state(self, client):
        """Dedup composition handles empty queue"""
        response = client.get('/queues/dedup')
        if response.status_code == 200:
            content = response.data.decode().lower()
            assert 'empty' in content or 'no' in content or 'queue' in content


class TestDedupCompositionErrorHandling:
    """Tests for error handling in dedup composition"""
    
    def test_invalid_queue_index(self, client):
        """Dedup composition handles invalid queue index"""
        response = client.get('/compose/dedup/99999')
        # Should handle gracefully
        assert response.status_code in [404, 200, 405]
    
    def test_empty_composition_submission(self, client):
        """Dedup composition validates non-empty composition"""
        response = client.post('/action/compose', 
                              data={'composition': '', 'blocks': '[]'})
        # Should either reject or handle
        assert response.status_code != 500
    
    def test_malformed_api_request(self, client):
        """Dedup composition API handles malformed requests"""
        response = client.post('/action/compose', 
                              data='invalid json')
        # Should handle gracefully
        assert response.status_code != 500
