from HTTPClient import HTTPClient
import requests
from sqldb import sqldb
v = HTTPClient()
sql = sqldb()
class RA():
    def __init__(self, http):
        if not hasattr(v, 'session'):
            self.v = http

    def infos(self):
        v = self.v
        server = False
        ct = False
        self.info = v.session.get(v.study_quest)
        for i in self.info.headers.items():
            if 'Server' in i:
                print(f'Информация о сервере: {i[1]}')
                server = True
            if 'Content-Type' in i:
                print(f'Content-Type: {i[1]}')
                ct = True
        if not server:
            print('Информация о сервере не найдена!')
        if not ct:
            print('Content-Type не найден!')
        print(f'Время ответа: {self.info.elapsed}')
        sql.all_dump(self.info,v.study_quest)

    def output(self):
        v = self.v
        self.out = v.session.get(v.study_quest)
        s = self.out.status_code
        try:
            if s != 404:
                print(self.out.json())
                print('Сылка является json')
            elif s == 404:
                print('Ошибка 404')
        except requests.exceptions.JSONDecodeError:
            if s != 404:
                print(self.out.text)
                print('Сылка является текст объектом')
            elif s == 404:
                print('Ошибка 404')
        sql.all_dump(self.out,v.study_quest)