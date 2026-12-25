async function api(action,data={}){
  const res=await fetch('api.cgi',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action,data})});
  let body;
  try{body=await res.json()}catch{throw Error('The server could not be reached. Check the setup instructions.')}
  if(!res.ok){const err=Error(body.error||'Request failed.');err.status=res.status;throw err}
  return body;
}
