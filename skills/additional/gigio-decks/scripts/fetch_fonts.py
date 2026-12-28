#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow==13.0.0"]
# ///
"""Download the deck fonts from pinned URLs and check each file against its SHA-256.

    uv run --no-project scripts/fetch_fonts.py

Files go to slidekit.FONTS: $DECK_FONTS, else ~/.cache/gigio-decks/fonts. A file that is
already there with the right hash is kept. Exit 1 when a download fails or a hash differs.

Pretendard is under the SIL Open Font License 1.1, DejaVu Sans Mono under the DejaVu Fonts License.
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import slidekit as K  # noqa: E402

PRETENDARD = 'https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/public/static/alternative/'
DEJAVU = 'https://cdn.jsdelivr.net/npm/dejavu-fonts-ttf@2.37.3/ttf/'
FILES = (
    (PRETENDARD + 'Pretendard-Regular.ttf',
     '6d0af5258997aec7354a6e340fc2325ba321c410ca48b3af858c8c3d6e92a324'),
    (PRETENDARD + 'Pretendard-Medium.ttf',
     '3bae579377eb8e9ac412cb4809ebc3de1d956ed75995c1e346f0c1311053f4e2'),
    (PRETENDARD + 'Pretendard-SemiBold.ttf',
     '5e1c548732af70873103066c16e1369b9a8a871f0b38c321a1d5bc73e43cea2d'),
    (PRETENDARD + 'Pretendard-Bold.ttf',
     'c16b88c670d23e83fa1170c954cbc4822d3b8dad3c3cde15d798a94b43d97985'),
    (DEJAVU + 'DejaVuSansMono.ttf',
     'b4a6c3e4faab8773f4ff761d56451646409f29abedd68f05d38c2df667d3c582'),
    (DEJAVU + 'DejaVuSansMono-Bold.ttf',
     'bce60f1b4421acd9ea51ba6623d7024ecbe6817a953e3654df62a5e6bdf8f769'),
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fetch(url, want, target):
    if target.is_file() and digest(target.read_bytes()) == want:
        return 'kept'
    request = urllib.request.Request(url, headers={'User-Agent': 'gigio-decks'})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read()
    if digest(data) != want:
        raise ValueError(f'SHA-256 differs from the pinned value: {digest(data)}')
    part = target.with_name(target.name + '.part')
    part.write_bytes(data)
    part.replace(target)
    return 'downloaded'


def main():
    K.FONTS.mkdir(parents=True, exist_ok=True)
    failed = 0
    for url, want in FILES:
        name = url.rsplit('/', 1)[1]
        try:
            print(fetch(url, want, K.FONTS / name), name)
        except (OSError, ValueError) as error:
            failed += 1
            print('FAILED', name, error, file=sys.stderr)
    print(K.FONTS)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
