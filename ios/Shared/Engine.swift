import ActivityKit
import SwiftUI

struct Engine: ActivityAttributes {
    struct ContentState: Codable, Hashable {
        let rpm: Int
        let coolant: Int?
        let time: Date
    }
}

struct Gauges: View {
    let sample: Engine.ContentState
    let stale: Bool
    var body: some View {
        HStack {
            VStack(alignment: .leading) {
                Text(stale ? "STALE" : "OBD-II").font(.caption.bold())
                Text(sample.time, style: .time).font(.caption2)
            }
            Spacer()
            Text(stale ? "—" : "\(sample.rpm)").font(.title.bold())
            Text("rpm").font(.caption)
            Spacer()
            Text(stale ? "—" : sample.coolant.map { "\($0)°C" } ?? "—").font(.title2.bold())
        }.monospacedDigit().minimumScaleFactor(0.6).lineLimit(1).padding(10)
    }
}
