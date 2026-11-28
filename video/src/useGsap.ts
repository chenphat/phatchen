import gsap from "gsap";
import { useLayoutEffect, useRef } from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";

/**
 * Builds a paused GSAP timeline scoped to a container and seeks it to the
 * current Remotion frame. Remotion owns time; GSAP only describes motion,
 * so Studio scrubbing and headless rendering stay frame-exact.
 */
export const useGsap = (build: (tl: gsap.core.Timeline) => void) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const scope = useRef<HTMLDivElement>(null);
  const tl = useRef<gsap.core.Timeline | null>(null);

  useLayoutEffect(() => {
    const ctx = gsap.context(() => {
      tl.current = gsap.timeline({ paused: true });
      build(tl.current);
    }, scope);
    return () => ctx.revert();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useLayoutEffect(() => {
    tl.current?.seek(frame / fps, false);
  }, [frame, fps]);

  return scope;
};
