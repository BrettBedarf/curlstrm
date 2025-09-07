#!/usr/bin/env python3
import sys
import subprocess
import argparse
from curlparser import parse

def main():
    parser = argparse.ArgumentParser(description='Stream HLS URLs with mpv')
    parser.add_argument('curl_command', help='Curl command or URL with headers')
    parser.add_argument('-H', '--header', action='append', help='HTTP headers (if not using full curl command)')
    
    # Handle both full curl commands and URL + headers
    if len(sys.argv) < 2:
        print("Usage: python strm.py 'curl -H \"Header: value\" https://stream.m3u8'")
        print("   or: python strm.py https://stream.m3u8 -H 'Header: value'")
        sys.exit(1)
    
    # Join all arguments to handle shell quoting properly
    full_command = ' '.join(sys.argv[1:])
    
    # If it doesn't start with curl, prepend it
    if not full_command.strip().startswith('curl'):
        full_command = f'curl {full_command}'
    
    try:
        # Parse the curl command
        parsed = parse(full_command)
        url = parsed.url
        headers = parsed.header or {}
        
        print(f"URL: {url}")
        print(f"Headers: {list(headers.keys())}")
        
        # Build mpv command
        mpv_cmd = ['mpv']
        
        # Add headers
        for key, value in headers.items():
            mpv_cmd.append(f'--http-header-fields={key}: {value}')
        
        # Add mpv options
        mpv_cmd.extend([
            '--cache=yes',
            '--demuxer-lavf-o=allowed_extensions=ALL',
            '--terminal=yes',
            url
        ])
        
        print(f"Running: {' '.join(mpv_cmd[:3])} ... {url}")
        
        # Run mpv
        subprocess.run(mpv_cmd)
        
    except Exception as e:
        print(f"Error parsing curl command: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()