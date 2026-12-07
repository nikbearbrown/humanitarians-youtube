//! detect_one.rs — what Gavia's own Rust core reports for one photo, with the
//! options the app uses when no GAVIA_* variable is set (all None).
//!
//! A companion to Gavia's `examples/evaluate.rs`: same Detector, same loader.
//! Copy into a checkout of github.com/nikhil-kunapareddy/gavia at a release tag,
//! as `desktop/src-tauri/examples/detect_one.rs`, then:
//!
//!     cargo run --release --example detect_one -- <photo.jpg>...
//!
//! Prints one JSON line per photo: size, and every box as percent-of-image
//! x/y/width/height with its confidence (the shape the interface draws).

use std::path::PathBuf;

use gavia_lib::detection::detector::default_thread_count;
use gavia_lib::detection::preprocess::TileSettings;
use gavia_lib::detection::{DetectOptions, Detector};

fn main() {
    let model = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("resources/models/loon_v1.onnx");
    let detector = Detector::load(&model, Some(default_thread_count()), TileSettings::default())
        .unwrap_or_else(|e| panic!("{e}"));
    let options = DetectOptions { confidence_threshold: None, iou_threshold: None, tiling: None };
    for path in std::env::args().skip(1) {
        let outcome = detector.detect(&std::fs::read(&path).unwrap(), options).unwrap();
        let boxes: Vec<String> = outcome
            .predictions
            .iter()
            .map(|p| {
                format!(
                    "{{\"confidence\":{:.6},\"x\":{:.4},\"y\":{:.4},\"width\":{:.4},\"height\":{:.4}}}",
                    p.confidence, p.x, p.y, p.width, p.height
                )
            })
            .collect();
        println!(
            "{{\"photo\":\"{}\",\"imageWidth\":{},\"imageHeight\":{},\"boxes\":[{}]}}",
            path, outcome.image_width, outcome.image_height, boxes.join(",")
        );
    }
}
