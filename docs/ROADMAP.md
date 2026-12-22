# Known limits and roadmap

## Known limits

- **No cloud provider has been called with a real account yet.** Expect small corrections on first use, most likely in Gemini video and Kling.
- Prices in the code are list prices from December 2026. Actual bills may differ, and the numbers need updating when providers change theirs.
- When a voice provider is unreachable the film stops and can be resumed. It does not switch voice by itself, so a film never changes narrator halfway.
- Other aspect ratios are made by cropping the footage to its centre. Text and captions are laid out again properly.
- Clips are silent; sound comes from the narration, score and effects.
- Narration is English with the built-in voice. ElevenLabs supports other languages, but the script prompts and caption rules were only designed for English.
- One person per workspace. There is no email sending, so no address verification and no password reset by email.
- With local storage, all workers must share one disk.

## Next

1. **Prove it live.** Add Claude, Gemini and ElevenLabs keys, produce five films of different kinds, compare estimated with billed cost, and tune the prompts on what comes back.
2. **Ready for paying customers.** Email verification and reset, terms and privacy pages, an operator view of users and spend, error alerts, Stripe in live mode, written answers from Kling and ElevenLabs on resale.
3. **Publishing.** YouTube API audit, then TikTok and Instagram (both need an app review by the platform), then performance figures fed back into topic choice.
4. **Editing depth.** Several tracks, trimming inside clips, reframing that follows the subject, brand kits, your own voice clone with consent.
5. **Scale.** Rendering on separate autoscaled machines, hardware encoding, teams and roles, more languages.
