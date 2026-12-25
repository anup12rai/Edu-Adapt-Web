function auth(){
  state=null;
  root.innerHTML='<main class="auth"><div class="card auth-card">'+brand()+
    '<h1>'+(authMode==='login'?'Welcome back':'Create your account')+'</h1><p class="muted">Your academic planning workspace.</p>'+
    '<form id="auth-form">'+(authMode==='register'?field('Name','name','text','','required maxlength="100"'):'')+
    field('Email','email','email','','required')+field('Password','password','password','','required minlength="8" maxlength="128"')+
    '<button class="primary">'+(authMode==='login'?'Log in':'Create account')+'</button></form>'+
    '<p class="auth-switch">'+(authMode==='login'?'New to EduAdapt? ':'Already registered? ')+
    '<button class="link" data-act="switch-auth">'+(authMode==='login'?'Create account':'Log in')+'</button></p></div></main>';
}
