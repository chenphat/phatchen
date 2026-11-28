# វីដេអូ Short 9:16 — គណនេយ្យហិរញ្ញវត្ថុ ទល់នឹង គណនេយ្យថ្លៃដើម

Remotion + GSAP · 1080×1920 · 30fps · សំឡេងនិយាយខ្មែរ (km-KH-SreymomNeural)

លទ្ធផល៖ `renders/short-kh.mp4` (~53 វិនាទី)

## រចនាសម្ព័ន្ធ
| ឈុត | ឯកសារ | ខ្លឹមសារ |
|---|---|---|
| 1. Hook | `src/scenes/Hook.tsx` | សំណួរ + Title ធំ (ចលនាចប់ក្នុង ៣ វិនាទី) |
| 2. ចំណុច ៣ | `src/scenes/Points.tsx` | កាត 2D ចូលម្តងមួយៗ ស្របពេលសំឡេង |
| 3. តារាង | `src/scenes/Table.tsx` | ជួរនីមួយៗលេចឡើងពេលសំឡេងនិយាយដល់ |
| 4. Outro + CTA | `src/scenes/Outro.tsx` | Like & Follow |

## ប្តូរប្រធានបទ
1. កែអត្ថបទ និងសំឡេងនិយាយទាំងអស់ក្នុង `src/content.json` តែមួយ
2. `npm run tts` — បង្កើតសំឡេងខ្មែរថ្មី និង `src/timeline.json` (រយៈពេលឈុតតាមសំឡេង)
3. `npm run studio` — មើល Preview
4. `npm run render` — Render ជា MP4 (`out/short-kh.mp4`)

## តម្រូវការ
- Node 18+, ffmpeg, `pip install edge-tts`
- TTS ត្រូវការ network ទៅ `speech.platform.bing.com`
- ក្នុង container ដែលគ្មាន Chrome របស់ Remotion: បន្ថែម `--browser-executable=<path to chrome-headless-shell>`

## ចំណាំបច្ចេកទេស
- GSAP timeline ត្រូវបាន pause ហើយ `seek(frame / fps)` រាល់ frame (`src/useGsap.ts`) ដូច្នេះ Studio និង Render ត្រូវគ្នាគ្រប់ frame។
- ប្រើ `Stage` (div ដែល forward ref) ជំនួស `AbsoluteFill` ជា scope របស់ GSAP។
- អក្សរខ្មែរ៖ Moul (ចំណងជើង) + Noto Sans Khmer (អត្ថបទ) ពី `@fontsource` រង់ចាំ font load មុន render។
- Chrome មិនកាត់បន្ទាត់ខ្មែរតាមពាក្យទេ — រក្សាឃ្លាឲ្យខ្លី ឬប្រើ `whiteSpace: nowrap`។
