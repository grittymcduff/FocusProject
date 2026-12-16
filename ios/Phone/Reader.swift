import Foundation

// Same fixed 11-bit CAN addressing and ELM formatting as liveWorkshop.
struct Reader {
    static let setup = ["ATZ","ATE0","ATL0","ATS1","ATH1","ATSP6","ATCAF1","ATSH7E0","ATCRA7E8","0100"]
    var step = 0
    var rpm = 0
    var temperatureSupported = false
    var command: String {
        if step < Self.setup.count { return Self.setup[step] }
        return step == Self.setup.count ? "010C" : "0105"
    }
    enum Failure: Error { case invalid }
    static func payload(_ text: String, pid: String, count: Int) throws -> [Int] {
        let rows = text.uppercased().split(whereSeparator: { $0.isNewline })
            .map { $0.filter { !$0.isWhitespace } }.filter { $0.hasPrefix("7E8") }
        guard rows.count == 1 else { throw Failure.invalid }
        var frame = rows[0].dropFirst(3)
        if frame.hasPrefix("0\(count+2)") { frame = frame.dropFirst(2) }
        guard frame.hasPrefix("41"+pid), frame.count == 4+count*2 else { throw Failure.invalid }
        frame = frame.dropFirst(4)
        var bytes = [Int]()
        while !frame.isEmpty {
            guard let value = UInt8(frame.prefix(2), radix: 16) else { throw Failure.invalid }
            bytes.append(Int(value))
            frame = frame.dropFirst(2)
        }
        return bytes
    }
    mutating func accept(_ raw: String) throws -> Engine.ContentState? {
        let text = raw.uppercased()
        switch command {
        case "ATZ":
            guard ["ELM","STN","OBD"].contains(where: { text.contains($0) }) else { throw Failure.invalid }
        case "0100":
            let bits = try Self.payload(text, pid:"00", count:4)
            guard bits[1] & 16 != 0 else { throw Failure.invalid }
            temperatureSupported = bits[0] & 8 != 0
        case "010C":
            let bytes = try Self.payload(text, pid:"0C", count:2)
            rpm = (bytes[0]*256+bytes[1])/4
            if !temperatureSupported { return Engine.ContentState(rpm:rpm, coolant:nil, time:Date()) }
        case "0105":
            let value = try Self.payload(text, pid:"05", count:1)[0]-40
            step = Self.setup.count
            return Engine.ContentState(rpm:rpm, coolant:value, time:Date())
        default:
            guard text.split(whereSeparator: { $0.isWhitespace }).last == "OK" else { throw Failure.invalid }
        }
        step += 1
        return nil
    }
}
