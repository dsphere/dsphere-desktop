# Images and audio

Check local permissions and language support. Read the resulting file or transcript only with the required approval.

Use the [utility request and consent rules](../guidance/utility.md). See the [command contract](../contracts/media.json) for exact field names, types and input counts.

|Operation inside command|Arguments and behavior|
|---|---|
|`image`, `image-ocr`|One PNG or JPEG. Convert to new PNG or JPEG with optional crop [x,y,width,height], resize [width,height] and JPEG quality 1–100. OCR returns local text using installed languages.|
|`audio-record`, `audio-play`, `audio-transcribe`|Record seconds 1–15 into a new WAV. Play or transcribe a short WAV input. Requires microphone permission for recording and installed local speech support for transcription.|

## Read an image locally

Example `request`

```json
{"inputs":["receipt.png"],"command":{"operation":"image-ocr"}}
```

Compare the extracted text against the source before relying on a number or spelling.

[Capability index](../capability-index.md)
