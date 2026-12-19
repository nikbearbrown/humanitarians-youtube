//! wire_json.rs — the exact JSON Gavia 0.7.0 hands its interface for a file.
//!
//! Written for the 2026-12-11 weekly reel ("Click Every Button"). It drives
//! `Service`, the object the Tauri commands call, the way tests/workflow.rs
//! does: real model, real SQLite in a throwaway folder, `Config::default()`
//! (the thresholds the app uses when no GAVIA_* variable is set). Nothing is
//! saved; `detect` and `detect_calls` never write.
//!
//! Copy into a checkout of github.com/nikhil-kunapareddy/gavia at aba90fa as
//! `desktop/src-tauri/examples/wire_json.rs`, then:
//!
//!     cargo run --release --example wire_json -- loon_v1 <photo.jpg>...
//!     cargo run --release --example wire_json -- veg_v1  <photo.jpg>...
//!     cargo run --release --example wire_json -- calls   <recording.mp3>...
//!
//! Prints one line per file: `<model> <file name> <DetectionResult|CallResult JSON>`.

use std::path::{Path, PathBuf};

use gavia_lib::calls::CallDetector;
use gavia_lib::config::Config;
use gavia_lib::detection::Detector;
use gavia_lib::service::{CallRequest, DetectRequest, Service};
use gavia_lib::storage;

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let (kind, files) = args.split_first().expect("usage: wire_json <loon_v1|veg_v1|calls> <file>...");
    let root = PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    let scratch = std::env::temp_dir().join(format!("gavia-wire-{}", std::process::id()));
    std::fs::create_dir_all(&scratch).unwrap();

    let config = Config::default();
    let service = Service::new(storage::open(&scratch).unwrap(), config.clone());
    if kind == "calls" {
        let model = root.join("resources/calls/looncall_v1.onnx");
        service.set_call_model(CallDetector::load(&model, config.inference_threads));
    } else {
        let model = root.join(format!("resources/models/{kind}.onnx"));
        service.set_model(Detector::load(&model, config.inference_threads, config.tiles).map_err(|e| e.to_string()));
    }

    for file in files {
        let bytes = std::fs::read(file).unwrap_or_else(|e| panic!("{file}: {e}"));
        let name = Path::new(file).file_name().unwrap().to_string_lossy().into_owned();
        let json = if kind == "calls" {
            let request = CallRequest { file_name: Some(name.clone()), content_type: Some("audio/mpeg".into()) };
            serde_json::to_string(&service.detect_calls(&request, &bytes).unwrap()).unwrap()
        } else {
            let content_type = if name.ends_with(".png") { "image/png" } else { "image/jpeg" };
            let request =
                DetectRequest { file_name: Some(name.clone()), content_type: Some(content_type.into()), tiling: None };
            serde_json::to_string(&service.detect(&request, &bytes).unwrap()).unwrap()
        };
        println!("{kind} {name} {json}");
    }
    let _ = std::fs::remove_dir_all(&scratch);
}
