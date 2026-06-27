import ssl
import uuid
from collections.abc import Callable

from spartan.network import *
from spartan.logger import *
from spartan.database import *
from spartan.network.static import *
from spartan.template import *
from spartan.utils import *

import inspect as ins


@dataclass
class Route:
    """Class representing a route in the application"""

    def __init__(self, func, methods: list[str], template: bool = True, mainsafe: Right = Right.default,
                 needreq: bool = False, needresp: bool = False):
        self.func = func
        self.methods: list[str] = methods
        self.template = template
        self.mainsafe = mainsafe
        self.needreq = needreq
        self.needresp = needresp


@dataclass
class Context:
    """Request context containing Request and Response objects"""
    request: Request
    response: Response


class App:
    """Main Spartan application class"""

    def __init__(self,
                 appmark: str,
                 logroot: str = "logs",
                 consolelog: bool = True,
                 logformat: str = basefmt,
                 host: str = "localhost",
                 port: int = 443,
                 cors: bool = False,
                 cert: str = None,
                 resources: str = "resources",
                 autotemplate: bool = True,
                 encoding: str = "utf-8",
                 dbpath: str = "data.db"):
        """
        Initialize Spartan application

        Args:
            appmark: Unique application identifier (cannot be __name__)
            logroot: Directory for logs
            consolelog: Enable console logging
            logformat: Log format
            host: Server host
            port: Server port
            cors: Enable CORS
            cert: Path to SSL certificate
            resources: Resources directory
            autotemplate: Enable automatic templating
            encoding: Character encoding
        """
        self.appmark = appmark
        if appmark == __name__:
            raise ValueError("AppMark cannot be __name__. Use the real project name")
        if host.startswith("http"):
            raise ValueError("Host cannot be a URL. Use a website domain like example.com")

        def notfound():
            return "not found", 404

        self.routes: dict[str, Route] = {
            "notfound": Route(notfound, ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "CONNECT", "HEAD"]), }
        self.unilog = Unilog(logroot, consolelog, logformat)
        self.setup = Setup(self.unilog, self._engine, host, port, cors, encoding)
        self.setup.throw = self.throwerror
        self.log = self.unilog.app

        self.log.info("Server is starting...")

        if host != "localhost":
            if cert is None:
                cert = wvfcreatcert(host, appmark)

            ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
            ssl_context.load_cert_chain(certfile=cert[1], keyfile=cert[0])
            self.setup.server.socket = ssl_context.wrap_socket(self.setup.server.socket, server_side=True)

        self.rdir = resources

        if not os.path.exists(self.rdir):
            os.mkdir(self.rdir)
        self.resources = Resources(self.rdir, encoding=encoding)
        self.resources.dynamic["error"] = self._derror
        self.resources.res["appmark"] = createres(self.appmark)
        self.resources.res["host"] = createres(self.setup.host)
        self.resources.res["port"] = createres(str(self.setup.port))
        self.autotemplate = autotemplate
        self.middle = self.preware

        self.encoding = encoding

        add = "s"
        if host == "localhost":
            add = ""
        self.log.info("Server started on http" + add + "://" + self.setup.host + ":" + str(self.setup.port))

        self.db = SpartanDB(dbpath, self.unilog)

    def _derror(self, e: list[str]) -> StaticResource:
        """
        Generate dynamic error page

        Args:
            e: Error information list containing error code

        Returns:
            StaticResource: Rendered error page
        """
        tmp = self.strres("errorpage")
        for k, v in errors[int(e[0])].items():
            tmp = tmp.replace(f"{{{k}}}", str(v))
        tmp = tmp.replace("{appmark}", self.appmark)
        return createres(tmp)

    def content(self, resource: StaticResource):
        """
        Set content resource for the application

        Args:
            resource: StaticResource to use as content
        """
        self.resources.mnemonic("content", resource.name)

    def evolve(self, route: Route, request: Request, response: Response, params: dict[str, any]):
        """
        Process a route by executing its function and preparing response

        Args:
            route: Route object to process
            request: HTTP request
            response: HTTP response
            params: Route parameters

        Returns:
            Response: Processed HTTP response
        """
        p = ins.signature(route.func).parameters.keys()
        if "request" in p:
            params["request"] = request
        if "response" in p:
            params["response"] = response
        if "context" in p:
            params["context"] = Context(request, response)
        bod = route.func(**params)

        templated = False

        self.resources.set("reqpath", request.path)
        self.resources.set("reqmethod", request.method)
        self.resources.set("reqbody", request.body)
        self.resources.set("routefname", route.func.__name__)

        dtime = datetime.datetime.now()
        self.resources.set("year", dtime.year.__str__())
        self.resources.set("month", dtime.month.__str__())
        self.resources.set("day", dtime.day.__str__())
        self.resources.set("hour", dtime.hour.__str__())
        self.resources.set("minute", dtime.minute.__str__())
        self.resources.set("second", dtime.second.__str__())
        self.resources.set("microsecond", dtime.microsecond.__str__())
        self.resources.set("isodate", dtime.date().isoformat())
        self.resources.set("isodatetime", dtime.isoformat())
        self.resources.set("isotime", dtime.time().isoformat())

        if bod is None:
            response = self.setup.getheaders(response)
            return response
        elif type(bod) is int:
            response.status = bod
            response.body = errors[int(response.status)]
        elif istuple(bod, str, int):
            response.status = bod[1]
            response.body = bod[0]
        elif istuple(bod, StaticResource, int):
            response.status = bod[1]
            response.body = do_template(self.resources, bod[0], route.mainsafe)
            templated = True
        else:
            raise NotImplementedError("Invalid return type")

        resp2 = createres(response.body)
        resp2.contenttype = response.content_type
        if route.template and not templated: response.body = do_template(self.resources, resp2, route.mainsafe)

        self.setup.getheaders(response)
        return response

    def _engine(self, request: Request, response: Response):
        """
        Main request processing engine

        Args:
            request: HTTP request
            response: HTTP response

        Returns:
            Response: Processed response or raises NotFoundError
        """
        path = request.path
        if path.startswith("https://" + self.setup.host):
            path = path["https://" + self.setup.host:]

        if path[-1] == "/":
            path = path[:-1]

        for p, route in self.routes.items():
            if request.method in route.methods:
                mt = self.match(path, p)
                if mt is not None:
                    return self.evolve(route, request, response, mt)

        raise NotFoundError()

    def match(self, path: str, route: str):
        """
        Match request path against route pattern

        Args:
            path: Request path
            route: Route pattern

        Returns:
            dict or None: Route parameters if matched, None otherwise
        """
        pats = path.split("/")
        rous = route.split("/")

        if len(pats) != len(rous):
            return None

        params: dict[str, str | int | bool | float] = {}

        for p, r in zip(pats, rous):
            if len(r) != 0 and r[0] == "<" and r[-1] == ">":
                temproute = r[1:-1].split(":")
                if temproute[0] == "int":
                    params[temproute[1]] = int(p)
                elif temproute[0] in ["str", "string"]:
                    params[temproute[1]] = p
                elif temproute[0] in ["bool", "boolean"]:
                    params[temproute[1]] = parsebool(p)
                elif temproute[0] == "float":
                    params[temproute[1]] = float(p)
                else:
                    raise NotImplementedError("Invalid route part type \"" + temproute[0] + "\"")
            else:
                if p != r: return None

        return params

    def engine(self, eng):
        """
        Set custom request processing engine

        Args:
            eng: Custom engine function
        """
        self._engine = eng
        self.setup.engine = self._engine
        # TODO: set engine

    def route(self, path, methods=None, template=True, mainright=Right.default, needreq: bool = False,
              needresp: bool = False):
        """
        Decorator for defining routes

        Args:
            path: Route path
            methods: HTTP methods (default: ["GET"])
            template: Enable templating
            mainright: Template rendering rights
            needreq: Route needs request object
            needresp: Route needs response object

        Returns:
            function: Decorator function
        """
        if methods is None:
            methods = ["GET"]

        if path[-1] == "/":
            path = path[:-1]

        def decorator(func):
            self.routes[path] = Route(func, methods, template, mainright, needreq, needresp)

        return decorator

    def get(self, path, template=True, mainright: Right = Right.default):
        """
        Shortcut for GET routes

        Args:
            path: Route path
            template: Enable templating
            mainright: Template rendering rights

        Returns:
            function: Decorator function
        """
        return self.route(path, methods=["GET"], template=template, mainright=mainright)

    def notfound(self, func):
        """
        Set custom 404 handler

        Args:
            func: Handler function for 404 errors
        """
        self.routes["notfound"] = func

    def preware(self, func: Callable[[Request, Response], None]):
        """
        Set pre-processing middleware

        Args:
            func: Middleware function executed before request processing
        """
        self.setup.preware = func

    def postware(self, func: Callable[[Request, Response], None]):
        """
        Set post-processing middleware

        Args:
            func: Middleware function executed after request processing
        """
        self.setup.postware = func

    def res(self, name: str):
        """
        Get resource object by name

        Args:
            name: Resource name

        Returns:
            StaticResource: Resource object
        """
        return self.resources.getres(name)

    def strres(self, name: str):
        """
        Get resource content as string

        Args:
            name: Resource name

        Returns:
            str: Resource content
        """
        return self.resources.get(name)

    def reload(self):
        """
        Reload all resources from disk

        Returns:
            bool: True if successful
        """
        return self.resources.reload()

    def throwerror(self, response: Response, e: Exception):
        """
        Handle and format errors

        Args:
            response: HTTP response
            e: Exception to handle

        Returns:
            Response: Error response
        """
        response.status = gethttpcode(e)
        response.body = self.strres("d/error-" + str(response.status))
        response.content_type = ContentType.html
        self.setup.getheaders(response)
        return response

    def onerror(self, func):
        """
        Set custom error handler

        Args:
            func: Custom error handler function
        """
        self.setup.errorhandler = func

    def getter(self, name: str):
        """
        Get resource value by name

        Args:
            name: Resource name

        Returns:
            str: Resource value
        """
        return self.resources.getter(name)

    def serve(self):
        """Start the server and begin accepting requests"""
        self.setup.serve()

    def dynamic(self, func: Callable[[list[str]], StaticResource]):
        """
        Register dynamic resource generator

        Args:
            func: Function that generates dynamic resources
        """
        self.resources.dynamic[func.__name__] = func

    def setres(self, body: str, name: str = uuid.uuid4().__str__(), rights: Right = Right.default):
        """
        Create and set an imaginary resource

        Args:
            body: Resource content
            name: Resource name (default: UUID)
            rights: Resource access rights

        Returns:
            StaticResource: Created resource object
        """
        self.resources.set(name, body)
        if rights == Right.absolute:
            self.resources.absolute(name)
            self.log.warning("the imaginary resource is marked absolute")
            return self.resources.getres(name)
        elif rights == Right.safe:
            self.resources.safe(name)
            self.log.warning("the imaginary resource is marked safe")
            return self.resources.getres(name)
        self.resources.rights[name] = rights
        return self.resources.getres(name)