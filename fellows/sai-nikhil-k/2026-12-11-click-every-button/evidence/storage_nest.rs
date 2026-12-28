//! storage_nest.rs — Issue #1 from the 2026-12-14 checklist, reproduced in
//! throwaway folders (never ~/Library/Gavia).
//!
//! "Use default" sends the default folder through `storage::resolve_destination`
//! (service.rs `set_data_dir(None)`). A folder counts as empty only if it holds
//! nothing at all, so a `.DS_Store` that Finder leaves behind is enough to send
//! the library one level deeper, into `<default>/Gavia`.
//!
//! Copy into a checkout of github.com/nikhil-kunapareddy/gavia at aba90fa as
//! `desktop/src-tauri/examples/storage_nest.rs`, then:
//!
//!     cargo run --release --example storage_nest

use gavia_lib::storage::{Destination, resolve_destination};

fn show(label: &str, default: &std::path::Path, base: &std::path::Path) {
    let got = resolve_destination(default).unwrap();
    let kind = match got {
        Destination::Existing(_) => "Existing",
        Destination::Empty(_) => "Empty",
    };
    let rel = got.path().strip_prefix(base).unwrap().display().to_string();
    let nested = got.path() != default;
    println!("{label}: {kind}({rel}) nested={nested}");
}

fn main() {
    let base = std::env::temp_dir().join(format!("gavia-nest-{}", std::process::id()));

    // The default folder after the library moved away: nothing left in it.
    let clean = base.join("clean/Gavia");
    std::fs::create_dir_all(&clean).unwrap();
    show("default folder, empty", &clean, &base);

    // The same folder after Finder showed it once (Settings -> Open folder).
    let finder = base.join("finder/Gavia");
    std::fs::create_dir_all(&finder).unwrap();
    std::fs::write(finder.join(".DS_Store"), b"").unwrap();
    show("default folder, only a .DS_Store", &finder, &base);

    let _ = std::fs::remove_dir_all(&base);
}
