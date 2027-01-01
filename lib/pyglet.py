# A small stand-in for the pyglet library, for running my 2014 pyglet games in a browser (Pyodide).
# It covers only what those games use: a window with events, images, animations, text labels, sprites in
# batches, the keyboard state, the clock and music. Drawing goes to an HTML canvas; the page (index.html) supplies the canvas, the decoded
# pictures and the keyboard and mouse events through the object `pygletHost`.
import math
import os
import sys
import time
import types
import weakref

import js

try:
    from pyodide.ffi import to_js
except ImportError:      # outside a browser (tests)
    def to_js(x):
        return x

host = js.pygletHost
ctx = host.canvas.getContext('2d')
state = {'window': None, 'scheduled': [], 'running': False, 'exited': False, 'fps': 0.0, 'last_tick': None, 'buttons': 0, 'mouse': (0, 0)}


def _module(name, **members):
    module = types.ModuleType('pyglet.' + name)
    module.__dict__.update(members)
    sys.modules['pyglet.' + name] = module
    return module


# ---------------------------------------------------------------- window
class Window(object):

    def __init__(self, width=None, height=None, caption=None, resizable=False, fullscreen=False, **kwargs):
        if fullscreen or width is None or height is None:
            width, height = int(host.fullscreenWidth), int(host.fullscreenHeight)
        self.width, self.height = int(width), int(height)
        self.handlers = {}          # event name -> functions, the newest first
        host.canvas.width, host.canvas.height = self.width, self.height
        host.resized()
        state['window'] = self

    def event(self, *args):
        if len(args) == 1 and callable(args[0]):      # @window.event
            self.handlers.setdefault(args[0].__name__, []).insert(0, args[0])
            return args[0]
        name = args[0]                                 # @window.event('on_draw')

        def decorator(function):
            self.handlers.setdefault(name, []).insert(0, function)
            return function
        return decorator

    def push_handlers(self, *objects, **named):
        for name, function in named.items():
            self.handlers.setdefault(name, []).insert(0, function)
        for obj in objects:
            for name in dir(obj):
                if name.startswith('on_'):
                    self.handlers.setdefault(name, []).insert(0, getattr(obj, name))

    def dispatch(self, name, *args):
        for function in list(self.handlers.get(name, [])):
            if function(*args):                         # a handler that returns True stops the others
                return True

    def set_minimum_size(self, width, height):
        pass

    def set_size(self, width, height):
        pass

    def clear(self):
        ctx.fillStyle = '#000'
        ctx.fillRect(0, 0, self.width, self.height)

    def set_caption(self, caption):
        pass

    def set_fullscreen(self, fullscreen=True, **kwargs):
        pass

    def set_mouse_visible(self, visible=True):
        pass

    def close(self):
        exit()


_key = {'ENTER': 0xff0d, 'RETURN': 0xff0d, 'ESCAPE': 0xff1b, 'SPACE': 32, 'TAB': 0xff09, 'BACKSPACE': 0xff08,
        'LEFT': 0xff51, 'UP': 0xff52, 'RIGHT': 0xff53, 'DOWN': 0xff54, 'LSHIFT': 0xffe1, 'RSHIFT': 0xffe2,
        'LCTRL': 0xffe3, 'RCTRL': 0xffe4, 'DELETE': 0xffff}
for _letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
    _key[_letter] = ord(_letter.lower())
for _digit in '0123456789':
    _key['_' + _digit] = ord(_digit)
_codes = {'Enter': 0xff0d, 'NumpadEnter': 0xff0d, 'Escape': 0xff1b, 'Space': 32, 'Tab': 0xff09, 'Backspace': 0xff08,
          'ArrowLeft': 0xff51, 'ArrowUp': 0xff52, 'ArrowRight': 0xff53, 'ArrowDown': 0xff54, 'ShiftLeft': 0xffe1,
          'ShiftRight': 0xffe2, 'ControlLeft': 0xffe3, 'ControlRight': 0xffe4, 'Delete': 0xffff}


