from unittest import TestCase
from unittest.mock import patch,MagicMock
import player,app_windows
URLS=['https://lordfilm.vc/123-demo.html']
class Player(TestCase):
    def test_only_direct(self):
        for url in ['https://lordfilm-win.biz/index.php?do=search','https://lordfilm.vc.evil.me/1-film.html','https://www.google.com/search?q=lordfilm','http://lordfilm.vc/2-film.html','https://lordfilm.vc/1-test.html?redirect=evil']:
            self.assertFalse(player.open_movie(url))
    def test_pages(self):
        for url in URLS:self.assertTrue(player.ALLOWED.fullmatch(url))
    def test_launch(self):
        c=MagicMock()
        c.js.side_effect=[URLS[0],True,{'started':True}]
        c.targets.return_value=[{'type':'iframe','url':'https://player.cdnvideohub.com/film'}]
        with patch('player.time.sleep'):
            self.assertTrue(player.route(c,URLS[0]))
    def test_other_frame(self):
        c=MagicMock()
        c.js.side_effect=[URLS[0],True]
        c.targets.return_value=[{'type':'iframe','url':'https://ads.example/film'}]
        with patch('player.time.sleep'),patch('player.time.monotonic',side_effect=[0,1,37]):
            self.assertFalse(player.route(c,URLS[0]))
        c.attach.assert_not_called()
    def test_window(self):
        self.assertEqual('cinema',app_windows.identify('brave-browser (temp)','EveCinema','browser'))
