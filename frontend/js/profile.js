function profileView(){
  const u=app.data.user;
  return heading('Profile','Manage your name and daily study budget.')+
    '<section class="card"><form data-submit="profile">'+field('Name','name','text',u.name,'required maxlength="100"')+
    '<p class="small">'+e(u.email)+'</p>'+field('Daily study minutes','daily_minutes','number',u.daily_minutes,'required min="15" max="720"')+
    '<button class="btn">Save profile</button></form></section>'+
    '<section class="card" style="margin-top:18px"><h2>Account</h2><div class="actions" style="margin-top:12px">'+
    btn('Log out','logout','','secondary')+btn('Delete account','delete_account','','danger')+'</div></section>';
}
