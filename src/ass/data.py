import re
from datetime import timedelta


class Color(object):
    """ Represents a color in the ASS format.
    """
    def __init__(self, r, g, b, a=0):
        """ Made up of red, green, blue and alpha components (in that order!).
        """
        self.r = r
        self.g = g
        self.b = b
        self.a = a

    def to_int(self):
        pass

    def to_ass(self):
        """ Convert this color to a Visual Basic (ASS) color code.
        """
        pass

    @classmethod
    def from_ass(cls, v):
        """ Convert a Visual Basic (ASS) color code into an ``Color``.
        """
        pass

    def __repr__(self):
        return "{name}(r=0x{r:02x}, g=0x{g:02x}, b=0x{b:02x}, a=0x{a:02x})".format(
            name=self.__class__.__name__,
            **self.__dict__
        )


Color.WHITE = Color(255, 255, 255)
Color.RED = Color(255, 0, 0)
Color.BLACK = Color(0, 0, 0)


def _parse_int_header(s: str) -> int:
    """Parse an integer header value in all formats that libass understands.

    https://github.com/libass/libass/blob/534a5f8299c5ab3c2782856fcb843bfea47b7afc/libass/ass.c#L318
    """
    pass


class _Field(object):
    _last_creation_order = -1

    def __init__(self, name, type, default=None):
        self.name = name
        self.type = type
        self.default = default

        _Field._last_creation_order += 1
        self._creation_order = self._last_creation_order

    def __get__(self, obj, type=None):
        if obj is None:
            return self
        return obj.fields.get(self.name, self.default)

    def __set__(self, obj, v):
        obj.fields[self.name] = v

    @staticmethod
    def dump(v):
        pass

    def parse(self, v):
        pass

    @staticmethod
    def timedelta_to_ass(td):
        pass

    @staticmethod
    def timedelta_from_ass(v):
        pass


class _WithFieldMeta(type):
    def __new__(cls, name, bases, dct):
        newcls = type.__new__(cls, name, bases, dct)

        field_defs = []
        field_mappings = {}
        field_attributes = {}
        for base in bases:
            if hasattr(base, "_field_defs"):
                field_defs.extend(base._field_defs)
            if hasattr(base, "_field_mappings"):
                field_mappings.update(base._field_mappings)
            if hasattr(base, "_field_attributes"):
                field_attributes.update(base._field_attributes)

        new_field_defs = []
        for name, f in dct.items():
            if isinstance(f, _Field):
                new_field_defs.append(f)
                field_mappings[f.name] = f
                field_attributes[f.name] = name

        field_defs.extend(sorted(new_field_defs, key=lambda f: f._creation_order))
        newcls._field_defs = tuple(field_defs)
        newcls._field_mappings = field_mappings
        newcls._field_attributes = field_attributes

        newcls.DEFAULT_FIELD_ORDER = tuple(f.name for f in field_defs)
        return newcls
