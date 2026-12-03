import React from "react";
import {
  AbsoluteFill,
  Sequence,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

export type ReelStyle = "default" | "flat-vector" | "variety-captions";

export interface SceneProp {
  title?: string;
  text?: string;
  bg_color?: string;
  text_color?: string;
  durationFrames?: number;
  durationSeconds?: number;
}

export interface ReelProps {
  width: number;
  height: number;
  fps: number;
  style?: ReelStyle;
  scenes: SceneProp[];
}

export function getSceneDurationFrames(scene: SceneProp, fps: number): number {
  if (
    typeof scene.durationFrames === "number" &&
    Number.isFinite(scene.durationFrames) &&
    scene.durationFrames > 0
  ) {
    return Math.round(scene.durationFrames);
  }
  if (
    typeof scene.durationSeconds === "number" &&
    Number.isFinite(scene.durationSeconds) &&
    scene.durationSeconds > 0
  ) {
    return Math.max(1, Math.round(scene.durationSeconds * fps));
  }
  return Math.max(1, Math.round(2.5 * fps));
}

function isCodeLike(text: string): boolean {
  return /[#{}();<>]|std::|cout|int |if\s*\(|else\s*\{/.test(text);
}

const SceneView: React.FC<{ scene: SceneProp; styleName: ReelStyle }> = ({
  scene,
  styleName,
}) => {
  const frame = useCurrentFrame();
  const { width, height, fps } = useVideoConfig();

  const bgColor = scene.bg_color || "#111827";
  const textColor = scene.text_color || "#FFFFFF";
  const title = (scene.title || "").trim();
  const body = (scene.text || "").trim();

  const titleSize = Math.max(36, Math.floor(width * 0.055));
  const bodySize = Math.max(28, Math.floor(width * 0.036));

  const fadeFrames = Math.max(1, Math.round(fps * 0.35));
  const titleOpacity = interpolate(frame, [0, fadeFrames], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const bodyOpacity = interpolate(
    frame,
    [Math.round(fadeFrames * 0.3), Math.round(fadeFrames * 1.3)],
    [0, 1],
    {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }
  );

  const bodyFontFamily = isCodeLike(body)
    ? '"Cascadia Mono", "Consolas", "Courier New", monospace'
    : '"Segoe UI", Arial, sans-serif';

  if (styleName === "flat-vector") {
    const slideFrames = Math.max(1, Math.round(fps * 0.4));
    const titleSlideY = interpolate(frame, [0, slideFrames], [28, 0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    const bodySlideY = interpolate(
      frame,
      [Math.round(slideFrames * 0.25), Math.round(slideFrames * 1.25)],
      [36, 0],
      {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      }
    );
    const barHeight = Math.max(14, Math.round(height * 0.012));
    const accentColor = "#2563EB";
    const cardBg = "#0B1220";
    const cardBorder = "#334155";

    return (
      <AbsoluteFill
        style={{
          backgroundColor: bgColor,
          color: textColor,
          fontFamily: '"Segoe UI", Arial, sans-serif',
          overflow: "hidden",
        }}
      >
        <div
          style={{
            position: "absolute",
            top: 0,
            left: 0,
            right: 0,
            height: `${barHeight}px`,
            backgroundColor: accentColor,
          }}
        />
        <div
          style={{
            position: "absolute",
            bottom: 0,
            left: 0,
            right: 0,
            height: `${barHeight}px`,
            backgroundColor: accentColor,
          }}
        />

        {title ? (
          <div
            style={{
              position: "absolute",
              top: `${Math.round(height * 0.2)}px`,
              left: 0,
              right: 0,
              display: "flex",
              justifyContent: "center",
              padding: "0 48px",
              opacity: titleOpacity,
              transform: `translateY(${titleSlideY}px)`,
            }}
          >
            <div
              style={{
                backgroundColor: accentColor,
                color: "#FFFFFF",
                fontSize: `${Math.round(titleSize * 0.9)}px`,
                fontWeight: 700,
                lineHeight: 1.2,
                padding: "18px 36px",
                borderRadius: "16px",
                textAlign: "center",
              }}
            >
              {title}
            </div>
          </div>
        ) : null}

        {body ? (
          <div
            style={{
              position: "absolute",
              top: `${Math.round(height * 0.36)}px`,
              left: 0,
              right: 0,
              display: "flex",
              justifyContent: "center",
              padding: "0 56px",
              opacity: bodyOpacity,
              transform: `translateY(${bodySlideY}px)`,
            }}
          >
            <div
              style={{
                backgroundColor: cardBg,
                border: `3px solid ${cardBorder}`,
                borderRadius: "20px",
                padding: "36px 40px",
                maxWidth: "92%",
                whiteSpace: "pre",
                fontFamily: bodyFontFamily,
                fontSize: `${bodySize}px`,
                lineHeight: 1.4,
                color: textColor,
                textAlign: isCodeLike(body) ? "left" : "center",
              }}
            >
              {body}
            </div>
          </div>
        ) : null}
      </AbsoluteFill>
    );
  }

  if (styleName === "variety-captions") {
    const popMid = Math.max(2, Math.round(fps * 0.16));
    const popEnd = Math.max(4, Math.round(fps * 0.28));
    const titleScale = interpolate(frame, [0, popMid, popEnd], [0.84, 1.04, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    const bodyScale = interpolate(
      frame,
      [popMid, popEnd, popEnd + popMid],
      [0.92, 1.02, 1],
      {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      }
    );

    return (
      <AbsoluteFill
        style={{
          backgroundColor: bgColor,
          color: textColor,
          fontFamily: '"Segoe UI", Arial, sans-serif',
          overflow: "hidden",
        }}
      >
        {title ? (
          <div
            style={{
              position: "absolute",
              top: `${Math.round(height * 0.22)}px`,
              left: 0,
              right: 0,
              display: "flex",
              justifyContent: "center",
              padding: "0 44px",
              opacity: titleOpacity,
              transform: `scale(${titleScale})`,
            }}
          >
            <div
              style={{
                backgroundColor: "#FACC15",
                color: "#0F172A",
                fontSize: `${Math.round(titleSize * 0.96)}px`,
                fontWeight: 800,
                letterSpacing: "-0.01em",
                lineHeight: 1.15,
                padding: "16px 34px",
                borderRadius: "999px",
                textAlign: "center",
              }}
            >
              {title}
            </div>
          </div>
        ) : null}

        {body ? (
          <div
            style={{
              position: "absolute",
              top: `${Math.round(height * 0.39)}px`,
              left: 0,
              right: 0,
              display: "flex",
              justifyContent: "center",
              padding: "0 52px",
              opacity: bodyOpacity,
              transform: `scale(${bodyScale})`,
            }}
          >
            <div
              style={{
                whiteSpace: "pre",
                fontFamily: bodyFontFamily,
                fontSize: `${Math.round(bodySize * 1.04)}px`,
                fontWeight: isCodeLike(body) ? 600 : 700,
                lineHeight: 1.38,
                color: textColor,
                textAlign: isCodeLike(body) ? "left" : "center",
              }}
            >
              {body}
            </div>
          </div>
        ) : null}
      </AbsoluteFill>
    );
  }

  return (
    <AbsoluteFill
      style={{
        backgroundColor: bgColor,
        color: textColor,
        fontFamily: '"Segoe UI", Arial, sans-serif',
        overflow: "hidden",
      }}
    >
      {title ? (
        <div
          style={{
            position: "absolute",
            top: `${Math.round(height * 0.24)}px`,
            left: 0,
            right: 0,
            transform: "translateY(-50%)",
            textAlign: "center",
            fontSize: `${titleSize}px`,
            fontWeight: 700,
            lineHeight: 1.2,
            padding: "0 48px",
            opacity: titleOpacity,
          }}
        >
          {title}
        </div>
      ) : null}

      {body ? (
        <div
          style={{
            position: "absolute",
            top: `${Math.round(height * 0.38)}px`,
            left: 0,
            right: 0,
            display: "flex",
            justifyContent: "center",
            padding: "0 48px",
            opacity: bodyOpacity,
          }}
        >
          <div
            style={{
              whiteSpace: "pre",
              fontFamily: bodyFontFamily,
              fontSize: `${bodySize}px`,
              lineHeight: 1.35,
              textAlign: isCodeLike(body) ? "left" : "center",
            }}
          >
            {body}
          </div>
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

export const Reel: React.FC<ReelProps> = ({ scenes, style = "default" }) => {
  const { fps } = useVideoConfig();
  let offset = 0;

  return (
    <AbsoluteFill style={{ backgroundColor: "#111827" }}>
      {scenes.map((scene, idx) => {
        const dur = getSceneDurationFrames(scene, fps);
        const from = offset;
        offset += dur;
        return (
          <Sequence key={idx} from={from} durationInFrames={dur}>
            <SceneView scene={scene} styleName={style} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