def _symbol(code):   # the browser's name of a key ('KeyW') -> pyglet's number for it
    if code in _codes:
        return _codes[code]
    if code.startswith('Key'):
        return ord(code[3:].lower())
    if code.startswith('Digit'):
        return ord(code[5:])
    return 0


class KeyStateHandler(dict):
    """keys[symbol] is True while that key is held down."""

    def on_key_press(self, symbol, modifiers):
        self[symbol] = True

    def on_key_release(self, symbol, modifiers):
        self[symbol] = False

    def __getitem__(self, symbol):
        return self.get(symbol, False)


window = _module('window', Window=Window)
window.key = _module('window.key', KeyStateHandler=KeyStateHandler, **_key)
window.mouse = _module('window.mouse', LEFT=1, MIDDLE=2, RIGHT=4)
_buttons = {0: 1, 1: 2, 2: 4}


# ---------------------------------------------------------------- pictures
def _to_canvas(picture):
    """A picture opened with PIL -> a canvas (or several, side by side, when it is too big for one)."""
    picture = picture.convert('RGBA')
    width, height = picture.size
    strip = width if width * height <= 4096 * 4096 and width <= 8192 else 2048
    tiles = []
    for left in range(0, width, strip):
        part = picture.crop((left, 0, min(left + strip, width), height)) if strip < width else picture
        canvas = js.document.createElement('canvas')
        canvas.width, canvas.height = part.size
        pixels = js.Uint8ClampedArray.new(to_js(part.tobytes()))
        canvas.getContext('2d').putImageData(js.ImageData.new(pixels, part.size[0], part.size[1]), 0, 0)
        tiles.append((left, part.size[0], canvas))
    return tiles


class Image(object):
    """A picture. As in pyglet, y grows upwards and (x, y) is where the picture's anchor point goes."""

    def __init__(self, bitmap, width, height, anchor_x=0, anchor_y=0, tiles=None):
        self.bitmap, self.width, self.height = bitmap, width, height
        self.anchor_x, self.anchor_y = anchor_x, anchor_y
        self.tiles = tiles or [(0, width, bitmap)]      # (left edge, width, canvas)

    def blit(self, x, y, z=0, width=None, height=None):
        win = state['window']
        fx = (width / self.width) if width else 1
        fy = (height / self.height) if height else 1
        top = win.height - (y - self.anchor_y) - self.height * fy
        for left, w, bitmap in self.tiles:
            px = x - self.anchor_x + left * fx
            if px > win.width or px + w * fx < 0:        # this part is off the screen
                continue
            if fx == 1 and fy == 1:
                ctx.drawImage(bitmap, px, top)
            else:
                ctx.drawImage(bitmap, px, top, w * fx + 0.5, self.height * fy)

    def get_transform(self, flip_x=False, flip_y=False, rotate=0):
        w, h, ax, ay = self.width, self.height, self.anchor_x, self.anchor_y
        rotate %= 360
        out_w, out_h = (h, w) if rotate in (90, 270) else (w, h)
        canvas = js.document.createElement('canvas')
        canvas.width, canvas.height = out_w, out_h
        c = canvas.getContext('2d')
        c.translate(out_w / 2, out_h / 2)
        c.rotate(rotate * math.pi / 180)                    # clockwise, as in pyglet
        c.scale(-1 if flip_x else 1, -1 if flip_y else 1)
        c.drawImage(self.bitmap, -w / 2, -h / 2)
        if flip_x:
            ax = w - ax
        if flip_y:
            ay = h - ay
        if rotate == 90:
            ax, ay = ay, w - ax
        elif rotate == 180:
            ax, ay = w - ax, h - ay
        elif rotate == 270:
            ax, ay = h - ay, ax
        return Image(canvas, out_w, out_h, ax, ay)


