from dataclasses import dataclass
from enum import StrEnum


@dataclass
class HTTPRequest:
    """
    Represents a HTTP request.

    Refer to: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages#http_requests>
    """

    method: str
    path: str
    version: str
    tags: dict[str, str]
    body: str

    @classmethod
    def parse(cls, request: str) -> "HTTPRequest":
        lines = request.split("\r\n")
        method, path, version = tuple(lines[0].split(" "))
        tags = {}
        for i, line in enumerate(lines[1:]):
            if not line:
                body = "".join(lines[i:])
                break

            items = line.split(":")
            tags[items[0]] = items[1]

        return cls(method, path, version, tags, body)  # type: ignore


@dataclass
class HTTPResponse:
    """
    Represents a HTTP response.

    Refer to: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages#http_responses>
    """

    version: str
    status_code: int
    status_phrase: str
    tags: dict[str, str]
    body: str | None = None

    def to_wire(self) -> str:
        http_reponse = ""
        http_reponse += f"{self.version} {self.status_code} {self.status_phrase}\r\n"
        for key, val in self.tags.items():
            http_reponse += f"{key}: {val}\r\n"
        http_reponse += "\r\n"
        if self.body:
            http_reponse += self.body
        return http_reponse


class HTTPCodes(StrEnum):
    OK = "200 OK"
    CREATED = "201 Created"
    ACCEPTED = "202 Accepted"
    NO_CONTENT = "204 No Content"
    BAD_REQUEST = "400 Bad Request"
    UNAUTHORIZED = "401 Unauthorized"
    FORBIDDEN = "403 Forbidden"
    NOT_FOUND = "404 Not Found"
    METHOD_NOT_ALLOWED = "405 Method Not Allowed"
    INTERNAL_SERVER_ERROR = "500 Internal Server Error"
    NOT_IMPLEMENTED = "501 Not Implemented"
    BAD_GATEWAY = "502 Bad Gateway"
    SERVICE_UNAVAILABLE = "503 Service Unavailable"
