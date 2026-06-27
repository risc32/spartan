import html
import json
from dataclasses import dataclass
from xml.sax.saxutils import escape

from spartan.network.static import *


def _escape(v: str, ctype: ContentType):
    if ctype in [ContentType.html, ContentType.plain]:
        return html.escape(v)
    elif ctype == ContentType.json:
        return json.dumps(v)
    elif ctype == ContentType.xml:
        return escape(v, {"'": "&apos;", '"': "&quot;"})
    return v

def do_template(resources: Resources, res: StaticResource, right: Right = Right.default):
    ctype = res.getContentType()

    def replace(s: str, mathand) -> str:
        return re.sub(r"\{ *([\w.\\\/\-]+)(:\w*)? *}", lambda x: parameter(x.group(1), x.group(2), mathand), s, flags=re.IGNORECASE)

    def parameter(s: str, param: str, mathand) -> str:
        if param == ":escape":
            return mathand(s, rg=Right.vulnerable)
        else:
            return mathand(s)

    def handler(r: str | StaticResource, escnext=None, prr: Right = Right.default, escaped: bool = False,
                parent_absolute: bool = False) -> str:
        try:
            if isinstance(r, str): r = resources.getres(r)
        except:
            return f"{{{r}}}"
        if prr == Right.default:
            last = resources.getrights(r.name)
        else:
            last = prr
        escb = False

        if last == Right.vulnerable:
            escb = True
            escnext = True
        elif last == Right.default:
            escb = r.imaginary
        elif last == Right.safe:
            escb = False
        elif last == Right.absolute:
            escb = False
            parent_absolute = True

        toesc = False

        if not escaped:
            if last == Right.vulnerable:
                toesc = True
            elif not parent_absolute:
                if escnext is None:
                    if escb:
                        toesc = True
                else:
                    if escb and escnext:
                        toesc = True

        text = replace(r.get(), lambda x, rg = Right.default: handler(x, escnext, prr=rg, escaped=toesc, parent_absolute=parent_absolute))

        if toesc:
            text = _escape(text, ctype)

        return text

    if resources.getrights(res.name) == Right.vulnerable:
        return handler(res, prr=Right.vulnerable)
    return handler(res, prr=right)