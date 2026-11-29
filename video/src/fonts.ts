import "@fontsource/moul/400.css";
import "@fontsource/noto-sans-khmer/600.css";
import "@fontsource/noto-sans-khmer/700.css";
import "@fontsource/noto-sans-khmer/800.css";
import { useEffect, useState } from "react";
import { continueRender, delayRender } from "remotion";

/** Wait for the Khmer webfonts before any frame is captured. */
export const useKhmerFonts = () => {
  const [handle] = useState(() => delayRender("Loading Khmer fonts"));
  useEffect(() => {
    Promise.all([
      document.fonts.load("104px Moul", "គណនេយ្យ"),
      document.fonts.load("800 40px 'Noto Sans Khmer'", "គណនេយ្យ CIFRS"),
      document.fonts.load("700 40px 'Noto Sans Khmer'", "គណនេយ្យ"),
      document.fonts.load("600 40px 'Noto Sans Khmer'", "គណនេយ្យ"),
    ]).then(() => document.fonts.ready).then(() => continueRender(handle));
  }, [handle]);
};
