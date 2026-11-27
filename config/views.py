from django.shortcuts import render


def csrf_failure(request, reason=""):
    """Custom CSRF failure page."""
    return render(
        request,
        "errors/403.html",
        {
            "reason": reason,
            "status_code": 403,
        },
        status=403,
    )


def page_not_found(request, exception):
    """Custom 404 page."""
    return render(
        request,
        "errors/404.html",
        {"status_code": 404},
        status=404,
    )


def server_error(request):
    """Custom 500 page."""
    return render(
        request,
        "errors/500.html",
        {"status_code": 500},
        status=500,
    )


def permission_denied(request, exception):
    """Custom 403 page."""
    return render(
        request,
        "errors/403.html",
        {"status_code": 403},
        status=403,
    )
