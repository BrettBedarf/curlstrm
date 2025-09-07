# CurlStream

A simple tool to convert curl commands with headers into mpv streaming commands for HLS streams.

## Installation

1. Clone this repository
2. Install dependencies: `uv install`
3. Install to your PATH: `cp curlstrm ~/.local/bin/ && chmod +x ~/.local/bin/curlstrm`

Make sure `~/.local/bin` is in your PATH by adding to `~/.bashrc` or `~/.zshrc`:
```bash
export PATH="$HOME/.local/bin:$PATH"
```

## Usage

Pass a curl command (with headers) to stream HLS content with mpv:

```bash
curlstrm 'curl -H "User-Agent: Mozilla/5.0..." -H "Referer: https://example.com" https://stream.m3u8'
```

Or from a file:
```bash
curlstrm "$(cat /path/to/curl.txt)"
```

The tool will:
1. Parse the curl command to extract URL and headers
2. Convert headers to mpv format
3. Launch mpv with the appropriate options for HLS streaming

## Requirements

- Python 3.13+
- uv (for dependency management)
- mpv (for video playback)
- curlparser (automatically installed)

## How it works

The script parses curl commands using the `curlparser` library, extracts the URL and HTTP headers, then passes them to mpv with appropriate options for streaming HLS content.
