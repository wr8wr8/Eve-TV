import unittest
from unittest.mock import patch
import cinema as c

class Voice(unittest.TestCase):
    def test_phrase(self):
        for text,expected in [
            ('Я хочу смотреть Гарри Поттер сериал',('гарри поттер','сериал','')),
            ('Включи мне сериал Гарри Поттер на Лордфильме',('гарри поттер','сериал','')),
            ('Давай посмотрим фильм Интерстеллар 2014 года',('интерстеллар','фильм','2014')),
            ('Покажи Гарри Поттер 1 сезон 2 серия',('гарри поттер','сериал','')),
            ('Хочу посмотреть фильм 1917',('1917','фильм','')),
            ('Открой Один дома',('один дома','','')),
            ('Вруби нам Гарри Поттера сериал на лорд фильме',('гарри поттер','сериал','')),
            ('Хочу посмотреть Властелина колец',('властелин колец','','')),
            ('Сериал Игра престолов',('игра престолов','сериал','')),
            ('Найди фильм Дюна 2021',('дюна','фильм','2021'))]:
            with self.subTest(text=text):self.assertEqual(c.parse(text),expected)
        for t in (None, ' ', 'включи фильм', 'я'*181):
            with self.assertRaises(ValueError):c.parse(t)
    def test_match(self):
        result='<title>LordFilm</title><input name="story"><a href="/123-title-2026.html"><img alt="Название"></a>'
        entry='<title>Название (2026) смотреть онлайн</title><h1>Название (сериал)</h1><iframe>'
        for kind,year,ok in [('фильм','',False),('сериал','2025',False),('сериал','2026',True)]:
            with patch.object(c,'fetch',side_effect=[result,entry]):
                self.assertEqual(bool(c.catalogue(c.SEEDS[0],('название',kind,year))[0]),ok)
        with patch.object(c,'fetch',return_value=result.replace('/123','https://bad.example/123')):
            self.assertFalse(c.catalogue(c.SEEDS[0],('название','',''))[0])
    def test_domains(self):
        for s in ['lordfilm.test.evil.com','127.0.0.1','lordfilm.test@host.net','notlordfilm.com','localhost']:
            self.assertFalse(c.domain(s))
        with patch.object(c,'catalogue',return_value=None),patch.object(c,'discover',return_value=[]):
            self.assertTrue(c.resolve(('дюна','фильм','')).startswith('https://www.google.com/search?'))
if __name__=='__main__':unittest.main()
