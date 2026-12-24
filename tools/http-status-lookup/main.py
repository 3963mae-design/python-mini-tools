import argparse

CODES = {
    200: "OK", 201: "Created", 204: "No Content", 301: "Moved Permanently",
    302: "Found", 304: "Not Modified", 400: "Bad Request", 401: "Unauthorized",
    403: "Forbidden", 404: "Not Found", 409: "Conflict", 422: "Unprocessable Entity",
    429: "Too Many Requests", 500: "Internal Server Error", 502: "Bad Gateway",
    503: "Service Unavailable", 504: "Gateway Timeout",
}

def main():
    p = argparse.ArgumentParser(description="HTTP status code lookup.")
    p.add_argument("code", type=int)
    args = p.parse_args()
    print(f"{args.code}: {CODES.get(args.code, 'Unknown / non-listed status code')}")

if __name__ == "__main__":
    main()
