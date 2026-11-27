import time
from django.conf import settings
from django.utils.deprecation import MiddlewareMixin


class RateLimitMiddleware(MiddlewareMixin):
    """Simple rate limiting middleware for POST requests."""

    # Rate limits (requests per minute)
    RATE_LIMITS = {
        'login': 5,
        'register': 3,
        'create_ad': 5,
        'review': 10,
    }

    def process_request(self, request):
        """Check rate limit for POST requests."""
        if request.method != 'POST':
            return None

        # Get client IP
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')

        # Get current path
        path = request.path

        # Define rate limit keys based on path
        limit_keys = {
            '/accounts/login/': 'login',
            '/accounts/register/': 'register',
            '/create/': 'create_ad',
        }

        limit_key = limit_keys.get(path)
        if not limit_key:
            return None

        # Get rate limit
        max_requests = self.RATE_LIMITS.get(limit_key, 10)

        # Check session for rate limit
        if 'rate_limit' not in request.session:
            request.session['rate_limit'] = {}

        rate_data = request.session['rate_limit']
        current_time = time.time()

        # Clean old entries
        rate_data = {k: v for k, v in rate_data.items() if current_time - v < 60}
        request.session['rate_limit'] = rate_data

        # Check if rate limit exceeded
        if rate_data.get(limit_key, 0) >= max_requests:
            from django.http import HttpResponseForbidden
            return HttpResponseForbidden("Слишком много запросов. Попробуйте позже.")

        # Update rate limit
        rate_data[limit_key] = rate_data.get(limit_key, 0) + 1
        request.session['rate_limit'] = rate_data

        return None
