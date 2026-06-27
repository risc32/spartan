errors = {
    # 1xx: Informational
    100: {
        "code": 100,
        "status": "Continue",
        "description": "Continue. The server has received the request headers and the client should proceed to send the request body.",
        "meaning": "Client should continue with request",
        "rfc": "RFC 7231, Section 6.2.1"
    },
    101: {
        "code": 101,
        "status": "Switching Protocols",
        "description": "Switching Protocols. The server is switching protocols as requested by the client.",
        "meaning": "Server is switching to the protocol specified in the Upgrade header",
        "rfc": "RFC 7231, Section 6.2.2"
    },
    102: {
        "code": 102,
        "status": "Processing",
        "description": "Processing. The server has received and is processing the request, but no response is available yet.",
        "meaning": "Used for long-running operations to prevent client timeout",
        "rfc": "RFC 2518 (WebDAV)"
    },
    103: {
        "code": 103,
        "status": "Early Hints",
        "description": "Early Hints. The server is likely to send a final response with the headers included in the informational response.",
        "meaning": "Allows client to start preloading resources",
        "rfc": "RFC 8297"
    },

    # 2xx: Success
    200: {
        "code": 200,
        "status": "OK",
        "description": "OK. The request has succeeded.",
        "meaning": "Standard response for successful HTTP requests",
        "rfc": "RFC 7231, Section 6.3.1"
    },
    201: {
        "code": 201,
        "status": "Created",
        "description": "Created. The request has been fulfilled and resulted in a new resource being created.",
        "meaning": "Resource was successfully created",
        "rfc": "RFC 7231, Section 6.3.2"
    },
    202: {
        "code": 202,
        "status": "Accepted",
        "description": "Accepted. The request has been accepted for processing, but processing has not been completed.",
        "meaning": "Request accepted but not yet processed",
        "rfc": "RFC 7231, Section 6.3.3"
    },
    203: {
        "code": 203,
        "status": "Non-Authoritative Information",
        "description": "Non-Authoritative Information. The server successfully processed the request but is returning information from another source.",
        "meaning": "Response is from a transforming proxy",
        "rfc": "RFC 7231, Section 6.3.4"
    },
    204: {
        "code": 204,
        "status": "No Content",
        "description": "No Content. The server successfully processed the request and is not returning any content.",
        "meaning": "Request succeeded but no response body",
        "rfc": "RFC 7231, Section 6.3.5"
    },
    205: {
        "code": 205,
        "status": "Reset Content",
        "description": "Reset Content. The server successfully processed the request and asks the client to reset the document view.",
        "meaning": "Client should reset the document that sent the request",
        "rfc": "RFC 7231, Section 6.3.6"
    },
    206: {
        "code": 206,
        "status": "Partial Content",
        "description": "Partial Content. The server is delivering only part of the resource due to a range header.",
        "meaning": "Response contains partial content as requested",
        "rfc": "RFC 7233, Section 4.1"
    },
    207: {
        "code": 207,
        "status": "Multi-Status",
        "description": "Multi-Status. The message body contains multiple status codes for different parts of the request.",
        "meaning": "Used in WebDAV for multiple operations",
        "rfc": "RFC 4918"
    },
    208: {
        "code": 208,
        "status": "Already Reported",
        "description": "Already Reported. The members of a DAV binding have already been enumerated in a previous reply.",
        "meaning": "Used in WebDAV to avoid enumerating internal members multiple times",
        "rfc": "RFC 5842"
    },
    226: {
        "code": 226,
        "status": "IM Used",
        "description": "IM Used. The server has fulfilled a GET request for the resource and the response is a representation of the result.",
        "meaning": "Delta encoding in HTTP",
        "rfc": "RFC 3229"
    },

    # 3xx: Redirection
    300: {
        "code": 300,
        "status": "Multiple Choices",
        "description": "Multiple Choices. The request has more than one possible response.",
        "meaning": "Client should choose one of the provided options",
        "rfc": "RFC 7231, Section 6.4.1"
    },
    301: {
        "code": 301,
        "status": "Moved Permanently",
        "description": "Moved Permanently. The URL of the requested resource has been changed permanently.",
        "meaning": "Resource has been permanently moved to a new URL",
        "rfc": "RFC 7231, Section 6.4.2"
    },
    302: {
        "code": 302,
        "status": "Found",
        "description": "Found. The URI of requested resource has been changed temporarily.",
        "meaning": "Resource temporarily located at different URI",
        "rfc": "RFC 7231, Section 6.4.3"
    },
    303: {
        "code": 303,
        "status": "See Other",
        "description": "See Other. The server sent this response to direct the client to get the requested resource at another URI.",
        "meaning": "Response to the request can be found under a different URI",
        "rfc": "RFC 7231, Section 6.4.4"
    },
    304: {
        "code": 304,
        "status": "Not Modified",
        "description": "Not Modified. Indicates that the resource has not been modified since the version specified.",
        "meaning": "Resource not modified (caching)",
        "rfc": "RFC 7232, Section 4.1"
    },
    305: {
        "code": 305,
        "status": "Use Proxy",
        "description": "Use Proxy. The requested resource is available only through a proxy.",
        "meaning": "Client must use the proxy specified in the Location header",
        "rfc": "RFC 7231, Section 6.4.5"
    },
    307: {
        "code": 307,
        "status": "Temporary Redirect",
        "description": "Temporary Redirect. The server sends this response to direct the client to get the requested resource at another URI.",
        "meaning": "Request should be repeated with another URI but same method",
        "rfc": "RFC 7231, Section 6.4.7"
    },
    308: {
        "code": 308,
        "status": "Permanent Redirect",
        "description": "Permanent Redirect. This means that the resource is now permanently located at another URI.",
        "meaning": "Resource permanently moved to a new URL (same method)",
        "rfc": "RFC 7538"
    },

    # 4xx: Client Errors
    400: {
        "code": 400,
        "status": "Bad Request",
        "description": "Bad Request. The server cannot or will not process the request due to an apparent client error.",
        "meaning": "Malformed request syntax, invalid request message framing, or deceptive request routing",
        "rfc": "RFC 7231, Section 6.5.1"
    },
    401: {
        "code": 401,
        "status": "Unauthorized",
        "description": "Unauthorized. The request requires user authentication.",
        "meaning": "Authentication is required and has failed or not yet been provided",
        "rfc": "RFC 7235, Section 3.1"
    },
    402: {
        "code": 402,
        "status": "Payment Required",
        "description": "Payment Required. Reserved for future use.",
        "meaning": "Originally created for digital payment systems",
        "rfc": "RFC 7231, Section 6.5.2"
    },
    403: {
        "code": 403,
        "status": "Forbidden",
        "description": "Forbidden. The server understood the request but refuses to authorize it.",
        "meaning": "Server refuses to respond to request (authorization will not help)",
        "rfc": "RFC 7231, Section 6.5.3"
    },
    404: {
        "code": 404,
        "status": "Not Found",
        "description": "Not Found. The server cannot find the requested resource.",
        "meaning": "Resource not found on server",
        "rfc": "RFC 7231, Section 6.5.4"
    },
    405: {
        "code": 405,
        "status": "Method Not Allowed",
        "description": "Method Not Allowed. The request method is not supported for the requested resource.",
        "meaning": "Method is not allowed for this resource",
        "rfc": "RFC 7231, Section 6.5.5"
    },
    406: {
        "code": 406,
        "status": "Not Acceptable",
        "description": "Not Acceptable. The server cannot produce a response matching the list of acceptable values.",
        "meaning": "Server cannot generate response matching client's Accept headers",
        "rfc": "RFC 7231, Section 6.5.6"
    },
    407: {
        "code": 407,
        "status": "Proxy Authentication Required",
        "description": "Proxy Authentication Required. The client must first authenticate itself with the proxy.",
        "meaning": "Client must authenticate with proxy first",
        "rfc": "RFC 7235, Section 3.2"
    },
    408: {
        "code": 408,
        "status": "Request Timeout",
        "description": "Request Timeout. The server timed out waiting for the request.",
        "meaning": "Server timed out waiting for request",
        "rfc": "RFC 7231, Section 6.5.7"
    },
    409: {
        "code": 409,
        "status": "Conflict",
        "description": "Conflict. The request could not be completed due to a conflict with the current state of the resource.",
        "meaning": "Request conflicts with current state of resource",
        "rfc": "RFC 7231, Section 6.5.8"
    },
    410: {
        "code": 410,
        "status": "Gone",
        "description": "Gone. The requested resource is no longer available and will not be available again.",
        "meaning": "Resource is permanently gone",
        "rfc": "RFC 7231, Section 6.5.9"
    },
    411: {
        "code": 411,
        "status": "Length Required",
        "description": "Length Required. The request did not specify the length of its content.",
        "meaning": "Content-Length header is required",
        "rfc": "RFC 7231, Section 6.5.10"
    },
    412: {
        "code": 412,
        "status": "Precondition Failed",
        "description": "Precondition Failed. The server does not meet one of the preconditions in the request headers.",
        "meaning": "Precondition in headers evaluated to false",
        "rfc": "RFC 7232, Section 4.2"
    },
    413: {
        "code": 413,
        "status": "Payload Too Large",
        "description": "Payload Too Large. The request is larger than the server is willing or able to process.",
        "meaning": "Request entity too large",
        "rfc": "RFC 7231, Section 6.5.11"
    },
    414: {
        "code": 414,
        "status": "URI Too Long",
        "description": "URI Too Long. The URI requested is longer than the server is willing to interpret.",
        "meaning": "URI too long (often due to too much data being sent as query parameters)",
        "rfc": "RFC 7231, Section 6.5.12"
    },
    415: {
        "code": 415,
        "status": "Unsupported Media Type",
        "description": "Unsupported Media Type. The request entity has a media type which the server does not support.",
        "meaning": "Unsupported media type in request",
        "rfc": "RFC 7231, Section 6.5.13"
    },
    416: {
        "code": 416,
        "status": "Range Not Satisfiable",
        "description": "Range Not Satisfiable. The client has asked for a portion of the file, but the server cannot supply that portion.",
        "meaning": "Requested range not satisfiable",
        "rfc": "RFC 7233, Section 4.4"
    },
    417: {
        "code": 417,
        "status": "Expectation Failed",
        "description": "Expectation Failed. The server cannot meet the requirements of the Expect request-header field.",
        "meaning": "Expect header cannot be met by server",
        "rfc": "RFC 7231, Section 6.5.14"
    },
    418: {
        "code": 418,
        "status": "I'm a teapot",
        "description": "I'm a teapot. The server refuses the attempt to brew coffee with a teapot.",
        "meaning": "April Fools' joke from 1998 (Hyper Text Coffee Pot Control Protocol)",
        "rfc": "RFC 2324, RFC 7168"
    },
    421: {
        "code": 421,
        "status": "Misdirected Request",
        "description": "Misdirected Request. The request was directed at a server that is not able to produce a response.",
        "meaning": "Server is not configured to produce responses for the combination of scheme and authority",
        "rfc": "RFC 7540, Section 9.1.2"
    },
    422: {
        "code": 422,
        "status": "Unprocessable Entity",
        "description": "Unprocessable Entity. The request was well-formed but was unable to be followed due to semantic errors.",
        "meaning": "WebDAV: Request contains semantic errors",
        "rfc": "RFC 4918"
    },
    423: {
        "code": 423,
        "status": "Locked",
        "description": "Locked. The resource that is being accessed is locked.",
        "meaning": "WebDAV: Resource is locked",
        "rfc": "RFC 4918"
    },
    424: {
        "code": 424,
        "status": "Failed Dependency",
        "description": "Failed Dependency. The request failed due to failure of a previous request.",
        "meaning": "WebDAV: Request failed due to failure of a previous request",
        "rfc": "RFC 4918"
    },
    425: {
        "code": 425,
        "status": "Too Early",
        "description": "Too Early. Indicates that the server is unwilling to risk processing a request that might be replayed.",
        "meaning": "Server is not willing to risk processing a request that might be replayed",
        "rfc": "RFC 8470"
    },
    426: {
        "code": 426,
        "status": "Upgrade Required",
        "description": "Upgrade Required. The client should switch to a different protocol.",
        "meaning": "Client should switch to a different protocol (e.g., TLS/1.0)",
        "rfc": "RFC 7231, Section 6.5.15"
    },
    428: {
        "code": 428,
        "status": "Precondition Required",
        "description": "Precondition Required. The origin server requires the request to be conditional.",
        "meaning": "Server requires the request to be conditional (e.g., If-Match)",
        "rfc": "RFC 6585"
    },
    429: {
        "code": 429,
        "status": "Too Many Requests",
        "description": "Too Many Requests. The user has sent too many requests in a given amount of time.",
        "meaning": "Rate limiting - too many requests from this IP",
        "rfc": "RFC 6585"
    },
    431: {
        "code": 431,
        "status": "Request Header Fields Too Large",
        "description": "Request Header Fields Too Large. The server is unwilling to process the request because its header fields are too large.",
        "meaning": "Request header fields too large",
        "rfc": "RFC 6585"
    },
    451: {
        "code": 451,
        "status": "Unavailable For Legal Reasons",
        "description": "Unavailable For Legal Reasons. The server is denying access to the resource as a consequence of a legal demand.",
        "meaning": "Resource unavailable due to legal reasons (reference to Fahrenheit 451)",
        "rfc": "RFC 7725"
    },

    # 5xx: Server Errors
    500: {
        "code": 500,
        "status": "Internal Server Error",
        "description": "Internal Server Error. The server encountered an unexpected condition that prevented it from fulfilling the request.",
        "meaning": "Generic server error message",
        "rfc": "RFC 7231, Section 6.6.1"
    },
    501: {
        "code": 501,
        "status": "Not Implemented",
        "description": "Not Implemented. The server does not support the functionality required to fulfill the request.",
        "meaning": "Server does not recognize request method or lacks ability to fulfill request",
        "rfc": "RFC 7231, Section 6.6.2"
    },
    502: {
        "code": 502,
        "status": "Bad Gateway",
        "description": "Bad Gateway. The server, while acting as a gateway or proxy, received an invalid response.",
        "meaning": "Invalid response from upstream server",
        "rfc": "RFC 7231, Section 6.6.3"
    },
    503: {
        "code": 503,
        "status": "Service Unavailable",
        "description": "Service Unavailable. The server is currently unable to handle the request due to temporary overload or maintenance.",
        "meaning": "Server is down for maintenance or overloaded",
        "rfc": "RFC 7231, Section 6.6.4"
    },
    504: {
        "code": 504,
        "status": "Gateway Timeout",
        "description": "Gateway Timeout. The server, while acting as a gateway or proxy, did not receive a timely response.",
        "meaning": "Upstream server failed to respond in time",
        "rfc": "RFC 7231, Section 6.6.5"
    },
    505: {
        "code": 505,
        "status": "HTTP Version Not Supported",
        "description": "HTTP Version Not Supported. The server does not support the HTTP protocol version used in the request.",
        "meaning": "Server does not support the HTTP protocol version",
        "rfc": "RFC 7231, Section 6.6.6"
    },
    506: {
        "code": 506,
        "status": "Variant Also Negotiates",
        "description": "Variant Also Negotiates. Transparent content negotiation for the request results in a circular reference.",
        "meaning": "Server has internal configuration error",
        "rfc": "RFC 2295"
    },
    507: {
        "code": 507,
        "status": "Insufficient Storage",
        "description": "Insufficient Storage. The server is unable to store the representation needed to complete the request.",
        "meaning": "WebDAV: Server cannot store representation needed to complete request",
        "rfc": "RFC 4918"
    },
    508: {
        "code": 508,
        "status": "Loop Detected",
        "description": "Loop Detected. The server detected an infinite loop while processing the request.",
        "meaning": "WebDAV: Infinite loop detected in request processing",
        "rfc": "RFC 5842"
    },
    510: {
        "code": 510,
        "status": "Not Extended",
        "description": "Not Extended. Further extensions to the request are required for the server to fulfill it.",
        "meaning": "Server needs extensions to fulfill request",
        "rfc": "RFC 2774"
    },
    511: {
        "code": 511,
        "status": "Network Authentication Required",
        "description": "Network Authentication Required. The client needs to authenticate to gain network access.",
        "meaning": "Client needs to authenticate to gain network access (captive portals)",
        "rfc": "RFC 6585"
    }
}

