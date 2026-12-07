import React from "react";
import { Composition } from "remotion";
import { OceanosShort, OCEANOS_FRAMES } from "./videos/oceanos/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="OceanosShort" component={OceanosShort} durationInFrames={OCEANOS_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
