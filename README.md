# PyHTTP – Minimal HTTP Server in Pure Python

PyHTTP is a minimal HTTP server implementation built using Python’s standard socket library.
The goal of this project is educational: to demonstrate how HTTP works at a low level without relying on frameworks like Flask or Django.

It manually handles TCP connections, parses HTTP requests, and sends raw HTTP responses.

## How It Works

1. The server binds to a specified IP and port.

2. It listens for incoming TCP connections.

3. When a client connects:

    - It reads data from the socket in chunks (4096 bytes).

    - It stops reading once it detects the end of HTTP headers (`\r\n\r\n`).

    - It parses the request using HTTPRequest.parse.

    - It sends a simple HTTP/1.0 200 OK response with "Hello" as the body.

4. The connection is closed after the response is sent.

## Running the Server

```bash
python server.py
```

By default, the server runs on:

```
0.0.0.0:8080
```

You should see a log message:

```
listening on 0.0.0.0:8080
```

## Important Implementation Notes

The server currently:

- Only reads HTTP headers (not full request bodies)

- Does not support persistent connections

- Handles one request at a time (blocking)

- Always responds with 200 OK

- It uses HTTP/1.0 for simplicity and closes the connection after each response.

## License

This project is intended for educational purposes.
You are free to modify and extend it.
