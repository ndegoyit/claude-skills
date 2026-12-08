# Exporting to Google Drive

## Folder layout

Create these inside the folder the user gives you. The numbers keep the folders in delivery order.

```
01-SVG/              01-Logo, 02-Icon
02-PNG/              01-Logo, 02-Icon          (on colour)
03-PNG-Transparent/  01-Logo, 02-Icon
04-Stationery/       01-Print-PDF, 02-Print-PNG, 03-Email-Signature, 04-Mockups
05-Font-Files/       <Typeface>.zip
06-Social-Media-Kit/ 01-Profile-and-Covers, 02-Feed-Posts, 03-Stories, 04-Highlight-Covers
07-Uniform-and-Merch/<Brand>_Uniform-and-Merch_Board.jpg
08-Brand-Guidelines/ 01-PDF-Pages, 02-PNG, 03-PDF-Merged
```

If the user points you at a reference Drive folder, for example a previous client's, mirror its naming instead.

## Uploading

- **Folders.** Call `create_file` with mimeType `application/vnd.google-apps.folder` and the parent ID. Write down every ID it returns.
- **Files.** Call `create_file` with:
  - `parentId`
  - `title`
  - `contentMimeType`, set to the real type (`image/png`, `application/pdf`, `image/svg+xml`, `application/zip`, `image/jpeg`)
  - `disableConversionToGoogleType: true`
  - `base64Content: "sha256:<hex>:<absolute path>"`

  Get the hex with `sha256sum`. The client reads the file from disk, so the bytes never pass through your context.
- **Batching.** Send about 10–11 uploads in parallel per message.
- **Size limit.** Each call can carry about 7.5 MB of file data. If a file is larger, nothing is sent.
  - Don't split it or work around this on your own.
  - Make a lighter version: a smaller render, or `build_pdfs.py`'s light merge. Upload that only if the user agrees, or if they already said a lighter version is fine.
  - Send the full file to the user with SendUserFile so they can upload it themselves.
- **Check capabilities first.** Before trashing or editing a file, check `canTrash` / `canEdit`. The connector can usually only change files it created.

## Replacing exports

When a design changes after export:
1. Upload the new file.
2. Move the old one to the bin with `trash_file`.
3. Tell the user what you binned.

Never leave two versions side by side without saying so.

## Rendering at high resolution

- `get_screenshot` renders a node at its own size at most; it never upscales. For 2× or 300 dpi output:
  1. Clone the node.
  2. Call `rescale(k)` on the clone and name it `TMP-...`.
  3. Screenshot the clone.
  4. Delete it in the same session.
- Print PDFs are 300 dpi rasters wrapped by PIL. That's acceptable for this workflow. Say so if the user asks for vector print PDFs.
