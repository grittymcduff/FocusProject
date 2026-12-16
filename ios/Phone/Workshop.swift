import SwiftUI
import CoreBluetooth

@main
struct Workshop: App {
    @StateObject private var scanner = Scanner()
    @AppStorage("service") private var service = ""
    @AppStorage("write") private var write = ""
    @AppStorage("notify") private var notify = ""
    @State private var confirmed = false

    var body: some Scene {
        WindowGroup {
            NavigationStack {
                Form {
                    Section("Engine monitor") {
                        Text(scanner.status)
                        if let sample = scanner.sample {
                            TimelineView(.periodic(from:.now, by:1)) { tick in
                                Gauges(sample:sample, stale:tick.date.timeIntervalSince(sample.time) > 10)
                            }
                            if scanner.activityStatus.isEmpty {
                                Button("Start CarPlay Live Activity") { scanner.startActivity() }
                            } else { Text(scanner.activityStatus) }
                        }
                        if scanner.active {
                            Button("Stop and disconnect",role:.destructive) { scanner.stop() }
                        }
                    }
                    if !scanner.active {
                        Section("BLE adapter UUIDs from vendor") {
                            TextField("Advertised service",text:$service)
                            TextField("Write to scanner",text:$write)
                            TextField("Receive notifications",text:$notify)
                        }.autocorrectionDisabled().textInputAutocapitalization(.characters)
                        Section {
                            Text("Experimental. Use only while parked outdoors with the parking brake set. For ELM-compatible BLE and 11-bit CAN engine controllers. No Ariya EV support.")
                            Toggle("Parked with compatible engine and adapter",isOn:$confirmed)
                            Button("Find adapter") {
                                scanner.scan([service,write,notify])
                                confirmed = false
                            }.disabled(!confirmed || !scanner.ready)
                        }
                    }
                    ForEach(scanner.devices,id:\.identifier) { device in
                        Button((device.name ?? "Adapter")+" · "+String(device.identifier.uuidString.prefix(6))) {
                            scanner.select(device)
                        }
                    }
                }.navigationTitle("Workshop")
            }
        }
    }
}
