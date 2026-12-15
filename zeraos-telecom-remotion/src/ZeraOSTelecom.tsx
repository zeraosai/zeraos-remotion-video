import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, Easing} from 'remotion';
import {scenes, AUDIO_SECONDS} from './timeline';

const CinematicFallback: React.FC<{title: string; index: number}> = ({title,index}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const drift = interpolate(frame, [0, 8*fps], [0, 90], {extrapolateRight:'clamp', easing:Easing.inOut(Easing.quad)});
  return <AbsoluteFill style={{background:'linear-gradient(125deg,#050914 0%,#101d31 48%,#05070d 100%)', overflow:'hidden'}}>
    <div style={{position:'absolute',inset:-120, transform:`translateX(${-drift}px) scale(1.08)`, backgroundImage:'radial-gradient(circle at 72% 34%,rgba(27,156,220,.23),transparent 26%),radial-gradient(circle at 25% 75%,rgba(24,89,153,.20),transparent 30%)'}}/>
    <div style={{position:'absolute',left:'8%',right:'8%',top:'15%',height:2,background:'linear-gradient(90deg,transparent,rgba(88,190,255,.6),transparent)'}}/>
    <div style={{position:'absolute',left:'8%',bottom:'12%',color:'#d9e8f5',fontFamily:'Inter,Arial,sans-serif',fontSize:76,fontWeight:600,letterSpacing:2,textShadow:'0 4px 30px #000'}}>{title}</div>
    <div style={{position:'absolute',left:'8%',bottom:'8%',color:'#69c9ff',fontFamily:'Inter,Arial,sans-serif',fontSize:24,letterSpacing:8}}>ZERO TRUST  •  VERIFIED EXECUTION  •  RESILIENT NETWORKS</div>
    <svg viewBox="0 0 3840 2160" style={{position:'absolute',inset:0,width:'100%',height:'100%',opacity:.32}}>
      {Array.from({length:18},(_,i)=><g key={i} stroke="#45b8ee" strokeWidth="3" fill="none"><path d={`M ${420+i*175} 620 L ${780+i*130} ${980+(i%4)*110} L ${1100+i*145} ${700+(i%5)*150}`} /><circle cx={420+i*175} cy="620" r="10" fill="#79d8ff"/></g>)}
    </svg>
  </AbsoluteFill>;
};

const SceneLayer: React.FC<{scene: typeof scenes[number]}> = ({scene}) => {
  const [loaded,setLoaded] = React.useState(true);
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const opacity = interpolate(frame,[0,12],[0,1],{extrapolateRight:'clamp'});
  return <AbsoluteFill style={{opacity}}>
    {loaded ? <OffthreadVideo src={staticFile(scene.asset)} muted onError={()=>setLoaded(false)} style={{width:'100%',height:'100%',objectFit:'cover'}}/> : <CinematicFallback title={scene.title} index={scene.id}/>}
    <AbsoluteFill style={{background:'linear-gradient(0deg,rgba(2,6,14,.82) 0%,rgba(2,6,14,.12) 48%,rgba(2,6,14,.22) 100%)'}}/>
    <div style={{position:'absolute',left:150,bottom:170,color:'#f2f7fc',fontFamily:'Inter,Arial,sans-serif',fontSize:52,fontWeight:600,letterSpacing:1}}>{scene.title}</div>
    <div style={{position:'absolute',left:150,bottom:112,width:230,height:5,background:'#45b8ee'}}/>
    <div style={{position:'absolute',right:150,bottom:160,color:'rgba(225,240,250,.75)',fontFamily:'Inter,Arial,sans-serif',fontSize:24,letterSpacing:5}}>ZERAOS  /  TELECOM</div>
  </AbsoluteFill>;
};

const EndLogo: React.FC = () => {
  const frame=useCurrentFrame();
  const {fps}=useVideoConfig();
  const opacity=interpolate(frame,[0,30],[0,1],{extrapolateRight:'clamp'});
  return <AbsoluteFill style={{background:'#05080e',justifyContent:'center',alignItems:'center'}}>
    <div style={{opacity,textAlign:'center',fontFamily:'Inter,Arial,sans-serif'}}>
      <div style={{fontSize:170,fontWeight:700,letterSpacing:16,color:'#f4f8fc'}}>ZeraOS</div>
      <div style={{marginTop:32,fontSize:42,letterSpacing:12,color:'#69c9ff'}}>AUTONOMOUS TELECOMMUNICATIONS</div>
      <div style={{marginTop:60,fontSize:28,letterSpacing:5,color:'#a8bacb'}}>MATHEMATICALLY VERIFIED. QUANTUM-READY. SELF-HEALING.</div>
      <div style={{margin:'70px auto 0',width:500,height:4,background:'linear-gradient(90deg,transparent,#46bfff,transparent)'}}/>
      <div style={{marginTop:45,fontSize:23,color:'#6e8297',letterSpacing:6}}>REAL-TIME AUTONOMOUS NETWORKS</div>
    </div>
    {/* Replace this text lockup with the official transparent logo file if supplied. */}
  </AbsoluteFill>;
};

export const ZeraOSTelecom: React.FC = () => {
  const {fps} = useVideoConfig();
  const totalFrames = Math.ceil(AUDIO_SECONDS*fps);
  const endStart = Math.floor(231*fps);
  return <AbsoluteFill style={{background:'#05080e'}}>
    <Audio src={staticFile('audio/voiceover.mp3')} volume={1}/>
    {scenes.map((scene,i)=>{
      const from=Math.round(scene.start*fps);
      const end=Math.min(totalFrames,Math.round(scene.end*fps));
      return <Sequence key={scene.id} from={from} durationInFrames={Math.max(1,end-from)}>
        <SceneLayer scene={scene}/>
      </Sequence>;
    })}
    <Sequence from={endStart} durationInFrames={Math.max(1,totalFrames-endStart)}>
      <EndLogo/>
    </Sequence>
  </AbsoluteFill>;
};\n