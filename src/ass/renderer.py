import ctypes
import ctypes.util

from datetime import timedelta

_libass = ctypes.cdll.LoadLibrary(ctypes.util.find_library("ass"))
_libc = ctypes.cdll.LoadLibrary(ctypes.util.find_library("c"))


class ImageSequence(object):
    def __init__(self, renderer, head_ptr):
        self.renderer = renderer
        self.head_ptr = head_ptr

    def __iter__(self):
        cur = self.head_ptr
        while cur:
            yield cur.contents
            cur = cur.contents.next_ptr


class Image(ctypes.Structure):
    TYPE_CHARACTER = 0
    TYPE_OUTLINE = 1
    TYPE_SHADOW = 2

    @property
    def rgba(self):
        pass

    def __getitem__(self, loc):
        x, y = loc
        return ord(self.bitmap[y * self.stride + x])


Image._fields_ = [
    ("w", ctypes.c_int),
    ("h", ctypes.c_int),
    ("stride", ctypes.c_int),
    ("bitmap", ctypes.POINTER(ctypes.c_char)),
    ("color", ctypes.c_uint32),
    ("dst_x", ctypes.c_int),
    ("dst_y", ctypes.c_int),
    ("next_ptr", ctypes.POINTER(Image)),
    ("type", ctypes.c_int)
]


def _make_libass_setter(name, types):
    fun = _libass[name]
    fun.argtypes = [ctypes.c_void_p] + types

    def setter(self, v):
        pass

    return setter


def _make_libass_property(name, types):
    def getter(self):
        pass

    return property(getter, _make_libass_setter(name, types))


class Context(ctypes.Structure):
    def __new__(self):
        return _libass.ass_library_init().contents

    def __init__(self):
        self._internal_fields = {}

        self._style_overrides_buffers = []

        if not ctypes.byref(self):
            raise RuntimeError("could not initialize libass")

        self.extract_fonts = False
        self.style_overrides = []

    def __del__(self):
        _libass.ass_library_done(ctypes.byref(self))

    fonts_dir = _make_libass_property("ass_set_fonts_dir", [
        ctypes.c_char_p
    ])
    extract_fonts = _make_libass_property("ass_set_extract_fonts", [
        ctypes.c_int
    ])

    @property
    def style_overrides(self):
        pass

    @style_overrides.setter
    def style_overrides(self, xs):
        pass

    def make_renderer(self):
        """ Make a renderer instance for rendering tracks. """
        pass

    def parse_to_track(self, data, codepage="UTF-8"):
        """ Parse ASS data to a track. """
        pass

    def make_track(self):
        pass


class Renderer(ctypes.Structure):
    SHAPING_SIMPLE = 0
    SHAPING_COMPLEX = 1

    HINTING_NONE = 0
    HINTING_LIGHT = 1
    HINTING_NORMAL = 2
    HINTING_NATIVE = 3

    def _after_init(self, ctx):
        pass

    def __del__(self):
        _libass.ass_renderer_done(ctypes.byref(self))

    frame_size = _make_libass_property("ass_set_frame_size", [
        ctypes.c_int,
        ctypes.c_int
    ])
    storage_size = _make_libass_property("ass_set_storage_size", [
        ctypes.c_int,
        ctypes.c_int
    ])
    shaper = _make_libass_property("ass_set_shaper", [
        ctypes.c_int
    ])
    margins = _make_libass_property("ass_set_margins", [
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_int
    ])
    use_margins = _make_libass_property("ass_set_use_margins", [
        ctypes.c_int
    ])
    pixel_aspect = _make_libass_property("ass_set_pixel_aspect", [
        ctypes.c_double
    ])
    aspect_ratio = _make_libass_property("ass_set_aspect_ratio", [
        ctypes.c_double,
        ctypes.c_double
    ])
    font_scale = _make_libass_property("ass_set_font_scale", [
        ctypes.c_double
    ])
    hinting = _make_libass_property("ass_set_hinting", [
        ctypes.c_int
    ])
    line_spacing = _make_libass_property("ass_set_line_spacing", [
        ctypes.c_double
    ])
    line_position = _make_libass_property("ass_set_line_position", [
        ctypes.c_double
    ])

    def set_fonts(self, default_font=None, default_family=None,
                  fontconfig_config=None, update_fontconfig=None):
        pass

    def update_fonts(self):
        pass

    set_cache_limits = _make_libass_setter("ass_set_cache_limits", [
        ctypes.c_int,
        ctypes.c_int
    ])

    @staticmethod
    def timedelta_to_ms(td):
        pass

    def render_frame(self, track, now):
        pass

    def set_all_sizes(self, size):
        pass


class Style(ctypes.Structure):
    _fields_ = [
        ("name", ctypes.c_char_p),
        ("fontname", ctypes.c_char_p),
        ("fontsize", ctypes.c_double),
        ("primary_color", ctypes.c_uint32),
        ("secondary_color", ctypes.c_uint32),
        ("outline_color", ctypes.c_uint32),
        ("back_color", ctypes.c_uint32),
        ("bold", ctypes.c_int),
        ("italic", ctypes.c_int),
        ("underline", ctypes.c_int),
        ("strike_out", ctypes.c_int),
        ("scale_x", ctypes.c_double),
        ("scale_y", ctypes.c_double),
        ("spacing", ctypes.c_double),
        ("angle", ctypes.c_double),
        ("border_style", ctypes.c_int),
        ("outline", ctypes.c_double),
        ("shadow", ctypes.c_double),
        ("alignment", ctypes.c_int),
        ("margin_l", ctypes.c_int),
        ("margin_r", ctypes.c_int),
        ("margin_v", ctypes.c_int),
        ("encoding", ctypes.c_int),
        ("treat_fontname_as_pattern", ctypes.c_int),
        ("blur", ctypes.c_double),
        ("justify", ctypes.c_int)
    ]

    @staticmethod
    def numpad_align(val):
        pass

    def _after_init(self, track):
        pass

    def populate(self, style):
        pass


