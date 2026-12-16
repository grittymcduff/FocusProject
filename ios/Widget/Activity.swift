import WidgetKit
import ActivityKit
import SwiftUI

@main
struct EngineActivity: Widget {
    var body: some WidgetConfiguration {
        ActivityConfiguration(for: Engine.self) { context in
            Gauges(sample: context.state, stale: context.isStale)
        } dynamicIsland: { context in
            DynamicIsland {
                DynamicIslandExpandedRegion(.center) {
                    Gauges(sample: context.state, stale: context.isStale)
                }
            } compactLeading: {
                Text("RPM")
            } compactTrailing: {
                Text(context.isStale ? "—" : String(context.state.rpm))
            } minimal: {
                Text(context.isStale ? "—" : "OBD")
            }
        }.supplementalActivityFamilies([.small])
    }
}
