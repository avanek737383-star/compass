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
        self.assertIn("width:min(100%,380px)",html)
        self.assertIn("Orientation permission granted",html)
        self.assertIn("headerNote",html); self.assertIn("start(true)",html)
    def test_version(self):
        self.assertEqual(open(os.path.join(BASE,"VERSION")).read().strip(),"1.1.1")
        self.assertIn("v1.1.1",html)
if __name__=="__main__": unittest.main()
