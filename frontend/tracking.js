(function(window){
  const API_URL = "http://localhost:8000/api/events";

  function sendEvent(name, payload) {
    const consent = localStorage.getItem('tata_tracking_consent');
    if (consent !== 'granted') return;
    const body = {
      event_name: name,
      ts: new Date().toISOString(),
      url: window.location.pathname,
      user_agent: navigator.userAgent,
      payload
    };
    try {
      navigator.sendBeacon(API_URL, JSON.stringify(body));
    } catch(e) {
      fetch(API_URL, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)}).catch(()=>{});
    }
  }

  function pageView() {
    sendEvent('page_view', { title: document.title });
  }

  function clickHandler(e) {
    let el = e.target;
    while (el && !el.dataset.track) el = el.parentElement;
    if (!el) return;
    sendEvent('element_click', { id: el.id || null, track: el.dataset.track });
  }

  let mouseY = 0;
  document.addEventListener('mousemove', (e)=>{ mouseY = e.clientY; });
  function detectExitIntent() {
    if (mouseY < 10) sendEvent('exit_intent', { mouseY });
  }

  let seconds = 0;
  setInterval(()=> {
    seconds += 5;
    sendEvent('heartbeat', { seconds });
  }, 5000);

  window.TataTracker = {
    init: function(){ 
      pageView();
      document.addEventListener('click', clickHandler);
      document.addEventListener('mouseout', ()=> detectExitIntent() );
    },
    setConsent: function(granted){
      localStorage.setItem('tata_tracking_consent', granted ? 'granted' : 'denied');
    },
    trackCustom: function(name, payload){
      sendEvent(name, payload || {});
    }
  };

  if (localStorage.getItem('tata_tracking_consent') === 'granted') {
    window.TataTracker.init();
  }
})(window);
