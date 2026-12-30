// Built-in avatars: name:['Label','#background','image file']. Keep the names in step with backend/utils/avatar.py.
const avatars={
  captain:['Captain America','#ffffff','captain.svg'],
  ironman:['Iron Man','#ffe3a6','iron-man.svg'],
  thor:['Thor','#1c1c1c','thor.jpg'],
  hulk:['Hulk','#e3d4f5','hulk.svg'],
  spiderman:['Spider-Man','#ffd9d9','spider-man.svg'],
  doom:['Doctor Doom','#1c1c1c','doom.jpg']
};
const defaultAvatar='doom';
const isPhoto=value=>String(value||'').startsWith('data:image/');
// Empty values and avatars that are no longer offered use the default.
function avatarName(value){
  const name=String(value||'').replace('icon:','');
  return Object.hasOwn(avatars,name)?name:defaultAvatar;
}
function avatar(value,size=''){
  if(isPhoto(value))return '<span class="avatar '+size+'"><img src="'+e(value)+'" alt=""></span>';
  const name=avatarName(value),[,color,file]=avatars[name];
  return '<span class="avatar avatar-'+name+' '+size+'" style="background:'+color+'"><img src="assets/avatars/'+file+'" alt=""></span>';
}
// Crop to a centred square and compress until it fits in one API request.
async function avatarFromFile(file){
  if(!['image/jpeg','image/png','image/webp'].includes(file.type))throw new Error('Choose a JPG, PNG or WebP image.');
  if(file.size>10*1024*1024)throw new Error('Choose an image smaller than 10 MB.');
  let image;
  try{image=await createImageBitmap(file)}catch(_){throw new Error('This image could not be read. Try another one.')}
  const canvas=document.createElement('canvas'),size=256,side=Math.min(image.width,image.height);
  canvas.width=canvas.height=size;
  const context=canvas.getContext('2d');
  context.fillStyle='#fff';context.fillRect(0,0,size,size);
  context.imageSmoothingQuality='high';
  context.drawImage(image,(image.width-side)/2,(image.height-side)/2,side,side,0,0,size,size);
  image.close();
  for(let quality=.9;quality>.1;quality-=.1){
    const result=canvas.toDataURL('image/jpeg',quality);
    if(result.length<=60000)return result;
  }
  throw new Error('This image is too detailed. Try another one.');
}
