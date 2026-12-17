# Record a SOLIDWORKS build

Use one invocation of sw.ps1 per take. The recording captures SOLIDWORKS model views at explicit steps, with no desktop, audio or mouse cursor. It is a time-lapse. Keep the intended model visible and active. Check the planned angle and labels for private information.

## Capture

First test scripts/snapshot.cs with a new frame directory. In a trusted job body, call Capture(model) at selected points. For example, inside a contour loop after creating each segment, use the following C# statement with a zero-based segment index.

    if (i % 2 == 1 || i == count - 1) Capture(model);

After each feature, clear selections, rebuild, redraw, and call Capture(model) again. Call it repeatedly on a finished view to hold the frame. For a one-second hold at 25 fps, capture 25 frames in total. A light preview improves sketch contrast. Restore the intended appearance and camera before saving.

    powershell.exe -NoProfile -File "$dir/sw.ps1" -Body "$work/job.cs" -FrameDir "$work/take01"
    python "$dir/encode.py" "$work/take01" "$outputs/demo.mp4" --fps 25

Use Python 3.9+ and FFmpeg with libx264. Pass --ffmpeg with the executable path if needed. The encoder reads 000000.bmp onward, refuses gaps and existing outputs, encodes silent H.264 and decodes the result to compare frame counts. About 6 MB per 1080p BMP means a 500-frame take may need over 3 GB free.

## Review

Inspect the opening, stroke progression, feature transitions and final close-up. Check for mirrored text, selection highlights, temporary shading errors and clips with only the first frame. Verify duration against frames/fps and confirm the final MP4 plays. Only then clean up scratch frames from the specific take.
