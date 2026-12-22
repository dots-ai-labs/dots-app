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

- Maximum 10 MB per file.
- Maximum 3 files per message.
- If a file is longer than the context budget, the model reads the part that fits and the interface says so. Nothing is truncated in silence.

## Model rules

- An image can only go to a model with vision. If the selected model has no vision, the interface marks it and the server rejects the request. There is no silent fallback to another model.
- With Private mode on, attachments follow the same rule as text: they are only routed to models with a strict zero data retention route, and images additionally require vision on that route. If no model qualifies, the request is blocked with a clear message.

## Privacy

- Attachments are not stored on the server. They are processed in transit for the request that carries them and discarded when the request ends.
- DOTs does not keep the content of conversations or attachments in any mode.

## Out of scope for this update

- Executing attached code. Models review, explain and correct code and return the corrected file; DOTs does not run user code.
