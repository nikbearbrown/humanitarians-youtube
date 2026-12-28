//! perf_check — how long Gavia's detector takes per photo, single-pass and tiled.
//! A companion to examples/evaluate.rs, written for the 2026-12-04 weekly reel
//! ("Test It Before Apple Does"). Same Detector, same model, same defaults the
//! app uses; only the timing is new.
//!
//! ```sh
//! cargo run --release --example perf_check -- --split <val.txt> [--runs 3] [--model path.onnx]
//! ```
//!
//! Prints, per photo: size, tiles, and the median wall time of `--runs` calls to
//! `Detector::detect` (the call the app makes when you open a photo), then the
//! median / p95 / max over the split for each mode and the cost per tile.

use std::path::{Path, PathBuf};
use std::time::Instant;

use gavia_lib::detection::detector::default_thread_count;
use gavia_lib::detection::preprocess::TileSettings;
use gavia_lib::detection::{DetectOptions, Detector};

fn median(v: &mut [f64]) -> f64 {
    v.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let n = v.len();
    if n % 2 == 1 { v[n / 2] } else { (v[n / 2 - 1] + v[n / 2]) / 2.0 }
}

fn pct(v: &mut [f64], p: f64) -> f64 {
    v.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let i = ((p / 100.0) * (v.len() as f64 - 1.0)).round() as usize;
    v[i]
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let value = |flag: &str| {
        args.iter().position(|a| a == flag).and_then(|i| args.get(i + 1)).cloned()
    };
    let split = value("--split").expect("usage: perf_check --split <val.txt> [--runs 3]");
    let runs: usize = value("--runs").and_then(|v| v.parse().ok()).unwrap_or(3);
    let model = value("--model").map(PathBuf::from).unwrap_or_else(|| {
        Path::new(env!("CARGO_MANIFEST_DIR")).join("resources/models/loon_v1.onnx")
    });

    let images: Vec<PathBuf> = std::fs::read_to_string(&split)
        .unwrap_or_else(|e| panic!("{split}: {e}"))
        .split_whitespace()
        .map(PathBuf::from)
        .collect();

    let threads = default_thread_count();
    let t0 = Instant::now();
    let detector = Detector::load(&model, Some(threads), TileSettings::default())
        .unwrap_or_else(|e| panic!("{e}"));
    let load_s = t0.elapsed().as_secs_f64();
    println!("model {} · provider {} · {threads} threads", model.display(), detector.provider());
    println!("model load {:.3} s · {} photos · {runs} runs each, median kept\n", load_s, images.len());

    let bytes: Vec<Vec<u8>> = images.iter().map(|p| std::fs::read(p).unwrap()).collect();
    // One warm-up call so the first photo doesn't carry ONNX Runtime's first-run cost.
    let opt = |tiled| DetectOptions { confidence_threshold: None, iou_threshold: None, tiling: Some(tiled) };
    let t1 = Instant::now();
    detector.detect(&bytes[0], opt(false)).unwrap();
    println!("first call (warm-up) {:.3} s\n", t1.elapsed().as_secs_f64());

    println!("{:<28} {:>11} {:>9} {:>6} {:>9} {:>6}", "photo", "size", "single s", "tiles", "tiled s", "loons");
    let (mut single, mut tiled, mut per_tile) = (Vec::new(), Vec::new(), Vec::new());
    let mut total_tiles = 0usize;
    for (path, b) in images.iter().zip(&bytes) {
        let mut time = |t: bool| {
            let mut ts = Vec::new();
            let mut last = None;
            for _ in 0..runs {
                let s = Instant::now();
                let o = detector.detect(b, opt(t)).unwrap();
                ts.push(s.elapsed().as_secs_f64());
                last = Some(o);
            }
            (median(&mut ts), last.unwrap())
        };
        let (s, o1) = time(false);
        let (t, o2) = time(true);
        single.push(s);
        tiled.push(t);
        total_tiles += o2.tiles_processed;
        per_tile.push(t / o2.tiles_processed as f64);
        let name = path.file_name().unwrap().to_string_lossy();
        let name: String = name.chars().take(28).collect();
        println!(
            "{:<28} {:>5}x{:<5} {:>9.3} {:>6} {:>9.3} {:>6}",
            name, o1.image_width, o1.image_height, s, o2.tiles_processed, t, o1.predictions.len()
        );
    }
    let n = images.len();
    println!();
    println!("single-pass  median {:.3} s · p95 {:.3} s · max {:.3} s · total {:.2} s",
        median(&mut single.clone()), pct(&mut single.clone(), 95.0),
        single.iter().cloned().fold(0.0, f64::max), single.iter().sum::<f64>());
    println!("tiled        median {:.3} s · p95 {:.3} s · max {:.3} s · total {:.2} s",
        median(&mut tiled.clone()), pct(&mut tiled.clone(), 95.0),
        tiled.iter().cloned().fold(0.0, f64::max), tiled.iter().sum::<f64>());
    println!("tiles        {total_tiles} over {n} photos · median {:.3} s per tile", median(&mut per_tile));
}