class Event(ctypes.Structure):
    _fields_ = [
        ("start_ms", ctypes.c_longlong),
        ("duration_ms", ctypes.c_longlong),
        ("read_order", ctypes.c_int),
        ("layer", ctypes.c_int),
        ("style_id", ctypes.c_int),
        ("name", ctypes.c_char_p),
        ("margin_l", ctypes.c_int),
        ("margin_r", ctypes.c_int),
        ("margin_v", ctypes.c_int),
        ("effect", ctypes.c_char_p),
        ("text", ctypes.c_char_p),
        ("render_priv", ctypes.c_void_p)
    ]

    def _after_init(self, track):
        pass

    @property
    def start(self):
        pass

    @start.setter
    def start(self, td):
        pass

    @property
    def duration(self):
        pass

    @duration.setter
    def duration(self, td):
        pass

    @property
    def style(self):
        pass

    @style.setter
    def style(self, v):
        # NOTE: linear time every time we want to add a style
        pass

    def populate(self, event):
        pass


class Track(ctypes.Structure):
    TYPE_UNKNOWN = 0
    TYPE_ASS = 1
    TYPE_SSA = 2

    _fields_ = [
        ("n_styles", ctypes.c_int),
        ("max_styles", ctypes.c_int),
        ("n_events", ctypes.c_int),
        ("max_events", ctypes.c_int),
        ("styles_arr", ctypes.POINTER(Style)),
        ("events_arr", ctypes.POINTER(Event)),
        ("style_format", ctypes.c_char_p),
        ("event_format", ctypes.c_char_p),
        ("track_type", ctypes.c_int),
        ("play_res_x", ctypes.c_int),
        ("play_res_y", ctypes.c_int),
        ("timer", ctypes.c_double),
        ("wrap_style", ctypes.c_int),
        ("scaled_border_and_shadow", ctypes.c_int),
        ("kerning", ctypes.c_int),
        ("language", ctypes.c_char_p),
        ("ycbcr_matrix", ctypes.c_int),
        ("default_style", ctypes.c_int),
        ("name", ctypes.c_char_p),
        ("library", ctypes.POINTER(Context)),
        ("parser_priv", ctypes.c_void_p)
    ]

    def _after_init(self, ctx):
        pass

    @property
    def styles(self):
        pass

    @property
    def events(self):
        pass

    def make_style(self):
        pass

    def make_event(self):
        pass

    def __del__(self):
        # XXX: we can't use ass_free_track because it assumes we've allocated
        #      our strings in the heap (wat), so we just free them with libc.
        _libc.free(self.styles_arr)
        _libc.free(self.events_arr)
        _libc.free(ctypes.byref(self))

    def populate(self, doc):
        """ Convert an ASS document to a track. """
        pass


_libc.free.argtypes = [ctypes.c_void_p]

_libass.ass_library_init.restype = ctypes.POINTER(Context)

_libass.ass_library_done.argtypes = [ctypes.POINTER(Context)]

_libass.ass_renderer_init.argtypes = [ctypes.POINTER(Context)]
_libass.ass_renderer_init.restype = ctypes.POINTER(Renderer)

_libass.ass_renderer_done.argtypes = [ctypes.POINTER(Renderer)]

_libass.ass_new_track.argtypes = [ctypes.POINTER(Context)]
_libass.ass_new_track.restype = ctypes.POINTER(Track)

_libass.ass_set_style_overrides.argtypes = [
    ctypes.POINTER(Context),
    ctypes.POINTER(ctypes.c_char_p)
]
_libass.ass_set_fonts.argtypes = [
    ctypes.POINTER(Renderer),
    ctypes.c_char_p,
    ctypes.c_char_p,
    ctypes.c_int,
    ctypes.c_char_p,
    ctypes.c_int
]
_libass.ass_fonts_update.argtypes = [ctypes.POINTER(Renderer)]

_libass.ass_render_frame.argtypes = [
    ctypes.POINTER(Renderer),
    ctypes.POINTER(Track),
    ctypes.c_longlong,
    ctypes.POINTER(ctypes.c_int)
]
_libass.ass_render_frame.restype = ctypes.POINTER(Image)

_libass.ass_read_memory.argtypes = [
    ctypes.POINTER(Context),
    ctypes.c_char_p,
    ctypes.c_size_t,
    ctypes.c_char_p
]
_libass.ass_read_memory.restype = ctypes.POINTER(Track)

_libass.ass_alloc_style.argtypes = [ctypes.POINTER(Track)]
_libass.ass_alloc_style.restype = ctypes.c_int

_libass.ass_alloc_event.argtypes = [ctypes.POINTER(Track)]
_libass.ass_alloc_event.restype = ctypes.c_int
