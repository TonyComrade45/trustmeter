import shutil
from pathlib import Path
from huggingface_hub import hf_hub_download
from .config import RAW, LANGS

REPO = 'khalidalt/tydiqa-goldp'
PREFIXES = ['', 'primary_tasks/']      # the repo layout has changed over time

if __name__ == '__main__':
    for lang in LANGS.values():
        for split in ['train', 'dev']:
            for prefix in PREFIXES:
                fname = f'{prefix}{split}/{lang}-{split}.jsonl'
                try:
                    p = hf_hub_download(REPO, fname, repo_type='dataset', local_dir=str(RAW))
                except Exception:
                    print('miss  ', fname)
                    continue
                dest = RAW / split / f'{lang}-{split}.jsonl'
                dest.parent.mkdir(parents=True, exist_ok=True)
                if Path(p) != dest:
                    shutil.copy(p, dest)
                print('OK    ', dest)
                break
            else:
                print('FAILED', lang, split)