# Создайте свои исключения для четкого маппинга
class HTTPException(Exception):
    """Базовое HTTP исключение"""
    def __init__(self, message: str = None, status_code: int = None):
        self.status_code = status_code or 500
        self.message = message or "Internal Server Error"
        super().__init__(self.message)

class BadRequestError(HTTPException):
    """400 Bad Request"""
    def __init__(self, message: str = "Bad Request"):
        super().__init__(message, 400)

class UnauthorizedError(HTTPException):
    """401 Unauthorized"""
    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message, 401)

class ForbiddenError(HTTPException):
    """403 Forbidden"""
    def __init__(self, message: str = "Forbidden"):
        super().__init__(message, 403)

class NotFoundError(HTTPException):
    """404 Not Found"""
    def __init__(self, message: str = "Not Found"):
        super().__init__(message, 404)

class MethodNotAllowedError(HTTPException):
    """405 Method Not Allowed"""
    def __init__(self, message: str = "Method Not Allowed"):
        super().__init__(message, 405)

class ConflictError(HTTPException):
    """409 Conflict"""
    def __init__(self, message: str = "Conflict"):
        super().__init__(message, 409)

class ValidationError(HTTPException):
    """422 Unprocessable Entity"""
    def __init__(self, message: str = "Validation Error"):
        super().__init__(message, 422)

