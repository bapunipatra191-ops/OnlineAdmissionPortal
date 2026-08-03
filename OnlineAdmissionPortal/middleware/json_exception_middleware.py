import logging
import traceback

from django.http import JsonResponse

logger = logging.getLogger('online_admission')

class JsonExceptionMiddleware:
    """Middleware that catches unhandled exceptions and returns JSON for API requests.

    It also logs the full traceback to the configured logger/file.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            response = self.get_response(request)
        except Exception as exc:  # catch-all to avoid server crash
            tb = traceback.format_exc()
            logger.error('Unhandled exception: %s\n%s', exc, tb)
            # If the client expects JSON (common for AI panels), return JSON error
            accepts_json = 'application/json' in request.META.get('HTTP_ACCEPT', '')
            is_api_path = request.path.startswith('/api/') or request.path.startswith('/ai/')
            if accepts_json or is_api_path:
                return JsonResponse({'ok': False, 'error': 'internal_server_error', 'detail': str(exc)}, status=500)
            # otherwise re-raise to let Django handle it (e.g., show debug page)
            raise
        # Add permissive CORS headers for API/AI paths to help frontend development
        try:
            if request.path.startswith('/api/') or request.path.startswith('/ai/'):
                response['Access-Control-Allow-Origin'] = '*'
                response['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
                response['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
        except Exception:
            # Don't let header setting break the response
            pass
        return response
