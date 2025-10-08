import concurrent.futures
import json
import os
import sys
import urllib.request
import urllib.parse
from datetime import datetime

DEFAULT_PREFIX = os.getenv('REMOTE_PREFIX', 'https://dos-bin.zczc.cz/')
CONCURRENCY = int(os.getenv('SCAN_THREADS', '20'))
TIMEOUT = float(os.getenv('SCAN_TIMEOUT', '10'))  # seconds

ROOT = os.path.dirname(os.path.abspath(__file__))
GAMES_JSON = os.path.join(ROOT, 'games.json')
MISSING_JSON = os.path.join(ROOT, 'missing.json')


def head_exists(url: str, timeout: float = TIMEOUT) -> bool:
    req = urllib.request.Request(url)
    # Try HEAD first
    req.get_method = lambda: 'HEAD'
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            code = getattr(resp, 'status', resp.getcode())
            return 200 <= code < 300
    except Exception:
        # Some servers may not support HEAD correctly; try ranged GET (first byte)
        try:
            req = urllib.request.Request(url, headers={'Range': 'bytes=0-0'})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                code = getattr(resp, 'status', resp.getcode())
                # 206 Partial Content or 200 OK are both acceptable
                return code in (200, 206)
        except Exception:
            return False


def scan(prefix: str = DEFAULT_PREFIX, concurrency: int = CONCURRENCY):
    if not os.path.isfile(GAMES_JSON):
        print(f"[ERROR] games.json not found at {GAMES_JSON}", file=sys.stderr)
        sys.exit(2)

    with open(GAMES_JSON, 'r', encoding='utf8') as f:
        data = json.load(f)
    games = data.get('games', {})
    identifiers = list(games.keys())

    results = {}

    def check_one(identifier: str) -> tuple[str, bool]:
        url = prefix + urllib.parse.quote(identifier) + '.zip'
        ok = head_exists(url)
        return identifier, ok

    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as ex:
        futs = [ex.submit(check_one, ident) for ident in identifiers]
        for fut in concurrent.futures.as_completed(futs):
            ident, ok = fut.result()
            results[ident] = ok

    missing = sorted([ident for ident, ok in results.items() if not ok])
    summary = {
        'prefix': prefix,
        'scanned': len(identifiers),
        'missing_count': len(missing),
        'missing': missing,
        'generated_at': datetime.utcnow().isoformat() + 'Z'
    }

    with open(MISSING_JSON, 'w', encoding='utf8') as out:
        json.dump(summary, out, ensure_ascii=False, indent=2)

    print(f"Scanned: {summary['scanned']}, missing: {summary['missing_count']}")
    print(f"Output: {MISSING_JSON}")


if __name__ == '__main__':
    # Optional CLI override for prefix: python update_list.py https://example/
    prefix = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PREFIX
    scan(prefix=prefix, concurrency=CONCURRENCY)
