import logging
from logging import Logger
from pathlib import Path
import socket


from http_parser import HTTPRequest, HTTPResponse, HTTPCodes

DEFAULT_PORT = 8080
BIND_IP = "0.0.0.0"


class ServerSocket:
    def __init__(self, sockfd: socket.socket, server_dir: Path, logger: Logger) -> None:
        self.sockfd = sockfd
        self.logger = logger
        self.path = server_dir

    def handle_request(self, client_socket: socket.socket):
        request_data = b""

        while 1:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            request_data += chunk
            if b"\r\n\r\n" in request_data:
                break

        http_request = HTTPRequest.parse(request_data.decode("utf-8"))
        self.logger.info(http_request)

        response = HTTPResponse("HTTP/1.0", 200, "OK", {"Server": "pyhttp"}, "Hello")

        client_socket.sendall(response.to_wire().encode())
        client_socket.close()

    def serve(self, bind_ip: str, bind_port: int = 8080):
        self.sockfd.bind((bind_ip, bind_port))
        self.sockfd.listen()

        self.logger.info("listening on %s:%d", bind_ip, bind_port)

        try:
            while 1:
                client_sockfd, client_address = self.sockfd.accept()
                logger.info(
                    "accepted connection from %s:%d",
                    client_address[0],
                    client_address[1],
                )

                # t = threading.Thread(target=self.handle_request, args=(client_sockfd,))
                # t.start()
                self.handle_request(client_sockfd)

        except Exception as e:
            self.logger.error(e)
        except KeyboardInterrupt:
            self.close()

    def close(self):
        self.sockfd.close()


# server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# server_socket.bind((BIND_IP, DEFAULT_PORT))

logger = logging.getLogger("pyhttp")

handler = logging.StreamHandler()
handler.setFormatter(
    logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
)

logger.addHandler(handler)
logger.setLevel(logging.INFO)

logger.info("Hello")

sockfd = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server = ServerSocket(sockfd, Path("./static"), logger)
server.serve(BIND_IP, DEFAULT_PORT)
