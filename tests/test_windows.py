import os,tempfile,unittest,threading
from unittest.mock import patch
import app_windows as w

class TestWindows(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        env=patch.dict(os.environ,XDG_RUNTIME_DIR=tmp.name)
        env.start();self.addCleanup(env.stop)
    def test_existing(self):
        for key in [*w.APPS,*w.SITES]:
            with patch.object(w,'clients',return_value=[(key,'0x32'),(key,'0x20')]),patch.object(w,'spawn') as sp,patch.object(w,'activate') as focus:
                self.assertEqual(w.launch(key),'0x32')
                focus.assert_called_once_with('0x32');sp.assert_not_called()
    def test_double(self):
        entered=threading.Event();release=threading.Event()
        def fake(args):entered.set();release.wait(3)
        with patch.object(w,'clients',side_effect=[[],[('brave','0x55')]]),patch.object(w,'spawn',side_effect=fake) as sp:
            t=threading.Thread(target=w.launch,args=('brave',));t.start()
            self.assertTrue(entered.wait(2));w.launch('brave');release.set();t.join()
            sp.assert_called_once_with(['brave-browser'])
    def test_voice(self):
        with patch.object(w,'clients',return_value=[('brave','0x32')]),patch.object(w,'spawn') as sp,patch.object(w,'activate') as focus,patch.object(w,'output',side_effect=['50','FULLSCREEN']):
            w.launch('brave','https://example.org/')
            focus.assert_called_once_with('0x32')
            sp.assert_called_once_with(['brave-browser','https://example.org/'])
    def test_class(self):
        self.assertEqual(w.identify('www.youtube.com','Brave-browser','pop-up'),'youtube')
        self.assertIsNone(w.identify('brave-browser','Brave-browser','pop-up'))
        self.assertEqual(w.identify('brave-browser','Brave-browser','browser'),'brave')
        self.assertEqual(w.identify('Prizrak-Box','com.legiz-ru.prizrak-box',''),'prizrak')
        self.assertEqual(w.identify('eve-wifi','XTerm',''),'wifi')
if __name__=='__main__':unittest.main()
