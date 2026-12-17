// Prints every line of text macOS Vision finds in an image, as JSON: pixel boxes with the origin at the top left.
// Built and run by scripts/ocr-figure.sh.
import Foundation
import Vision
import AppKit

guard CommandLine.arguments.count == 2,
      let img = NSImage(contentsOfFile: CommandLine.arguments[1]),
      let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
    FileHandle.standardError.write("usage: ocr-figure <image>\n".data(using: .utf8)!)
    exit(2)
}
let width = Double(cg.width), height = Double(cg.height)
let request = VNRecognizeTextRequest()
request.recognitionLevel = .accurate
request.recognitionLanguages = ["zh-Hans", "en-US"]
request.usesLanguageCorrection = false
request.minimumTextHeight = 0.008
try VNImageRequestHandler(cgImage: cg, options: [:]).perform([request])

var lines: [[String: Any]] = []
for observation in request.results ?? [] {
    guard let candidate = observation.topCandidates(1).first else { continue }
    let b = observation.boundingBox
    lines.append(["text": candidate.string, "x": Int(b.minX * width), "y": Int((1 - b.maxY) * height),
                  "w": Int(b.width * width), "h": Int(b.height * height)])
}
// Reading order: top to bottom, then left to right within a row.
lines.sort { a, b in
    let ay = a["y"] as! Int, by = b["y"] as! Int
    return abs(ay - by) > 12 ? ay < by : (a["x"] as! Int) < (b["x"] as! Int)
}
let json = try JSONSerialization.data(withJSONObject: ["width": Int(width), "height": Int(height), "lines": lines])
print(String(data: json, encoding: .utf8)!)
