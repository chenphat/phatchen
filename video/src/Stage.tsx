import { forwardRef } from "react";

/** Full-frame flex column that forwards its ref (used as the GSAP scope). */
export const Stage = forwardRef<HTMLDivElement, { style?: React.CSSProperties; children: React.ReactNode }>(
  ({ style, children }, ref) => (
    <div ref={ref} style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", ...style }}>
      {children}
    </div>
  )
);
