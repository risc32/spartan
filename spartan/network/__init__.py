import re
from ssl import SSLSocket

from spartan.logger import *
from spartan.network.handler import *
from spartan.network.certif import *
from spartan.network.errors import *

class Setup:
    def __init__(self, log: Unilog, engine, host: str, port: int, cors: bool, encoding: str):
        self.log = log.network
        self.host = host
        self.port = port
        self.cors = cors
        self.engine = engine
        self.preware = self.zeroware
        self.postware = self.zeroware
        self.encoding = encoding
        self.server = HTTPServer((self.host, self.port), self.gethandler())
        self.throw = self.zerothrow
        self.errorhandler = self.zerothrow

    def zerothrow(self, response: Response, e: Exception):
        raise e

    def setengine(self, engine):
        pass

    def zeroware(self, request: Request, response: Response):
        pass

    def gethandler(self):
        return createhandler(self.middleprov, self.encoding)

    def serve(self):
        #self.server.RequestHandlerClass
        self.server.serve_forever()

    def middleprov(self, request: Request):
        # noinspection PyTypeChecker
        response = Response(None, None, {}, ContentType.html)
        try:
            self.preware(request, response)
            self.engine(request, response)
            self.postware(request, response)
            if response.status is not None:
                self.log.info(f"{response.status} {errors[response.status]['status']} {request.path}")
        except Exception as e:
            try:
                self.errorhandler(response, e)
            except:
                self.throw(response, e)

            if response.status is None:
                response.status = gethttpcode(e)
            self.log.error(f"{response.status} {errors[response.status]['status']} '{e}' {request.path}")

        return response

    def getheaders(self, resp: Response):
        if "Content-Type" not in resp.headers:
            resp.headers["Content-Type"] = resp.content_type.value
            resp.headers["Content-Type"] += "; charset="+self.encoding

        if "Content-Length" not in resp.headers:
            if resp.body is None:
                resp.headers["Content-Length"] = "0"
            else :
                resp.headers['Content-Length'] = str(len(resp.body.encode(self.encoding)))

        if self.cors:
            if "Access-Control-Allow-Origin" not in resp.headers:
                resp.headers["Access-Control-Allow-Origin"] = "*"
            if "Access-Control-Allow-Headers" not in resp.headers:
                resp.headers["Access-Control-Allow-Headers"] = "*"
            if "Access-Control-Allow-Methods" not in resp.headers:
                resp.headers["Access-Control-Allow-Methods"] = "*"

        if "X-Content-Type-options" not in resp.headers:
            resp.headers["X-Content-Type-options"] = "nosniff"
        if "X-Frame-options" not in resp.headers:
            resp.headers["X-Frame-options"] = "DENY"
        if "X-XSS-Protection" not in resp.headers:
            resp.headers["X-XSS-Protection"] = "1; mode=block"
        if "Referrer-Policy" not in resp.headers:
            resp.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

        return resp