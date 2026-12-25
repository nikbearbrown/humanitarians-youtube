// Serialize one string with serde_json (Rust's standard JSON library), the way a
// Rust service writes a tool call's text into a prompt. Prints the bytes.
fn main() {
    let text = std::env::args().nth(1).expect("usage: emoji_json <text>");
    let out = serde_json::to_string(&text).unwrap();
    println!("{}", out);
}