class Animation(object):
    """The frames of an animated GIF, each with the time it is shown."""

    def __init__(self, frames):
        self.frames = frames                               # [(Image, seconds)]
        self.length = sum(seconds for picture, seconds in frames) or 1

    def frame(self, since):
        t = (time.time() - since) % self.length
        for picture, seconds in self.frames:
            if t < seconds:
                return picture
            t -= seconds
        return self.frames[-1][0]


class Source(object):
    """A piece of music. The page plays it, if the file is there."""

    def __init__(self, name):
        self.name = name

    def play(self):
        player = Player()
        player.queue(self)
        player.play()
        return player


class Player(object):

    def __init__(self):
        self.audio = None
        self.eos_action = 'stop'
        self.playing = False

    def queue(self, source):
        self.audio = host.audio(source.name)

    def play(self):
        self.playing = True
        if self.audio is not None:
            host.play(self.audio)

    def pause(self):
        self.playing = False
        if self.audio is not None:
            self.audio.pause()

    def next(self):
        self.pause()

    def seek(self, seconds):
        if self.audio is not None:
            self.audio.currentTime = seconds

    @property
    def time(self):
        return self.audio.currentTime if self.audio is not None else 0.0

    @property
    def volume(self):
        return self.audio.volume if self.audio is not None else 1.0

    @volume.setter
    def volume(self, value):
        if self.audio is not None:
            self.audio.volume = max(0.0, min(1.0, value))


def _find(name):
    for folder in list(resource.path) + ['.']:
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return path
    raise Exception('Resource "%s" was not found on the path.' % name)


def _image(name, flip_x=False, flip_y=False, rotate=0):
    bitmap = host.image(name)            # decoded by the page beforehand, if the page did that
    if bitmap is not None:
        picture = Image(bitmap, int(bitmap.width), int(bitmap.height))
    else:                                # otherwise read the file now (it may have been made by the game itself)
        import PIL.Image
        opened = PIL.Image.open(_find(name))
        tiles = _to_canvas(opened)
        picture = Image(tiles[0][2], opened.size[0], opened.size[1], tiles=tiles)
    if flip_x or flip_y or rotate:
        picture = picture.get_transform(flip_x, flip_y, rotate)
    return picture


def _load_animation(name, file=None, decoder=None):
    import PIL.Image
    import PIL.ImageSequence
    opened = PIL.Image.open(name)
    frames = []
    for frame in PIL.ImageSequence.Iterator(opened):
        seconds = frame.info.get('duration', 100) / 1000.0
        frames.append((Image(_to_canvas(frame.copy())[0][2], opened.size[0], opened.size[1]), seconds))
    return Animation(frames)


resource = _module('resource', path=['.'], reindex=lambda: None, image=_image,
                   media=lambda name, streaming=True: Source(name))
image = _module('image', load=lambda name, file=None, decoder=None: _image(name), load_animation=_load_animation,
                Animation=Animation)
media = _module('media', Player=Player, load=lambda name, streaming=True: Source(name))