class RateLimitExceededError(HTTPException):
    """429 Too Many Requests"""
    def __init__(self, message: str = "Too Many Requests"):
        super().__init__(message, 429)

class InternalServerError(HTTPException):
    """500 Internal Server Error"""
    def __init__(self, message: str = "Internal Server Error"):
        super().__init__(message, 500)

class ServiceUnavailableError(HTTPException):
    """503 Service Unavailable"""
    def __init__(self, message: str = "Service Unavailable"):
        super().__init__(message, 503)

exceptions = {
    # 400 Bad Request - клиентские ошибки
    ValueError: 400,
    TypeError: 400,
    KeyError: 400,
    AttributeError: 400,
    IndexError: 400,

    # 401 Unauthorized - проблемы аутентификации
    PermissionError: 401,
    UnauthorizedError: 401,  # Если есть такой кастомный

    # 403 Forbidden - проблемы авторизации
    ForbiddenError: 403,  # Кастомное исключение

    # 404 Not Found
    NotFoundError: 404,  # Кастомное исключение

    # 405 Method Not Allowed
    MethodNotAllowedError: 405,  # Кастомное

    # 409 Conflict
    ConflictError: 409,  # Кастомное

    # 422 Unprocessable Entity (валидация)
    ValidationError: 422,  # Кастомное

    # 429 Too Many Requests
    RateLimitExceededError: 429,  # Кастомное

    # 500 Internal Server Error - серверные ошибки
    Exception: 500,
    RuntimeError: 500,
    NotImplementedError: 501,

    # Базы данных
    ConnectionError: 503,
    TimeoutError: 504,

    # SQLAlchemy/ORM
    'sqlalchemy.exc.NoResultFound': 404,
    'sqlalchemy.exc.MultipleResultsFound': 409,
    'sqlalchemy.exc.IntegrityError': 409,
    'sqlalchemy.exc.OperationalError': 503,

    # Django
    'django.core.exceptions.ValidationError': 422,
    'django.core.exceptions.PermissionDenied': 403,
    'django.core.exceptions.ObjectDoesNotExist': 404,
    'django.core.exceptions.MultipleObjectsReturned': 409,
}

def gethttpcode(exception: Exception) -> int:
    """
    Определяет HTTP код ошибки на основе исключения.

    Args:
        exception: Объект исключения

    Returns:
        HTTP status code
    """

    for k, v in exceptions.items():
        if isinstance(exception, k):
            return v

    # Проверяем по сообщению
    # error_message = str(exception).lower()
    #
    # if any(word in error_message for word in ['not found', 'does not exist', 'no such']):
    #     return 404
    # elif any(word in error_message for word in ['permission', 'unauthorized', 'forbidden']):
    #     return 403
    # elif any(word in error_message for word in ['invalid', 'bad request', 'malformed']):
    #     return 400
    # elif any(word in error_message for word in ['timeout', 'timed out']):
    #     return 504
    # elif any(word in error_message for word in ['rate limit', 'too many requests']):
    #     return 429
    # elif any(word in error_message for word in ['conflict', 'already exists', 'duplicate']):
    #     return 409
    # elif any(word in error_message for word in ['validation', 'invalid format']):
    #     return 422

    # По умолчанию
    return 500