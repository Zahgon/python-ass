import codecs

from .section import ScriptInfoSection, FieldSection, StylesSection, EventsSection, LineSection
from ._util import CaseInsensitiveOrderedDict

from .line import *  # noqa: F40  # re-export for compatibility

__all__ = [
    "Document",
]


def _section_property(header):
    def getter(self):
        pass

    def setter(self, value):
        pass

    return property(getter, setter)


def _info_property(field):
    def getter(self):
        pass

    def setter(self, value):
        pass

    return property(getter, setter)


class Document(object):
    """ An ASS document. """
    SCRIPT_INFO_HEADER = "Script Info"
    STYLE_SSA_HEADER = "V4 Styles"
    STYLE_ASS_HEADER = "V4+ Styles"
    EVENTS_HEADER = "Events"
    AEGISUB_PROJECT_HEADER = "Aegisub Project Garbage"
    PREFERRED_ENCODING = codecs.lookup('utf_8_sig')

    SECTIONS = CaseInsensitiveOrderedDict({
        SCRIPT_INFO_HEADER: ScriptInfoSection,
        AEGISUB_PROJECT_HEADER: FieldSection,
        STYLE_SSA_HEADER: StylesSection,
        STYLE_ASS_HEADER: StylesSection,
        EVENTS_HEADER: EventsSection,
    })

    DEFAULT_SECTION_HEADERS = [SCRIPT_INFO_HEADER,
                               STYLE_ASS_HEADER,
                               EVENTS_HEADER]

    def __init__(self):
        """ Create an empty ASS document.
        """
        self.sections = CaseInsensitiveOrderedDict(
            [(header, self.SECTIONS[header](header)) for header in self.DEFAULT_SECTION_HEADERS])

    # backwards compatibility
    script_type = _info_property("ScriptType")
    play_res_x = _info_property("PlayResX")
    play_res_y = _info_property("PlayResY")
    wrap_style = _info_property("WrapStyle")
    scaled_border_and_shadow = _info_property("ScaledBorderAndShadow")

    # backwards compatibility and convenience accessors
    info = _section_property(SCRIPT_INFO_HEADER)
    fields = info
    styles = _section_property(STYLE_ASS_HEADER)
    events = _section_property(EVENTS_HEADER)

    @classmethod
    def parse_file(cls, f):
        """ Parse an ASS document from a file object.
        """
        pass

    @classmethod
    def parse_string(cls, string):
        """ Parse an ASS document from a string.
        """
        pass

    @classmethod
    def is_preferred_encoding(cls, encoding):
        pass

    def dump_file(self, f):
        """ Dump this ASS document to a file object.
        """
        pass
