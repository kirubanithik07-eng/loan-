import time
import logging

from starlette.middleware.base import (
    BaseHTTPMiddleware
)

logger = logging.getLogger(__name__)


class AuditMiddleware(
    BaseHTTPMiddleware
):

    async def dispatch(
        self,
        request,
        call_next
    ):

        start_time = time.time()

        response = await call_next(
            request
        )

        process_time = round(
            time.time() - start_time,
            4
        )

        logger.info(
            {
                "method":
                    request.method,

                "path":
                    request.url.path,

                "status_code":
                    response.status_code,

                "process_time":
                    process_time
            }
        )

        return response