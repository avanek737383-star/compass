import os, unittest
BASE=os.path.dirname(os.path.abspath(__file__))
html=open(os.path.join(BASE,"index.html")).read()
class T(unittest.TestCase):
    def test_features(self):
        for s in ["webkitCompassHeading","webkitCompassAccuracy","Figure-8","declEst","GPS COURSE","requestPermission","wakeLock","92px"]:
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
        self.assertIn("overflow-x:hidden",html); self.assertIn("touch-action:pan-y",html)
        self.assertIn("width:min(100%,400px)",html)
        self.assertIn("Orientation permission granted",html)
        self.assertIn("headerNote",html); self.assertIn("start(true)",html)
    def test_needle_degrees_header_no_notes(self):
        # one joined long red-north / white-south needle, shared center
        self.assertIn('id="needleNorth" points="120,28 112,120 128,120" fill="#e11d48"',html)
        self.assertIn('id="needleSouth" points="120,212 112,120 128,120" fill="#ffffff"',html)
        # degree amounts around the outside every 30 degrees, ticks every 5
        self.assertIn("d+=5",html); self.assertIn("d+=30",html); self.assertIn("107*Math.sin",html)
        self.assertIn('viewBox="0 0 240 240"',html); self.assertIn('id="lubber"',html)
        # ad-free / tailnet notes removed from the page
        for gone in ["Ad-free","tailnet only","no account, no ads"]:
            self.assertNotIn(gone,html)
        # header centered and aligned to the same column as the cards
        self.assertIn("h1{font-size:22px;margin:0;text-align:center}",html)
        self.assertIn("max-width:560px;margin-left:auto;margin-right:auto",html)
        self.assertIn("Long red needle points north, long white needle points south",html)
        # on-load status must not falsely claim orientation was granted
        self.assertIn("Orientation: tap Start once to grant iOS motion permission",html)
        self.assertIn("Heading live — orientation OK",html)
    def test_version(self):
        self.assertEqual(open(os.path.join(BASE,"VERSION")).read().strip(),"1.2.0")
        self.assertIn("v1.2.0",html)
if __name__=="__main__": unittest.main()
