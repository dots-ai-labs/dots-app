# Attachments

Status: live. Attachments shipped on 2026-12-22 and is available in the chat at dots.pm and through the API, as specified below.

## What it does

A user attaches a file to a chat message and the selected model works on the file itself, not on a description of it:

- Images are sent to models with vision, which see the image directly.
- Text, code and PDF files are read in full (subject to the limits below) and enter the conversation as content the model can review, edit and correct.
- When the model returns a corrected version of a file, the chat offers it as a download with the corrected content. Review and correction happen in the same conversation.

## Supported types

- Images: PNG, JPG, WEBP, GIF.
- Text and code: TXT, MD, JS, TS, PY, SOL, JSON, CSV, HTML, CSS and other plain text code files.
- Documents: PDF with extractable text.

## Limits

- At most 3 files per message.
- Each file is at most 10 MB.
- Large files are rejected. The limits do not reduce the file or change it: the file either enters the conversation in full or is refused.
- Images are rejected for models without vision. In the chat, a model without vision is marked so in the picker; on the API, the server refuses the request with an error.

## API

Attachments use the same files as content parts in `POST /v1/chat/completions`:

```json
{
  "model": "example-model-with-vision",
  "messages": [
    {
      "role": "user",
      "content": [
        { "type": "text", "text": "What does this show?" },
        {
          "type": "image_url",
          "image_url": { "url": "data:image/png;base64,..." }
        }
      ]
    }
  ]
}
```

- `image_url` is used for images. The API accepts inline data URLs only; external image URLs are rejected.
- `file` parts are used for text, code and PDF files.
- The API takes no additional parameter for attachments: attaching a file is the feature.

## Behavior in private mode

Private mode applies to attachments in the same way as to text: with private mode on, attachments are sent only to a zero data retention route. Models without a zero data retention route are unavailable in private mode, for attachments as for text.

## Security and privacy

- Files are processed in memory for the request and are not stored.
- PDF text is extracted on the server.
- Attachments are not code execution. No attached file is run or interpreted as code. Models review and correct code as text, and the corrected content is returned as a download for the user.

## Full specification

- The full specification of the feature is the source code of this repository, including the attachments implementation and its tests. No other document defines the feature.
- The changelog records the date the feature shipped: `CHANGELOG.md`.
