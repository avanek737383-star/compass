# Compass

Compass service on Andrew's NUC at
https://nucwol3-ssd.taile72a68.ts.net:8497/ (internal 127.0.0.1:8131).

- Rotating compass rose with one joined long red-north / white-south needle,
  degree numbers every 30° around the outside (ticks every 5°), blue top marker,
  big digital heading + cardinal; no in-app name header (the Aero/launcher
  window already names it), dial scales to fill the window, stats sit in a
  side column on desktop and under the dial on phone, no scrollbar
- Magnetic heading from iOS `webkitCompassHeading` (accuracy shown) or
  absolute device orientation elsewhere
- True heading estimate: magnetic + CONUS declination fit from GPS
  position (~±2°, labeled as estimate); GPS course shown while moving
- Figure-8 calibration instructions with accuracy guidance
- Stale readings dim instead of faking 0°; screen wake lock; PWA manifest
- Service Launcher card (Tools); auto light/dark follows the system scheme
  (dial palette included); the Start/calibrate buttons only appear where a
  heading sensor exists (iOS permission API, or touch + orientation API) —
  desktop shows an honest "no heading sensor here" instead

## Changelog
- v1.3.0 (2026-12-27): Aero app-ification — name header and instructions prose removed, dial scales to the window (maximized included), stats side column on desktop / single column on phone, no unnecessary scrollbar, auto light/dark, orientation-permission and calibrate buttons hidden on desktop (no sensors), calibration guidance kept as an overlay. Phone heading/GPS/calibration behavior unchanged.
- v1.2.0 (2026-12-25): joined long red-north/white-south needle on a dark dial, degree numbers every 30° around the outside, ad-free/tailnet notes removed, header centered and aligned to the card column, on-load orientation status no longer falsely claims permission was granted (tap-Start wording until granted, then "Heading live").
- v1.1.1 (2026-12-25): header note explains needle + degree readout; start attempted on load (heading listeners + location prompt immediately, Start tap only for first-time iOS orientation grant).
- v1.1.0 (2026-12-25): true heading is the default and only dial mode (Magnetic/True buttons removed; magnetic still shown in stats, dial falls back to magnetic labeled as such until GPS declination arrives); page locked against horizontal pan (dial fits card, overflow-x hidden, pan-y touch); orientation-vs-location permission state explained on start.
- v1.0.0 (2026-12-17): initial service, launcher card, portfolio entry.
