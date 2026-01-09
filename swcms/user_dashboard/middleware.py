"""
Middleware for handling cache control and security headers
"""
from django.utils.deprecation import MiddlewareMixin


class NoCacheMiddleware(MiddlewareMixin):
    """
    Middleware to prevent caching of authenticated pages.
    This prevents users from accessing cached pages via browser back button after logout.
    """
    
    def process_response(self, request, response):
        # Add cache control headers to prevent caching
        response['Cache-Control'] = 'no-cache, no-store, must-revalidate, max-age=0'
        response['Pragma'] = 'no-cache'
        response['Expires'] = '0'
        
        return response
