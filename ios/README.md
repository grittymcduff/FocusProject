# Workshop for iPhone and CarPlay

Experimental source for iOS 26 and newer. Requires a Mac with Xcode 26, signing, and an iPhone. No signed binary or App Store release is included. Swift syntax has been parsed on Linux. Compilation, unit tests, adapter behavior and CarPlay presentation still require Apple hardware or tooling.

The iPhone starts a [Live Activity that CarPlay can display](https://developer.apple.com/carplay/). iOS controls visibility and updates. This is a compact status view, without a dedicated CarPlay app icon or interactive diagnostic controls. The web dashboard runs independently.

## Compatibility

- Use a documented BLE serial ELM-compatible adapter with a known advertised service UUID and write and notification characteristic UUIDs. Some vendors use proprietary authentication, Wi-Fi, or classic Bluetooth. Those devices are unsupported.
- Requires 11-bit 500 kbit/s CAN and a standard engine PCM at 7E8 supporting mode 01 engine RPM. Coolant is optional. No EV battery data, manufacturer commands, code clearing or remote server. The Ariya is unsupported.
- Readings are experimental. Use while safely parked outdoors. Follow the vehicle manual and rely on factory instrumentation. Never use the controls while driving.

## Build and run

1. Install [XcodeGen](https://github.com/yonaskolb/XcodeGen). From this folder run `xcodegen generate` and open `Workshop.xcodeproj`.
2. Choose unique bundle identifiers in project.yml before generating if necessary. Keep the extension identifier prefixed with the app identifier. Select your signing team for both targets in Xcode. Run the Workshop scheme tests with Command-U.
3. Install on the iPhone using Xcode. Allow Bluetooth and Live Activities. Enter the three UUIDs from the adapter manufacturer's documentation. Select only your own scanner.
4. Once a valid reading appears, tap **Start CarPlay Live Activity** on the phone. Connect CarPlay and view Dashboard. Check the time and source before using a reading. Stop and disconnect in the phone app when finished.
5. Compare stationary readings with an independent scan tool using [the field checklist](../HARDWARE_VALIDATION.md). Verify disconnects, phone lock, app suspension, missing coolant, stale data and reconnect. The phone requests updates about every five seconds and sets a 15-second stale date. iOS can throttle or suspend updates. Continuous background streaming is unverified.

Only UUID preferences persist in the app. Live Activities can expose readings on the Lock Screen and in CarPlay. No VIN or location is requested.
