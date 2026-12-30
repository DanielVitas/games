// Applies the light/dark choice made on the timeline page (kept for the browser session); without one the system setting decides.
try{var t=sessionStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t);}catch(e){}
