# A small stand-in for the pyglet library, for running my 2014 pyglet games in a browser (Pyodide).
# It covers only what those games use: a window with events, images, text labels, sprites in batches, the
# clock and music. Drawing goes to an HTML canvas; the page (index.html) supplies the canvas, the decoded
# pictures and the keyboard and mouse events through the object `pygletHost`.
import sys
import time
import types
import weakref

import js

host = js.pygletHost
ctx = host.canvas.getContext('2d')
state = {'window': None, 'scheduled': [], 'running': False, 'exited': False}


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
        self.handlers = {}
        host.canvas.width, host.canvas.height = self.width, self.height
        host.resized()
        state['window'] = self

    def event(self, *args):
        if len(args) == 1 and callable(args[0]):      # @window.event
            self.handlers[args[0].__name__] = args[0]
            return args[0]
        name = args[0]                                 # @window.event('on_draw')

        def decorator(function):
            self.handlers[name] = function
            return function
        return decorator

    def push_handlers(self, *objects, **named):
        self.handlers.update(named)
        for obj in objects:
            for name in dir(obj):
                if name.startswith('on_'):
                    self.handlers[name] = getattr(obj, name)

    def dispatch(self, name, *args):
        if name in self.handlers:
            return self.handlers[name](*args)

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


window = _module('window', Window=Window)
window.key = _module('window.key', **_key)
window.mouse = _module('window.mouse', LEFT=1, MIDDLE=2, RIGHT=4)
_buttons = {0: 1, 1: 2, 2: 4}


# ---------------------------------------------------------------- pictures
class Image(object):
    """A picture. As in pyglet, y grows upwards and (x, y) is where the picture's anchor point goes."""

    def __init__(self, bitmap, width, height, anchor_x=0, anchor_y=0):
        self.bitmap, self.width, self.height = bitmap, width, height
        self.anchor_x, self.anchor_y = anchor_x, anchor_y

    def blit(self, x, y, z=0):
        ctx.drawImage(self.bitmap, x - self.anchor_x, state['window'].height - (y - self.anchor_y) - self.height)

    def get_transform(self, flip_x=False, flip_y=False, rotate=0):
        w, h, ax, ay = self.width, self.height, self.anchor_x, self.anchor_y
        rotate %= 360
        out_w, out_h = (h, w) if rotate in (90, 270) else (w, h)
        canvas = js.document.createElement('canvas')
        canvas.width, canvas.height = out_w, out_h
        c = canvas.getContext('2d')
        c.translate(out_w / 2, out_h / 2)
        c.rotate(rotate * 3.141592653589793 / 180)          # clockwise, as in pyglet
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

    def queue(self, source):
        self.audio = host.audio(source.name)

    def play(self):
        if self.audio is not None:
            host.play(self.audio)

    def pause(self):
        if self.audio is not None:
            self.audio.pause()

    def seek(self, seconds):
        if self.audio is not None:
            self.audio.currentTime = seconds

    @property
    def volume(self):
        return self.audio.volume if self.audio is not None else 1.0

    @volume.setter
    def volume(self, value):
        if self.audio is not None:
            self.audio.volume = max(0.0, min(1.0, value))


def _image(name, flip_x=False, flip_y=False, rotate=0):
    bitmap = host.image(name)
    if bitmap is None:
        raise Exception('Resource "%s" was not found on the path.' % name)
    picture = Image(bitmap, int(bitmap.width), int(bitmap.height))
    if flip_x or flip_y or rotate:
        picture = picture.get_transform(flip_x, flip_y, rotate)
    return picture


resource = _module('resource', path=['.'], reindex=lambda: None, image=_image,
                   media=lambda name, streaming=True: Source(name))
image = _module('image', load=lambda name, file=None, decoder=None: _image(name))
media = _module('media', Player=Player, load=lambda name, streaming=True: Source(name))


# ---------------------------------------------------------------- text
class Label(object):

    def __init__(self, text='', font_name=None, font_size=None, bold=False, italic=False,
                 color=(255, 255, 255, 255), x=0, y=0, width=None, height=None,
                 anchor_x='left', anchor_y='baseline', **kwargs):
        self.text, self.font_name, self.font_size = text, font_name, font_size or 12
        self.bold, self.italic, self.color = bold, italic, color
        self.x, self.y, self.anchor_x, self.anchor_y = x, y, anchor_x, anchor_y

    def draw(self):
        r, g, b, a = (list(self.color) + [255])[:4]
        ctx.fillStyle = 'rgba(%d,%d,%d,%s)' % (r, g, b, min(a, 255) / 255)
        ctx.font = '%s%s%dpx %s' % ('italic ' if self.italic else '', 'bold ' if self.bold else '',
                                    round(self.font_size * 96 / 72),      # pyglet takes sizes in points
                                    ('"%s", ' % self.font_name if self.font_name else '') + 'Arial, sans-serif')
        ctx.textAlign = {'left': 'left', 'center': 'center', 'right': 'right'}[self.anchor_x]
        ctx.textBaseline = {'baseline': 'alphabetic', 'center': 'middle', 'top': 'top', 'bottom': 'bottom'}[self.anchor_y]
        # a label that is not multiline shows a line break as a space
        ctx.fillText(self.text.replace('\n', ' '), self.x, state['window'].height - self.y)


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

    def __init__(self, img, x=0, y=0, batch=None, group=None, **kwargs):
        self.image, self.x, self.y = img, x, y
        self.visible = True
        self.batch = batch
        if batch is not None:
            batch.sprites.add(self)

    def draw(self):
        if self.visible:
            self.image.blit(self.x, self.y)

    def delete(self):
        if self.batch is not None:
            self.batch.sprites.discard(self)

    @property
    def width(self):
        return self.image.width

    @property
    def height(self):
        return self.image.height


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


clock = _module('clock', schedule=_schedule, schedule_interval=_schedule_interval,
                schedule_interval_soft=_schedule_interval, schedule_once=_schedule_once, unschedule=_unschedule)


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
            elif kind == 'mousedown':
                win.dispatch('on_mouse_press', int(event[1]), win.height - int(event[2]), _buttons.get(event[3], 0), 0)
            elif kind == 'mouseup':
                win.dispatch('on_mouse_release', int(event[1]), win.height - int(event[2]), _buttons.get(event[3], 0), 0)
            elif kind == 'mousemove':
                win.dispatch('on_mouse_motion', int(event[1]), win.height - int(event[2]), 0, 0)
        now = time.time()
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
