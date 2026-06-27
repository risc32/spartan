def istuple(obj, *types):
    """
    Простая проверка без generic-тайпов.
    Проверяет значения, а не аннотации.
    """
    if not isinstance(obj, tuple):
        return False

    if len(obj) == len(types):
        return all(
            isinstance(obj[i], types[i])
            for i in range(len(obj))
        )

    return False

def parsebool(s: str):
    s = s.lower()
    if s == "true":
        return True
    elif s == "false":
        return False
    raise ValueError("string " + s + " is not a boolean value")

def is_simple(value):
    return isinstance(value, (int, float, str, bool, type(None)))

def get_all_fields(obj, prefix = "", fields: dict[str, any] = None):
    if not fields:
        fields = {}
    for i in dir(obj):
        field = getattr(obj, i)

        if callable(field):
            continue
        if is_simple(field):
            fields[prefix + i] = field
        else:
            get_all_fields(field, prefix + i + ".", fields)
    return fields

def to_spdf(obj):
    """
    Convert object to SPartan Data Format
    :param obj: object
    :return: SPDF Dict
    """
    res = {}

    allfields = get_all_fields(obj)
    return res