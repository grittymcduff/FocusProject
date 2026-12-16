import ActivityKit
import CoreBluetooth
import SwiftUI

final class Scanner: NSObject, ObservableObject, CBCentralManagerDelegate, CBPeripheralDelegate {
    @Published var devices = [CBPeripheral]()
    @Published var status = "Bluetooth starting"
    @Published var sample: Engine.ContentState?
    @Published var active = false
    @Published var ready = false
    @Published var activityStatus = ""
    private var central: CBCentralManager!
    private var device: CBPeripheral?
    private var tx: CBCharacteristic?
    private var rx: CBCharacteristic?
    private var serviceID: CBUUID?
    private var writeID: CBUUID?
    private var notifyID: CBUUID?
    private var timer: Timer?
    private var buffer = Data()
    private var reader = Reader()
    private var activity: Activity<Engine>?
    private var lastUpdate = Date.distantPast
    private var pending = false
    private var deadline = Date.distantPast

    override init() {
        super.init()
        central = CBCentralManager(delegate:self, queue:.main)
        for old in Activity<Engine>.activities {
            Task { await old.end(nil, dismissalPolicy:.immediate) }
        }
    }
    func centralManagerDidUpdateState(_ central: CBCentralManager) {
        ready = central.state == .poweredOn
        stop(ready ? "Ready to scan" : "Bluetooth unavailable")
    }
    func stop(_ message: String = "Stopped") {
        timer?.invalidate()
        if central.isScanning { central.stopScan() }
        if let old = device { device = nil; central.cancelPeripheralConnection(old) }
        if let old = activity { Task { await old.end(nil, dismissalPolicy:.immediate) } }
        activity = nil
        activityStatus = ""
        sample = nil
        tx = nil
        rx = nil
        pending = false
        active = false
        devices = []
        status = message
    }
    func timeout(_ seconds: Double) {
        timer?.invalidate()
        deadline = Date().addingTimeInterval(seconds)
        timer = Timer.scheduledTimer(withTimeInterval:seconds, repeats:false) { [weak self] _ in
            self?.stop("Timed out. Check adapter and ignition.")
        }
    }
    func scan(_ ids: [String]) {
        guard ready, !active else { return }
        let pattern = "^(?:[A-Fa-f0-9]{4}|[A-Fa-f0-9]{8}|[A-Fa-f0-9]{8}-(?:[A-Fa-f0-9]{4}-){3}[A-Fa-f0-9]{12})$"
        guard ids.count == 3, ids.allSatisfy({ $0.range(of:pattern,options:.regularExpression) != nil }) else {
            status = "Check the three UUIDs in the adapter manual."
            return
        }
        serviceID = CBUUID(string:ids[0])
        writeID = CBUUID(string:ids[1])
        notifyID = CBUUID(string:ids[2])
        active = true
        status = "Select your own adapter"
        central.scanForPeripherals(withServices:[CBUUID(string:ids[0])])
        timeout(45)
    }
    func centralManager(_ central: CBCentralManager, didDiscover p: CBPeripheral, advertisementData: [String:Any], rssi RSSI: NSNumber) {
        if central.isScanning && !devices.contains(p) { devices.append(p) }
    }
    func select(_ p: CBPeripheral) {
        guard devices.contains(p), device == nil else { return }
        central.stopScan()
        devices = []
        device = p
        p.delegate = self
        status = "Connecting"
        reader = Reader()
        central.connect(p)
        timeout(15)
    }
    func centralManager(_ central: CBCentralManager, didFailToConnect p: CBPeripheral, error: Error?) {
        if device === p { stop("Connection failed") }
    }
    func centralManager(_ central: CBCentralManager, didDisconnectPeripheral p: CBPeripheral, error: Error?) {
        if device === p { stop("Disconnected") }
    }
    func centralManager(_ central: CBCentralManager, didConnect p: CBPeripheral) {
        if device === p, let id = serviceID { p.discoverServices([id]) }
    }
    func peripheral(_ p: CBPeripheral, didDiscoverServices error: Error?) {
        guard device === p else { return }
        guard error == nil, let service = p.services?.first(where: { $0.uuid == serviceID }) else { stop("Service unavailable"); return }
        p.discoverCharacteristics(nil, for:service)
    }
    func peripheral(_ p: CBPeripheral, didDiscoverCharacteristicsFor s: CBService, error: Error?) {
        guard device === p else { return }
        tx = s.characteristics?.first { $0.uuid == writeID }
        rx = s.characteristics?.first { $0.uuid == notifyID }
        guard error == nil, let out = tx, let input = rx,
              out.properties.contains(.write) || out.properties.contains(.writeWithoutResponse),
              input.properties.contains(.notify) || input.properties.contains(.indicate) else {
            stop("Incompatible BLE characteristics"); return
        }
        p.setNotifyValue(true, for:input)
    }
    func peripheral(_ p: CBPeripheral, didUpdateNotificationStateFor c: CBCharacteristic, error: Error?) {
        guard device === p, c === rx else { return }
        guard error == nil, c.isNotifying else { stop("Notifications unavailable"); return }
        status = "Checking engine support"
        send()
    }
    private func send() {
        guard let p = device, let out = tx, !pending else { return }
        buffer.removeAll()
        pending = true
        timeout(7)
        p.writeValue(Data((reader.command+"\r").utf8), for:out,
                     type:out.properties.contains(.write) ? .withResponse : .withoutResponse)
    }
    func peripheral(_ p: CBPeripheral, didUpdateValueFor c: CBCharacteristic, error: Error?) {
        guard device === p, c === rx else { return }
        guard pending, Date() < deadline, error == nil, let chunk = c.value, buffer.count+chunk.count < 2048 else {
            stop("Unexpected adapter data"); return
        }
        buffer.append(chunk)
        guard buffer.contains(62) else { return }
        pending = false
        timer?.invalidate()
        guard let text = String(data:buffer, encoding:.ascii),
              text.split(separator:">",omittingEmptySubsequences:false).count == 2,
              text.trimmingCharacters(in:.whitespacesAndNewlines).hasSuffix(">") else {
            stop("Invalid response"); return
        }
        do {
            if let value = try reader.accept(text.replacingOccurrences(of:">",with:"")) {
                sample = value
                status = "Engine PCM · read only"
                if let current = activity, Date().timeIntervalSince(lastUpdate) >= 5 {
                    lastUpdate = Date()
                    Task { await current.update(ActivityContent(state:value, staleDate:value.time.addingTimeInterval(15))) }
                }
                timer = Timer.scheduledTimer(withTimeInterval:1, repeats:false) { [weak self] _ in self?.send() }
            } else { send() }
        } catch { stop("Unsupported or invalid PCM response. Check adapter and vehicle.") }
    }
    func startActivity() {
        guard let value = sample, Date().timeIntervalSince(value.time) < 10, activity == nil else { return }
        do {
            activity = try Activity.request(attributes:Engine(),content:ActivityContent(state:value,staleDate:value.time.addingTimeInterval(15)),pushType:nil)
            lastUpdate = Date()
            activityStatus = "Live Activity requested. Display timing depends on iOS."
        } catch { activityStatus = "Could not start. Check Live Activities settings." }
    }
}
