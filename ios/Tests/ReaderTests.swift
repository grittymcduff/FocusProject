import XCTest
@testable import Workshop

final class ReaderTests: XCTestCase {
    func testSupportedChannels() throws {
        var r = Reader()
        _ = try r.accept("ELM327")
        while r.command.hasPrefix("AT") { _ = try r.accept("OK") }
        XCTAssertThrowsError(try r.accept("7E8 06 41 00 08 00 00 00"))
        _ = try r.accept("7E8 06 41 00 08 10 00 00")
        XCTAssertEqual(r.command, "010C")
        XCTAssertNil(try r.accept("7E8 04 41 0C 0C 80"))
        let point = try XCTUnwrap(r.accept("7E8 03 41 05 83"))
        XCTAssertEqual(point.rpm, 800)
        XCTAssertEqual(point.coolant, 91)
        XCTAssertEqual(r.command, "010C")
    }
    func testRejectsUnrelatedAndIncompleteFrames() {
        for raw in ["NO DATA","7E9 04 41 0C 0C 80","7E8 04 41 0C 0C","7E8 41 0C 00 00\r7E8 41 0C FF FF"] {
            XCTAssertThrowsError(try Reader.payload(raw,pid:"0C",count:2))
        }
    }
}
