"""Restore the public offline demo after checking its recorded file hashes."""
import hashlib
import json
import lzma
from pathlib import Path


def restore(folder):
    manifest = json.loads((folder/'demo_artifact.json').read_text())
    if manifest['archive'] != 'report.html.xz' or manifest['restored_file'] != 'report.html':
        raise ValueError('Unexpected artifact filenames.')
    compressed = (folder/'report.html.xz').read_bytes()
    if hashlib.sha256(compressed).hexdigest() != manifest['archive_sha256']:
        raise ValueError('Compressed artifact checksum mismatch.')
    data = lzma.decompress(compressed)
    if len(data) != manifest['restored_bytes'] or hashlib.sha256(data).hexdigest() != manifest['restored_sha256']:
        raise ValueError('Restored report checksum mismatch.')
    target = folder/'report.html'
    if target.exists() and target.read_bytes() != data:
        raise ValueError('Refusing to replace a different existing report.html.')
    target.write_bytes(data)
    return target


if __name__ == '__main__':
    print('Verified and restored:', restore(Path(__file__).resolve().parent))
