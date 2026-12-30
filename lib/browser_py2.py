# Python 2 behaviour that the 2015 game relies on, for the Python 3 that runs in a browser.
import time


def div(a, b):
    """a / b as in Python 2: whole numbers divide to a whole number."""
    if isinstance(a, int) and isinstance(b, int):
        return a // b
    return a / b


# The game starts about twenty threads; each is a loop with time.sleep() in it. A browser tab has one thread,
# so in the converted copy every such sleep is a `yield`, and the page's main loop wakes each "thread" when
# its sleep is over (run_threads below, called from tick() in pyglet.py; the yields are put in by convert.py).
threads = []


def start_new_thread(function, args=(), kwargs={}):
    generator = function(*args, **kwargs)
    if hasattr(generator, '__next__'):
        threads.append({'next': time.time(), 'generator': generator, 'slept': False})
    return len(threads)


def run_threads():
    now = time.time()
    for thread in list(threads):
        if thread['next'] > now:
            continue
        try:
            while True:
                pause = next(thread['generator'])
                if pause is not None:            # time.sleep(pause)
                    thread['slept'] = True
                    thread['next'] = now + pause
                    break
                if not thread['slept']:          # a round of its loop without any sleep: wait for the next frame
                    thread['next'] = now + 0.01
                    break
                thread['slept'] = False          # start of the next round after a sleep: carry straight on
        except StopIteration:
            threads.remove(thread)
