import React from 'react';
import {Composition} from 'remotion';
import {ZeraOSTelecom} from './ZeraOSTelecom';
import {AUDIO_SECONDS, FPS} from './timeline';

export const RemotionRoot: React.FC = () => (
  <Composition
    id="ZeraOSTelecom"
    component={ZeraOSTelecom}
    durationInFrames={Math.ceil(AUDIO_SECONDS * FPS)}
    fps={FPS}
    width={3840}
    height={2160}
  />
);\n