# ---------------------------------------------------------------- text
class Label(object):

    def __init__(self, text='', font_name=None, font_size=None, bold=False, italic=False,
                 color=(255, 255, 255, 255), x=0, y=0, width=None, height=None,
                 anchor_x='left', anchor_y='baseline', multiline=False, batch=None, **kwargs):
        self.text, self.font_name, self.font_size = text, font_name, font_size or 12
        self.bold, self.italic, self.color = bold, italic, color
        self.x, self.y, self.anchor_x, self.anchor_y = x, y, anchor_x, anchor_y
        self.width, self.multiline = width, multiline
        if batch is not None:
            batch.sprites.add(self)

    def _font(self):
        px = round(self.font_size * 96 / 72)               # pyglet takes sizes in points
        ctx.font = '%s%s%dpx %s' % ('italic ' if self.italic else '', 'bold ' if self.bold else '', px,
                                    ('"%s", ' % self.font_name if self.font_name else '') + 'Arial, sans-serif')
        return px

    def _lines(self):
        text = str(self.text)
        if not self.multiline:
            return [text.replace('\n', ' ')]               # a label that is not multiline shows a line break as a space
        lines = []
        for paragraph in text.split('\n'):
            line = ''
            for word in paragraph.split(' '):
                trial = (line + ' ' + word) if line else word
                if line and self.width and ctx.measureText(trial).width > self.width:
                    lines.append(line)
                    line = word
                else:
                    line = trial
            lines.append(line)
        return lines

    @property
    def content_width(self):
        self._font()
        return max(ctx.measureText(line).width for line in self._lines())

    @property
    def content_height(self):
        return len(self._lines()) * self._font() * 1.2

    def draw(self):
        r, g, b, a = (list(self.color) + [255])[:4]
        ctx.fillStyle = 'rgba(%d,%d,%d,%s)' % (r, g, b, min(a, 255) / 255)
        px = self._font()
        ctx.textAlign = {'left': 'left', 'center': 'center', 'right': 'right'}[self.anchor_x]
        ctx.textBaseline = {'baseline': 'alphabetic', 'center': 'middle', 'top': 'top', 'bottom': 'bottom'}[self.anchor_y]
        y = state['window'].height - self.y
        for line in self._lines():
            ctx.fillText(line, self.x, y)
            y += px * 1.2

    def delete(self):
        pass


text = _module('text', Label=Label)


# ---------------------------------------------------------------- sprites
class Batch(object):
    """Draws the sprites that were made for it and still exist (pyglet forgets a sprite with its last name)."""

    def __init__(self):
        self.sprites = weakref.WeakSet()

    def draw(self):
        for sprite in list(self.sprites):
            sprite.draw()


class Sprite(object):

    def __init__(self, img, x=0, y=0, blend_src=None, blend_dest=None, batch=None, group=None, **kwargs):
        self.image, self.x, self.y = img, x, y
        self.rotation, self.scale, self.opacity, self.visible = 0, 1.0, 255, True
        self.since = time.time()                           # for an animation: when it started
        self.batch = batch
        if batch is not None:
            batch.sprites.add(self)

    def _picture(self):
        return self.image.frame(self.since) if isinstance(self.image, Animation) else self.image

    def draw(self):
        if not self.visible:
            return
        picture = self._picture()
        if not self.rotation and self.scale == 1 and self.opacity >= 255:
            picture.blit(self.x, self.y)
            return
        ctx.save()
        ctx.globalAlpha = max(0, min(255, self.opacity)) / 255
        ctx.translate(self.x, state['window'].height - self.y)
        ctx.rotate(self.rotation * math.pi / 180)          # clockwise, about the picture's anchor point
        ctx.scale(self.scale, self.scale)
        ctx.drawImage(picture.bitmap, -picture.anchor_x, -(picture.height - picture.anchor_y))
        ctx.restore()

    def set_position(self, x, y):
        self.x, self.y = x, y

    @property
    def position(self):
        return self.x, self.y

    def delete(self):
        if self.batch is not None:
            self.batch.sprites.discard(self)

    @property
    def width(self):
        return self._picture().width * self.scale

    @property
    def height(self):
        return self._picture().height * self.scale


graphics = _module('graphics', Batch=Batch)
sprite = _module('sprite', Sprite=Sprite)


# ---------------------------------------------------------------- clock and main loop
class _Job(object):

    def __init__(self, function, interval, repeat, args, kwargs):
        now = time.time()
        self.function, self.interval, self.repeat, self.args, self.kwargs = function, interval, repeat, args, kwargs
        self.last, self.next = now, now + (interval or 0)


def _schedule(function, *args, **kwargs):
    state['scheduled'].append(_Job(function, None, True, args, kwargs))


def _schedule_interval(function, interval, *args, **kwargs):
    state['scheduled'].append(_Job(function, interval, True, args, kwargs))


