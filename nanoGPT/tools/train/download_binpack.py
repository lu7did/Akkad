from download_common import *
import zipfile


def select_binpacks(z):
    """A dataset archive may contain many independently framed BINP shards."""
    members = [i for i in z.infolist() if not i.is_dir()]
    candidates = []
    invalid = []
    bar = Progress('Inspect ZIP members', len(members), 'files') if members else None
    for n, item in enumerate(members, 1):
        with z.open(item) as f:
            header = f.read(8)
        if len(header) == 8 and header[:4] == b'BINP' and 0 < int.from_bytes(header[4:8], 'little') <= item.file_size - 8:
            candidates.append(item)
        elif item.filename.lower().endswith('.binpack') or header.startswith(b'BINP'):
            invalid.append(item.filename)
        if bar and n < len(members): bar.update(n)
    if bar: bar.done()
    if invalid: raise RuntimeError('Invalid BINP members: '+', '.join(invalid[:10]))
    if not candidates: raise RuntimeError('No BINP payload found; archive retained. Members: '+', '.join(i.filename for i in members[:10]))
    if len({i.filename for i in candidates}) != len(candidates): raise RuntimeError('Duplicate BINP member names; archive retained')
    return sorted(candidates, key=lambda i:i.filename)


def merge_binpacks(z, items, dest):
    """Concatenate whole framed chunks, never split or reconstruct positions.

    Validate every chunk boundary per member, read to EOF (ZIP CRC check),
    and publish only after every member succeeds. MON 5 indexes the combined
    stream exactly as it indexed the single original file.
    """
    total = sum(i.file_size for i in items)
    tmp = dest.with_suffix('.part')
    # A failed prior extraction is disposable; the original archive is not.
    tmp.unlink(missing_ok=True)
    if shutil.disk_usage(dest.parent).free < total:
        raise RuntimeError(f'Insufficient disk for combined binpack: need {total:,} bytes free; archive retained')
    bar = Progress('Merge T78 BINP shards', total, 'bytes')
    h = hashlib.sha256(); n = 0; chunks = 0
    try:
        with tmp.open('wb') as out:
            for idx, item in enumerate(items,1):
                consumed = 0
                with z.open(item) as f:
                    while consumed < item.file_size:
                        header = f.read(8)
                        if len(header)!=8 or header[:4]!=b'BINP':
                            raise RuntimeError(f'Invalid chunk header: {item.filename} byte {consumed}')
                        size = int.from_bytes(header[4:], 'little')
                        if not size or consumed+8+size > item.file_size:
                            raise RuntimeError(f'Invalid chunk length: {item.filename} byte {consumed}')
                        out.write(header); h.update(header); n+=8; consumed+=8
                        remaining=size
                        while remaining:
                            block=f.read(min(remaining,1024*1024))
                            if not block: raise RuntimeError(f'Truncated chunk: {item.filename}')
                            out.write(block); h.update(block); n+=len(block); consumed+=len(block); remaining-=len(block)
                            if n<total: bar.update(n, f'file={idx}/{len(items)}')
                        chunks+=1
                    if f.read(1): raise RuntimeError(f'Unexpected trailing data: {item.filename}')
        if n!=total: raise RuntimeError('Incomplete merged binpack')
        tmp.replace(dest)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    bar.done(f'files={len(items)} chunks={chunks}')
    return metadata(dest,h.hexdigest()),chunks

def main():
    p=parser('Download one T78 dataset (all BINP shards) or use explicit local copy'); p.add_argument('--binpack-local',type=Path); a=p.parse_args(); ensure_dirs(); folder=RAW/'binpack'; folder.mkdir(parents=True,exist_ok=True); dest=folder/T78
    if a.binpack_local:
        src=a.binpack_local.resolve()
        if not src.is_file() or src.name.lower() not in (T78.lower(),'test78-aug2022-bestmove-12tb7p.binpack'): raise RuntimeError('Local override must be the selected T78 file: '+T78)
        m=metadata(src); m['url']='local:'+str(src)
    elif dest.exists() and dest.with_suffix('.binpack.download.json').exists():
        m=read_json(dest.with_suffix('.binpack.download.json')); check_meta(m)
        if m['url']!=KAGGLE: raise RuntimeError('Unexpected cached binpack provenance')
    else:
        headers={}; user=os.getenv('KAGGLE_USERNAME'); key=os.getenv('KAGGLE_KEY'); token=os.getenv('KAGGLE_API_TOKEN')
        if token: headers['Authorization']='Bearer '+token
        elif user and key: headers['Authorization']='Basic '+base64.b64encode((user+':'+key).encode()).decode()
        elif (Path.home()/'.kaggle/kaggle.json').is_file():
            auth=read_json(Path.home()/'.kaggle/kaggle.json'); headers['Authorization']='Basic '+base64.b64encode((auth['username']+':'+auth['key']).encode()).decode()
        archive=folder/'T78-aug2022-bestmove.zip'
        if archive.is_file():
            print('Reuse downloaded archive: '+str(archive), flush=True)
        dl=download(KAGGLE,archive,headers=headers)
        with zipfile.ZipFile(archive) as z:
            items=select_binpacks(z)
            total=sum(i.file_size for i in items)
            print(f'BINP shards: {len(items):,}; combined size: {total:,} bytes -> {dest.name}', flush=True)
            m,chunks=merge_binpacks(z,items,dest)
            m['url']=KAGGLE; m['archive_sha256']=dl['sha256']; m['archive_members']=[{'name':i.filename,'bytes':i.file_size,'crc32':f'{i.CRC:08x}'} for i in items]; m['archive_member_count']=len(items); m['chunks']=chunks
            atomic_json(dest.with_suffix('.binpack.download.json'),m)
    with Path(m['path']).open('rb') as f:
        if f.read(4)!=b'BINP': raise RuntimeError('Not a binpack')
    stage_manifest('kraken_binpack_download',plan(a),{'binpack':m},{'teacher':'lc0 T78','label':'published bestmove export','score_pov':'side_to_move','score_unit':'binpack_raw_i16'})
if __name__=='__main__': main()
