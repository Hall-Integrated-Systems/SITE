(() => {
  const studioOrigins = ['https://studio.hallintegratedsystems.com', 'https://shop.hallintegratedsystems.com', 'https://studio.unruled.works'];
  if (window.parent === window) return;
  let handled = false;
  window.addEventListener('message', async event => {
    if (!studioOrigins.includes(event.origin) || event.source !== window.parent || handled || event.data?.type !== 'his-studio-contact-send') return;
    handled = true;
    const { name, email, subject, message } = event.data;
    const respond = (ok) => window.parent.postMessage({ type: 'his-studio-contact-result', ok }, event.origin);
    try {
      const response = await fetch('https://his-contact-api-d1378abe.azurewebsites.net/api/contact', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ name, email, subject, message, _honey: '' })
      });
      const result = await response.json();
      respond(response.ok && result.ok === true);
    } catch { respond(false); }
  });
  for (const origin of studioOrigins) window.parent.postMessage({ type: 'his-studio-contact-ready' }, origin);
})();
