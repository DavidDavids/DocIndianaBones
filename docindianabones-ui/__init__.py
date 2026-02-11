# DocIndianaBones Review UI
# =========================
# Web interface for pipeline control and human review.
#
# Copyright © 2025 HaiberDyn. All rights reserved.

# Lazy import - only import when needed to avoid circular imports
def create_app():
    """Factory function for Flask app."""
    from .app import app
    return app

__all__ = ['create_app']
