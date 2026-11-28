import { Composition, registerRoot } from "remotion";
import { TOTAL_FRAMES, Video } from "./Video";

const Root: React.FC = () => (
  <Composition
    id="ShortKH"
    component={Video}
    durationInFrames={TOTAL_FRAMES}
    fps={30}
    width={1080}
    height={1920}
  />
);

registerRoot(Root);
