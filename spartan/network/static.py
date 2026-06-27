import os
from collections.abc import Callable
from dataclasses import dataclass
from spartan.network import *
from spartan.network.contenttype import *
from spartan.pages import *
from termcolor import colored, cprint

@dataclass
class StaticResource:
    path: str
    root: str
    name: str
    cache: bool = True
    body: str = ""
    imaginary: bool = False
    contenttype: ContentType = ContentType.none
    encoding: str = "utf-8"

    def get(self):
        if self.cache or self.imaginary:
            if self.body == "":
                self.body = open(self.path, encoding=self.encoding).read()
            return self.body
        else:
            return open(self.path, encoding=self.encoding).read()

    def getContentType(self):
        if self.contenttype != ContentType.none:
            return self.contenttype
        return ContentType.from_extension(self.path.split(".")[-1])

    def setCache(self, cache: bool = True):
        self.cache = cache

    def reload(self):
        if not self.cache:
            self.body = open(self.path, encoding=self.encoding).read()

def createres(body: str):
    # noinspection PyTypeChecker
    return StaticResource(path=None, root=None, body=body, cache=False, imaginary=True, name=None, contenttype=ContentType.plain)

@dataclass
class Getter:
    name: str
    resources: any

    @property
    def body(self) -> StaticResource:
        return self.resources.getres(self.name)

    def absolute(self):
        self.resources.absolute(self.name)

    def safe(self):
        self.resources.safe(self.name)

    def default(self):
        self.resources.default(self.name)

    def vulnerable(self):
        self.resources.vulnerable(self.name)

    def getresource(self) -> StaticResource:
        return self.resources.getres(self.name)

class Right(enum.Enum):
    vulnerable = 0
    default = 1
    safe = 2
    absolute = 3

@dataclass
class Resources:
    root: str
    res: dict[str, StaticResource]
    dynamic: dict[str, Callable[[list[str]], StaticResource]]
    rights: dict[str, Right]
    encoding: str = "utf-8"

    def reload(self):
        for i in os.listdir(self.root):
            iv = "-".join(i.split(".")[:-1])
            self.res[iv] = StaticResource(path=self.root+"/"+i, root=self.root, cache=False, name=iv, encoding=self.encoding)

        for i in self.res.values():
            i.reload()

    def getres(self, name: str) -> StaticResource:
        if name.startswith("d/"):
            fname = name[2:].split("-")[0]
            return self.dynamic[fname](name.split("-")[1:])
        else:
            return self.res[name]

    def get(self, name: str) -> str:
        return self.getres(name).get()

    def getter(self, name: str):
        return Getter(name, self)

    def set(self, name, body):
        # noinspection PyTypeChecker
        self.res[name] = StaticResource(path=None, body=body, root=self.root, cache=True, imaginary=True, name=name, contenttype=ContentType.plain, encoding=self.encoding)

    def mnemonic(self, dest: str, src: str):
        self.res[dest] = self.res[src]

    def __init__(self, root: str, cache: bool = True, encoding: str = "utf-8"):
        self.root = root
        self.res = {}
        self.reload()
        self.dynamic = {}
        # noinspection PyTypeChecker
        self.rights = {None: Right.default}
        self.encoding = encoding

        self.set("errorpage", errorpage)

    def absolute(self, name: str):
        if not name: return
        self.rights[name] = Right.absolute
        print(colored(f"WARNING: {name} is marked as a source of absolutely safe data.", "red", attrs=["bold"]))

    def safe(self, name: str):
        if not name: return
        self.rights[name] = Right.safe

    def vulnerable(self, name: str):
        self.rights[name] = Right.vulnerable

    def getrights(self, name: str):
        try:
            return self.rights[name]
        except KeyError:
            return Right.default