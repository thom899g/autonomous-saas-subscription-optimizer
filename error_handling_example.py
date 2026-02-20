def handle_error(response):
    if response.status_code == 401:
        raise UnauthorizedError("