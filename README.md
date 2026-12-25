# Compass

Ad-free compass service on Andrew's NUC, tailnet-only at
https://nucwol3-ssd.taile72a68.ts.net:8497/ (internal 127.0.0.1:8131).

- Rotating compass rose with fixed needle, big digital heading + cardinal
- Magnetic heading from iOS `webkitCompassHeading` (accuracy shown) or
  absolute device orientation elsewhere
- True heading estimate: magnetic + CONUS declination fit from GPS
  position (~±2°, labeled as estimate); GPS course shown while moving
- Figure-8 calibration instructions with accuracy guidance
- Stale readings dim instead of faking 0°; screen wake lock; PWA manifest
- Service Launcher card (Tools), top padding clears Awake/X overlay

## Changelog
- v1.1.1 (2026-12-25): header note explains needle + degree readout; start attempted on load (heading listeners + location prompt immediately, Start tap only for first-time iOS orientation grant).
- v1.1.0 (2026-12-25): true heading is the default and only dial mode (Magnetic/True buttons removed; magnetic still shown in stats, dial falls back to magnetic labeled as such until GPS declination arrives); page locked against horizontal pan (dial fits card, overflow-x hidden, pan-y touch); orientation-vs-location permission state explained on start.
- v1.0.0 (2026-12-17): initial service, launcher card, portfolio entry.
