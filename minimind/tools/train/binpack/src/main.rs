use std::{fs::File, io::{self, Write, BufWriter}};
use sfbinpack::CompressedTrainingDataEntryReader;
fn main() -> Result<(), Box<dyn std::error::Error>> {
    let path = std::env::args_os().nth(1).ok_or("missing input binpack")?;
    let mut reader = CompressedTrainingDataEntryReader::new(File::open(path)?).map_err(|e| format!("binpack: {e:?}"))?;
    let mut out = BufWriter::new(io::stdout().lock());
    while reader.has_next() {
        let entry = reader.next();
        let fen = entry.pos.fen().map_err(|e| format!("FEN: {e:?}"))?;
        writeln!(out, "fen {}\nmove {}\nply {}\nresult {}\ne", fen, entry.mv.as_uci(), entry.ply, entry.result)?;
    }
    out.flush()?;
    Ok(())
}
