import fs from 'node:fs/promises'
import path from 'node:path'
import {ensure,run,root} from './operator.mjs'
import {concatenate,videoInfo} from './recorder.mjs'

const roleNames={platform:'Platform-Administrator',organisationAdmin:'Organisation-Administrator',
  receptionist:'Receptionist',doctorA:'Doctor',doctorB:'Doctor',unrelatedDoctor:'Doctor',patient:'Patient'}
const budgets=[['UC-01',8],['UC-02',27],['UC-03',20],['UC-04',10],['UC-05',15],['UC-06',20],['UC-07',20]]
const labels={
  en:{'UC-01':'Platform and clinic administration','UC-02':'Availability, registration, booking and check-in',
    'UC-03':'Structured consultation and immutable finalisation','UC-04':'Private document — actual security scan state',
    'UC-05':'Private doctor-to-doctor communication','UC-06':'Selected sharing with explicit scope and consent',
    'UC-07':'Revocation and verified protected-read denial'},
  fr:{'UC-01':'Administration de la plateforme et de la clinique','UC-02':'Disponibilités, inscription, rendez-vous et accueil',
    'UC-03':'Consultation structurée et finalisation immuable','UC-04':'Document privé — état réel du contrôle de sécurité',
    'UC-05':'Communication privée entre médecins','UC-06':'Partage ciblé avec périmètre et consentement explicites',
    'UC-07':"Révocation et vérification du refus d’accès"},
}
const escapeFilter=file=>file.replaceAll('\\','/').replaceAll(':','\\:').replaceAll("'","\\'")
export function presentationFilter(seconds,duration,textFile) {
  return `setpts=${(seconds/duration).toFixed(9)}*PTS,fps=25,tpad=stop_mode=clone:stop_duration=2,trim=duration=${seconds},`+
    `drawbox=x=0:y=ih-90:w=iw:h=90:color=black@0.72:t=fill,`+
    `drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':textfile='${escapeFilter(textFile)}':fontcolor=white:fontsize=25:x=32:y=h-58`
}
export async function assemble(directory,receipt) {
  const videoDirectory=path.join(directory,'video')
  await fs.mkdir(videoDirectory,{recursive:true})
  const all=[],roles={},roleImages={}
  for(const chapter of receipt.chapters) {
    const complete=['VERIFIED','OBSERVED_WITH_LIMITATION'].includes(chapter.status)
    const steps=chapter.steps.filter(step=>step.status==='RECORDED')
    if(!steps.length)continue
    for(const step of steps) {
      const file=path.join(directory,step.video)
      all.push(file)
      const role=roleNames[step.actor]
      ensure(role,'Unexpected recording actor.')
      ;(roles[role]??=[]).push(file)
      if(!roleImages[role]||chapter.id==='UC-03'&&role==='Doctor')roleImages[role]=step
    }
    chapter.video=`video/${chapter.id}${complete?'':'-Partial'}.mp4`
    chapter.videoInfo=await concatenate(steps.map(step=>path.join(directory,step.video)),path.join(directory,chapter.video))
    const preferred=chapter.id==='UC-07'?steps.find(step=>step.actor==='doctorB'):
      chapter.id==='UC-08'?steps.find(step=>step.label.startsWith('Request an appointment')):steps.at(-1)
    chapter.screenshot='screenshots/'+chapter.id+'.png'
    await fs.copyFile(path.join(directory,(preferred||steps.at(-1)).screenshot),path.join(directory,chapter.screenshot),fs.constants.COPYFILE_EXCL)
  }
  receipt.roleVideos=[]
  receipt.roleScreenshots=[]
  for(const [role,files] of Object.entries(roles)) {
    const file='video/'+role+'.mp4'
    receipt.roleVideos.push({role,file,...await concatenate(files,path.join(directory,file))})
    const image='screenshots/Role-'+role+'.png'
    await fs.copyFile(path.join(directory,roleImages[role].screenshot),path.join(directory,image),fs.constants.COPYFILE_EXCL)
    receipt.roleScreenshots.push({role,file:image,capturedAt:roleImages[role].finishedAt})
  }
  receipt.allUserTypesCaptured=['Platform-Administrator','Organisation-Administrator','Receptionist','Doctor','Patient'].every(role=>roles[role]?.length)
  receipt.allUseCasesCaptured=receipt.chapters.length===8&&receipt.chapters.every(chapter=>
    ['VERIFIED','OBSERVED_WITH_LIMITATION'].includes(chapter.status)&&chapter.video&&chapter.screenshot)
  if(all.length) {
    const file='video/Sahha_Use_Cases_'+(receipt.allUseCasesCaptured?'Complete':'Partial')+'.mp4'
    receipt.completeVideo={file,...await concatenate(all,path.join(directory,file))}
  }
  if(!receipt.allUseCasesCaptured)return
  receipt.presentationVideos={}
  for(const language of ['en','fr']) {
    const parts=[]
    for(const [id,seconds] of budgets) {
      const chapter=receipt.chapters.find(item=>item.id===id)
      const input=path.join(directory,chapter.video)
      const duration=chapter.videoInfo.durationSeconds
      const textFile=path.join(videoDirectory,`${language}-${id}.txt`)
      const title=labels[language][id]+(chapter.limitation
        ? language==='en'?' — scan pending; download remains blocked':' — analyse en attente ; téléchargement bloqué':'')
      await fs.writeFile(textFile,title+'\n','utf8')
      const target=path.join(videoDirectory,`${language}-${id}-edit.mp4`)
      const filter=presentationFilter(seconds,duration,textFile)
      await run('ffmpeg',['-hide_banner','-loglevel','error','-nostdin','-i',input,'-vf',filter,
        '-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',target],
        {timeout:180000,label:'Presentation video edit '+language+' '+id})
      parts.push(target)
    }
    const file=`video/Sahha_Demo_120s_${language.toUpperCase()}.mp4`
    const info=await concatenate(parts,path.join(directory,file))
    ensure(Math.abs(info.durationSeconds-120)<0.2,'Presentation edit does not meet the two-minute budget.')
    receipt.presentationVideos[language]={file,...info,narration:'SILENT_WITH_TRANSLATED_CAPTIONS',editedFromGenuineFootage:true}
  }
  // The source decks remain intact. New copies link their bundled MP4, avoiding
  // unverified embedded-player structures in the user's previously repaired files.
  await fs.writeFile(path.join(directory,'walkthrough.json'),JSON.stringify(receipt,null,2)+'\n')
  await run('python',['-B',path.join(root,'scripts/add_cloud_capture_to_presentations.py'),directory],
    {timeout:60000,label:'PowerPoint media copies and package validation'})
  const copies=JSON.parse(await fs.readFile(path.join(directory,'presentation-media-validation.json'),'utf8'))
  receipt.presentationCopies=copies.map(item=>path.basename(item.file))
}
