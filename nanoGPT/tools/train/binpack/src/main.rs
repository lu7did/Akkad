// Decode one independently framed chunk per request, preserving source score POV.
use std::{fs::File, io::{self, BufRead, BufWriter, Seek, SeekFrom, Write}};
use sfbinpack::{read_chunk_into, parse_chunk};
fn main() -> Result<(), Box<dyn std::error::Error>> {
    let path = std::env::args_os().nth(1).ok_or("missing input binpack")?;
    let mut file=File::open(path)?;
    let mut buffer=Vec::new();
    let mut out=BufWriter::new(io::stdout().lock());
    for line in io::stdin().lock().lines() {
        let line=line?;
        if line.trim()=="quit" {break;}
        let offset:u64=line.trim().parse()?;
        file.seek(SeekFrom::Start(offset))?;
        if !read_chunk_into(&mut file,&mut buffer).map_err(|e|format!("chunk {offset}: {e:?}"))? {return Err("unexpected EOF".into());}
        for entry in parse_chunk(&buffer) {
            let fen=entry.pos.fen().map_err(|e|format!("FEN: {e:?}"))?;
            writeln!(out,"{}\t{}\t{}\t{}\t{}",fen,entry.mv.as_uci(),entry.score,entry.ply,entry.result)?;
        }
        writeln!(out,"END")?; out.flush()?;
    }
    Ok(())
}
