// Applies the light/dark choice made on the timeline page (kept for the browser session); without one the system setting decides.
try{var t=sessionStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t);}catch(e){}
function toggleTheme(){var c=document.documentElement.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');var n=c==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',n);try{sessionStorage.setItem('theme',n);}catch(e){}}
