import os, unittest
BASE=os.path.dirname(os.path.abspath(__file__))
html=open(os.path.join(BASE,"index.html")).read()
class T(unittest.TestCase):
    def test_features(self):
        for s in ["webkitCompassHeading","webkitCompassAccuracy","Figure-8","declEst","GPS COURSE","requestPermission","wakeLock"]:
            self.assertIn(s,html)
    def test_declination_fit(self):
        # mirror of JS: -5 -0.58*(lon+87)+0.05*(lat-40)
        f=lambda lat,lon:-5-0.58*(lon+87)+0.05*(lat-40)
        self.assertAlmostEqual(f(42.87,-85.86),-5.5,delta=1.0)  # Hudsonville ~-6
        self.assertAlmostEqual(f(40.7,-74),-12.5,delta=1.5)     # NYC ~-13
        self.assertAlmostEqual(f(47.6,-122.3),15.8,delta=1.5)   # Seattle ~+15
    def test_true_default_no_options_no_pan(self):
        self.assertIn("let mode='true'",html)
        self.assertNotIn("btnMag",html); self.assertNotIn("btnTrue",html)
        self.assertIn("overflow:hidden",html); self.assertIn("touch-action:pan-y",html)
        self.assertIn("Orientation permission granted",html)
        self.assertIn("start(true)",html)
    def test_needle_degrees_no_notes(self):
        # one joined long red-north / white-south needle, shared center
        self.assertIn('id="needleNorth" points="120,28 112,120 128,120" fill="#e11d48"',html)
        self.assertIn('id="needleSouth" points="120,212 112,120 128,120"',html)
        self.assertIn("south:'#ffffff'",html)  # white south needle in dark scheme
        # degree amounts around the outside every 30 degrees, ticks every 5
        self.assertIn("d+=5",html); self.assertIn("d+=30",html); self.assertIn("107*Math.sin",html)
        self.assertIn('viewBox="0 0 240 240"',html); self.assertIn('id="lubber"',html)
        for gone in ["Ad-free","tailnet only","no account, no ads"]:
            self.assertNotIn(gone,html)
        # on-load status must not falsely claim orientation was granted
        self.assertIn("Tap Start once to grant iOS motion permission",html)
        self.assertIn("Heading live",html)
    def test_appified_no_header_fills_window(self):
        # Aero app-ification (Dec 27, 2026): no in-app name header or
        # instructions prose, dial scales to the window, no scrollbar,
        # auto light/dark, no orientation button without a sensor.
        for gone in ["<h1","headerNote","Long red needle points north",
                     "padding:92px","width:min(100%,400px)"]:
            self.assertNotIn(gone,html)
        self.assertIn("prefers-color-scheme:light",html)
        self.assertIn("color-scheme:light dark",html)
        self.assertIn("buildRose",html)
        self.assertIn("scheme.addEventListener('change',buildRose)",html)
        self.assertIn("height:100%",html)
        self.assertIn("calc(100dvh - 235px)",html)   # dial scales maximized
        self.assertIn("@media (min-width:760px)",html)  # stats side column
        # Start only where a permission API exists; calibrate only with
        # a sensor (touch + orientation API); both hidden in markup so
        # desktop never flashes them.
        self.assertIn("needsPermission",html)
        self.assertIn("sensorCapable",html)
        self.assertIn("pointer: coarse",html)
        self.assertIn('<button id="start" hidden>',html)
        self.assertIn('<button id="calBtn" class="secondary" hidden>',html)
        self.assertIn("No heading sensor here",html)
    def test_version(self):
        self.assertEqual(open(os.path.join(BASE,"VERSION")).read().strip(),"1.3.0")
        self.assertIn("v1.3.0",html)
if __name__=="__main__": unittest.main()