def _schedule_once(function, delay, *args, **kwargs):
    state['scheduled'].append(_Job(function, delay, False, args, kwargs))


def _unschedule(function):
    state['scheduled'] = [job for job in state['scheduled'] if job.function != function]


class ClockDisplay(object):
    """pyglet's frames-per-second counter: a large grey number in the bottom left corner."""

    def draw(self):
        ctx.fillStyle = 'rgba(128,128,128,0.5)'
        ctx.font = 'bold 48px Arial, sans-serif'
        ctx.textAlign, ctx.textBaseline = 'left', 'alphabetic'
        ctx.fillText('%.2f' % state['fps'], 10, state['window'].height - 10)


clock = _module('clock', schedule=_schedule, schedule_interval=_schedule_interval,
                schedule_interval_soft=_schedule_interval, schedule_once=_schedule_once, unschedule=_unschedule,
                tick=lambda poll=False: 1 / 60, set_fps_limit=lambda fps: None, get_fps=lambda: state['fps'],
                ClockDisplay=ClockDisplay)


class _GL(types.ModuleType):
    """OpenGL does not exist here; calls into it do nothing."""
    __all__ = ['gl']

    def __getattr__(self, name):
        if name.startswith('__'):
            raise AttributeError(name)
        return (lambda *args, **kwargs: None) if name.startswith('gl') and name[2:3].isupper() else 0


gl = _GL('pyglet.gl')
gl.gl = gl
sys.modules['pyglet.gl'] = gl


def _run():
    state['running'] = True   # pyglet.app.run() would loop here for ever; in the browser the page calls tick()


def _exit():
    state['exited'] = True


app = _module('app', run=_run, exit=_exit)


def tick():
    """One round of pyglet's loop: input events, then the clock, then on_draw. False once the game has quit."""
    win = state['window']
    if state['exited'] or win is None:
        return False
    try:
        for event in host.takeEvents():
            kind = event[0]
            if kind == 'keydown':
                win.dispatch('on_key_press', _symbol(event[1]), 0)
            elif kind == 'keyup':
                win.dispatch('on_key_release', _symbol(event[1]), 0)
            else:
                x, y = int(event[1]), win.height - int(event[2])
                dx, dy = x - state['mouse'][0], y - state['mouse'][1]
                state['mouse'] = (x, y)
                button = _buttons.get(event[3], 0)
                try:
                    modifiers = int(event[4])   # the page may add a fifth number; 1024 marks a tap on a touch screen
                except Exception:
                    modifiers = 0
                if kind == 'mousedown':
                    state['buttons'] |= button
                    win.dispatch('on_mouse_press', x, y, button, modifiers)
                elif kind == 'mouseup':
                    state['buttons'] &= ~button
                    win.dispatch('on_mouse_release', x, y, button, modifiers)
                elif kind == 'mousemove' and state['buttons']:
                    win.dispatch('on_mouse_drag', x, y, dx, dy, state['buttons'], 0)
                elif kind == 'mousemove':
                    win.dispatch('on_mouse_motion', x, y, dx, dy)
        now = time.time()
        if state['last_tick']:
            state['fps'] = 0.9 * state['fps'] + 0.1 / max(now - state['last_tick'], 0.001)
        state['last_tick'] = now
        if 'browser_py2' in sys.modules:           # the 2015 game: its "threads" (see browser_py2.py)
            sys.modules['browser_py2'].run_threads()
        for job in list(state['scheduled']):       # as in pyglet: each job at most once per round
            if job not in state['scheduled'] or job.next > now:
                continue
            dt, job.last = now - job.last, now
            if job.repeat:
                job.next = now + (job.interval or 0)
            else:
                state['scheduled'].remove(job)
            job.function(dt, *job.args, **job.kwargs)
        win.dispatch('on_draw')
    except SystemExit:                              # the game called quit()
        state['exited'] = True
        return False
    return True
