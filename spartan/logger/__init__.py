from spartan.logger.masseng import *

basefmt = "{datetime} {level:>10} - {message}"

class Unilog:
    def __init__(self, root: None | str = None, console: bool = True, fmt: str = basefmt):
        self.root = root

        self.network = Logger(root+"/network", console=console, fmt=fmt)
        self.database = Logger(root+"/database", console=console, fmt=fmt)
        self.users = Logger(root+"/users", console=console, fmt=fmt)
        self.app = Logger(root+"/app", console=console, fmt=fmt)


class Logger:
    def __init__(self, root: None | str = None, console: bool = True, fmt: str = basefmt):
        self.root = root
        self.console = console
        self.fmt = fmt

        self.engine = LogTable(root) if root else None

    def log(self, level: str, message: str) -> None:
        message = self.fmt.format(level=level, message=message, datetime=datetime.datetime.now().isoformat())

        if self.console: print(message)
        if self.engine: self.engine.write(datetime.date.today(), message)

    def trace(self, message: str) -> None:
        self.log("TRACE", message)

    def debug(self, message: str) -> None:
        self.log("DEBUG", message)

    def info(self, message: str) -> None:
        self.log("INFO", message)

    def warning(self, message: str) -> None:
        self.log("WARNING", message)

    def error(self, message: str) -> None:
        self.log("ERROR", message)

    def critical(self, message: str) -> None:
        self.log("CRITICAL", message)