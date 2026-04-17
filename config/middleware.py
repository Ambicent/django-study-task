import logging
import time

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.perf_counter()

        method = request.method
        path = request.path

        response = self.get_response(request)

        duration = time.perf_counter() - start_time
        response["X-Process-Time"] = f"{duration:.4f}"

        logger.info(
            "method=%s path=%s status=%s duration=%.4f",
            method,
            path,
            response.status_code,
            duration,
        )

        return response