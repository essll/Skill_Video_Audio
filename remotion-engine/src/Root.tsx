import React from "react";
import { Composition } from "remotion";
import { Reel, ReelProps, getSceneDurationFrames } from "./Reel";

const defaultProps: ReelProps = {
  width: 1080,
  height: 1920,
  fps: 30,
  style: "default",
  scenes: [
    {
      title: "Sample Scene",
      text: "Remotion video frame renderer",
      bg_color: "#0F172A",
      text_color: "#F8FAFC",
      durationFrames: 60,
    },
  ],
};

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Reel"
      component={Reel}
      durationInFrames={60}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={defaultProps}
      calculateMetadata={({ props }) => {
        const width = props.width || 1080;
        const height = props.height || 1920;
        const fps = props.fps || 30;
        const scenes = Array.isArray(props.scenes) ? props.scenes : [];
        const totalFrames = scenes.reduce(
          (acc, scene) => acc + getSceneDurationFrames(scene, fps),
          0
        );
        return {
          width,
          height,
          fps,
          durationInFrames: Math.max(1, totalFrames),
        };
      }}
    />
  );
};
