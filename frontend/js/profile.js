const themes=[['light','Light','Always use the light theme.'],['dark','Dark','Always use the dark theme.'],
  ['system','System default','Match your device setting.']];
function themePreview(mode){
  const pane=tone=>'<span class="theme-pane '+tone+'"><i></i><span><b></b><b></b><b></b></span></span>';
  return '<span class="theme-preview" aria-hidden="true">'+(mode==='system'?pane('light')+pane('dark'):pane(mode))+'</span>';
}
function themeCards(){
  return '<fieldset class="theme-options"><legend class="sr-only">Theme</legend>'+themes.map(([id,label,note])=>
    '<label class="theme-card">'+themePreview(id)+'<span class="theme-label"><input type="radio" name="theme" value="'+id+'" '+
    (themeChoice===id?'checked':'')+'><span>'+label+'<span class="small">'+note+'</span></span></span></label>').join('')+'</fieldset>';
}
function avatarPicker(value){
  const photo=isPhoto(value);
  return '<div class="avatar-current">'+avatar(value,'large')+'<div><div class="actions">'+
    btn(photo?'Change photo':'Upload photo','avatar_upload')+(photo?btn('Remove photo','avatar_pick','default','secondary'):'')+'</div>'+
    '<p class="small">JPG, PNG or WebP, up to 10 MB. Photos are cropped to a square.</p></div></div>'+
    '<input type="file" id="avatar-file" accept="image/jpeg,image/png,image/webp" aria-label="Profile photo" hidden>'+
    '<h3>Or choose an avatar</h3><div class="avatar-list">'+Object.entries(avatars).map(([id,[label]])=>{
      const selected=!photo&&avatarName(value)===id;
      return '<button type="button" class="avatar-option" data-action="avatar_pick" data-id="'+id+'" title="'+label+'" aria-label="'+label+
        ' avatar" aria-pressed="'+selected+'">'+avatar('icon:'+id)+'</button>';
    }).join('')+'</div>';
}
function profileView(){
  const u=app.data.user;
  return heading('Profile','Manage your picture, appearance and daily study budget.')+
    '<div class="stack"><section class="card"><h2>Profile picture</h2><div id="avatar-picker">'+avatarPicker(u.avatar)+'</div></section>'+
    '<section class="card"><h2>Details</h2><form data-submit="profile" style="margin-top:12px">'+field('Name','name','text',u.name,'required maxlength="100"')+
    '<p class="small">'+e(u.email)+'</p>'+field('Daily study minutes','daily_minutes','number',u.daily_minutes,'required min="15" max="720"')+
    '<button class="btn">Save profile</button></form></section>'+
    '<section class="card"><h2>Theme</h2><p class="small">Saved in this browser and applied straight away.</p>'+themeCards()+'</section>'+
    '<section class="card"><h2>Account</h2><div class="actions" style="margin-top:12px">'+
    btn('Log out','logout','','secondary')+btn('Delete account','delete_account','','danger')+'</div></section></div>';
}
// Update only the pictures, so unsaved edits in the details form are kept.
async function saveAvatar(value){
  const saved=(await request('avatar',{avatar:value})).avatar;
  app.data.user.avatar=saved;
  document.querySelector('#avatar-picker').innerHTML=avatarPicker(saved);
  document.querySelector('.user-chip .avatar').outerHTML=avatar(saved);
  notify('Profile picture updated.');
}
document.addEventListener('change',async event=>{
  const input=event.target;
  if(input.name==='theme'){saveTheme(input.value);return}
  if(input.id!=='avatar-file'||!input.files.length)return;
  const file=input.files[0];
  input.value='';
  try{await saveAvatar(await avatarFromFile(file))}
  catch(error){notify(error.message)}
});
