"""Install only a newer signed stable EVE TV release for the current user."""
import re, subprocess as sp, tempfile, sys
from pathlib import Path
import requests

ROOT=Path(__file__).resolve().parent
REPO='wr8wr8/Eve-TV'
def version(tag):
    if not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+',tag):raise ValueError('invalid tag')
    return tuple(map(int,tag[1:].split('.')))
def download(url,path,limit):
    with requests.get(url,timeout=(10,45),stream=True) as resp:
        resp.raise_for_status()
        with path.open('wb') as out:
            for chunk in resp.iter_content(65536):
                limit-=len(chunk)
                if limit<0:raise ValueError('size')
                out.write(chunk)
def verify(path,tag):
    sp.run(['openssl','dgst','-sha256','-verify',ROOT/'release.pem','-signature',str(path)+'.sig',path],check=True)
    with path.open('rb') as f:
        if f.readlines(1)[0]!=b'#!/bin/bash\n' or f.readline()!=('# '+tag+'\n').encode():raise ValueError('version mismatch')
def check(test=False):
    r=requests.get('https://api.github.com/repos/'+REPO+'/releases/latest',timeout=15)
    r.raise_for_status()
    tag=r.json()['tag_name']
    if version(tag)<=version('v'+(ROOT/'VERSION').read_text().strip()) and not test:
        print('Current',tag);return
    name='EVE-TV-Debian-'+tag[1:]+'.run'
    url=f'https://github.com/{REPO}/releases/download/{tag}/{name}'
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/name
        download(url,path,64000000)
        download(url+'.sig',Path(str(path)+'.sig'),4096)
        verify(path,tag)
        if test:return
        sp.run(['bash',path,'--update'],check=True)
        sp.run(['notify-send','EVE TV',tag+' · Обновление установлено. Новая версия запустится при следующем входе.'])
if __name__=='__main__':check('--verify-only' in sys.argv)
