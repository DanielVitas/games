// On-screen keys for phones and tablets: W A S D in the bottom left corner of the screen, other keys of the
// game in the bottom right. They lie over the page (and over the game, when the game fills the screen).
// Shown only on a device whose main pointer is a finger; a page address ending in ?touch shows them anywhere.
//   touchKeys([{ id: "w", label: "W", ... }, ...], (key, down) => ...)   ids w, a, s, d form the cross on the left.
window.touchKeys = function (keys, send, hold) {
  hold = hold || 150;   // a quick tap is held this many milliseconds
  const wanted = new URLSearchParams(location.search).has('touch') || matchMedia('(hover: none) and (pointer: coarse)').matches;
  if (!wanted) return;
  const style = document.createElement('style');
  style.textContent =
    '.tk{position:fixed;bottom:max(10px,env(safe-area-inset-bottom));z-index:50;display:grid;gap:6px;touch-action:none;-webkit-user-select:none;user-select:none}' +
    '.tk.l{left:max(10px,env(safe-area-inset-left));grid-template-columns:repeat(3,52px);grid-template-rows:repeat(2,52px)}' +
    '.tk.r{right:max(10px,env(safe-area-inset-right));grid-template-columns:repeat(2,auto);justify-items:end;align-items:end}' +
    '.tk button{font:600 17px/1 Inter,system-ui,sans-serif;color:#fff;background:rgba(40,44,48,.55);border:1.5px solid rgba(255,255,255,.6);border-radius:10px;' +
    'min-width:52px;height:52px;padding:0 10px;margin:0;touch-action:none;-webkit-tap-highlight-color:transparent;-webkit-touch-callout:none}' +
    '.tk button.on{background:rgba(122,180,255,.8);color:#111}' +
    'body.tkpad{padding-bottom:140px}';
  document.head.appendChild(style);
  document.body.classList.add('tkpad');
  const left = document.createElement('div'), right = document.createElement('div');
  left.className = 'tk l'; right.className = 'tk r';
  const place = { w: '1/2', a: '2/1', s: '2/2', d: '2/3' };   // row/column in the cross
  for (const key of keys) {
    const b = document.createElement('button');
    b.type = 'button'; b.tabIndex = -1; b.textContent = key.label; b.setAttribute('aria-label', key.name || key.label);
    let since = 0, timer = null;
    const down = e => {
      e.preventDefault();
      try { b.setPointerCapture(e.pointerId); } catch (x) {}
      clearTimeout(timer); timer = null;
      if (!b.classList.contains('on')) { b.classList.add('on'); since = performance.now(); send(key, true); }
    };
    const up = e => {
      if (!b.classList.contains('on') || timer) return;
      // a quick tap is held a little, because the games look at their keys only now and then
      timer = setTimeout(() => { timer = null; b.classList.remove('on'); send(key, false); }, Math.max(0, hold - (performance.now() - since)));
    };
    b.addEventListener('pointerdown', down);
    b.addEventListener('pointerup', up);
    b.addEventListener('pointercancel', up);
    b.addEventListener('contextmenu', e => e.preventDefault());
    if (place[key.id]) { b.style.gridArea = place[key.id]; left.appendChild(b); } else right.appendChild(b);
  }
  if (left.children.length) document.body.appendChild(left);
  if (right.children.length) document.body.appendChild(right);
};
