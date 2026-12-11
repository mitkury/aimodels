# PatientDesk AI (Spero)

- [Spero launch and team](https://spero.audio/)
- [PatientDesk company profile](https://www.ycombinator.com/companies/patientdeskai)

## December 11, 2026 audit

Spero's [batch transcription](https://spero.audio/docs/transcriptions) and
[live transcription](https://spero.audio/docs/streaming) references document
`odesa-1-pro`, `odesa-1-fast`, and `odesa-1-mini` as callable audio-to-text
selectors. The batch API accepts up to 60 minutes and 25 MiB per file.
Verify these routes through the transcription references because the public
model-list response only advertises the speech-generation selector.

The [Pro card](https://huggingface.co/SperoAI/odesa-1-pro) and its
[December 9 weight commit](https://huggingface.co/SperoAI/odesa-1-pro/commit/f385d729673eb8f190db39ebfd090eb822dfef60)
establish the CC BY-NC 4.0 Pro weights and pipeline. The Apache 2.0
[Fast](https://huggingface.co/SperoAI/odesa-1-fast) and
[Mini](https://huggingface.co/SperoAI/odesa-1-mini) weights were uploaded
earlier and their cards changed to the SperoAI namespace on December 9.
