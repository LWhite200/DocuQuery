from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception
)


def is_temporary_error(error):

    # Retry basic network and timeout failures.
    if isinstance(error, (TimeoutError, ConnectionError)):
        return True

    # Gemini API errors commonly expose an HTTP status code.
    status = getattr(error, "code", None)

    return status in (429, 500, 502, 503, 504)


# Shared retry configuration.
retry_gemini = retry(

    retry=retry_if_exception(is_temporary_error),

    wait=wait_exponential(
        multiplier=1,
        min=1,
        max=8
    ),

    stop=stop_after_attempt(3),

    reraise=True
)
