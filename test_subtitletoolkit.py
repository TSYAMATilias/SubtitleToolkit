import unittest
import tempfile
from pathlib import Path
from subtitletoolkit import Cue, read, write, shift, cut, timestamp

class Tests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            cues=[Cue(1000,2500,'Hello\nWorld')]
            for ext in ['srt','vtt']:
                p=Path(d)/('test.'+ext)
                write(p,cues)
                self.assertEqual(read(p),cues)
    def test_shift(self):
        self.assertEqual(shift([Cue(100,200,'a'),Cue(500,1500,'b')],-1000),[Cue(0,500,'b')])
    def test_cut(self):
        self.assertEqual(cut([Cue(100,3000,'a')],1000,2000),[Cue(0,1000,'a')])
    def test_timestamp(self):
        self.assertEqual(timestamp('01:02:03,456'),3723456)

if __name__=='__main__': unittest.main()
