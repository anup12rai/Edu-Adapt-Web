async function request(action, data = {}) {
  let response;
  try {
    response = await fetch('api.cgi', {
      method: 'POST', credentials: 'same-origin',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({action, data})
    });
  } catch (_) {
    throw new Error('Cannot reach EduAdapt. Start the application server and reload.');
  }
  let result;
  try { result = await response.json(); }
  catch (_) { throw new Error('The server returned an invalid response. Check the server console.'); }
  if (!response.ok) {
    const error = new Error(result.error || 'The request failed.');
    error.status = response.status;
    throw error;
  }
  return result;
}
