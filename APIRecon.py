from HTTPClient import HTTPClient
from urllib.parse import urljoin
import requests
import json
from sqldb import sqldb
sql = sqldb()
v = HTTPClient()


class API():
    def __init__(self, http):
        if not hasattr(v, 'session'):
            self.v = http

    def searchapi(self):
        v = self.v
        apiinfo = [
            '/api/',
            '/api/v1/',
            '/api/v2/',
            '/api/users',
            '/api/posts',
            '/api/products',
            '/api/login',
            '/api/auth',
            '/api/search',
            '/api/status',

            '/v1/',
            '/v2/',
            '/v3/',
            '/v1/users',
            '/v1/posts',
            '/v1/auth',

            '/rest/',
            '/rest/v1/',
            '/graphql',
            '/graphql/',

            '/wp-json/',
            '/wp-json/wp/v2/',
            '/wp-json/wp/v2/posts',
            '/wp-json/wp/v2/users',

            '/openapi.json',
            '/swagger.json',
            '/api-docs',
            '/docs',
        ]
        finded_links = []
        print('Парсер активирован. Ожидайте')
        for perep in apiinfo:
            c = urljoin(v.study_quest, perep)
            g = v.session.get(c)
            if g.status_code != 404:
                finded_links.append(perep)
        print('(Если содержится вся база в ответе, скорее всего поисковик enpoints не сработал)')
        print('Возможные enpoints: ')
        dumpik = v.session.get(v.study_quest)
        sql.all_dump(dumpik,v.study_quest)
        
        for findk in finded_links:
            keyjson = []
            datam = []
            finurl = urljoin(v.study_quest, findk)
            templink = v.session.get(finurl)
            typelink = templink.headers.get('Content-Type', '')
            if typelink == '':
                typelink = 'NO INFORMATION'
            try:
                if isinstance(templink.json(), dict):
                    for key in templink.json().keys():
                        keyjson.append(key)
                if isinstance(templink.json(), list):
                    for massiv in templink.json():
                        datam.append(massiv)
            except json.decoder.JSONDecodeError:
                print('Ошибка!')
                continue
            print(f'API: {findk} | Статус код: {templink.status_code} | Тип страницы: {typelink} | Развертка ключей: \n {keyjson} | Развертка масива: \n {json.dumps(datam, indent=2, ensure_ascii=False)}')
        if not finded_links:
            print('Не найдено!')
        sql.all_dump(dumpik,v.study_quest)

    def jsonanalyz(self):
        v = self.v
        self.flag_save = False
        try:
            dump = v.session.get(v.study_quest)
            self.anal = dump.json()
        except requests.exceptions.JSONDecodeError:
            print('Цель не является json')
            return
        if isinstance(self.anal, dict):
            print('Объект словарь!')
            print(f'Ключи словаря: {self.anal.keys()}')
            for key, value in self.anal.items():
                if isinstance(value, dict):
                    print('Вложенность = словарь')
                    self.flag_save = True
                    print('Файл с json сохранен!')
                if isinstance(value, list):
                    print('Вложеность = лист')
                    for vs in value:
                        print(vs)
        if isinstance(self.anal, list):
            print('Объект масив!')
            print(f'Количество объектов: {len(self.anal)}')
            for i in self.anal:
                print(i)
                if isinstance(i, dict):
                    for key, value in i.items():
                        print('Вложенность = словарь')
                        self.flag_save = True
                        print('Файл с json сохранен!')
                if isinstance(i, list):
                    print('Вложеность = лист')
                    for vs in i:
                        print(vs)
        if self.flag_save:
             with open ('jsondata.json', 'w',) as jsondata:
                json.dump(self.anal,jsondata, indent=1,ensure_ascii=False)
        sql.all_dump(dump,v.study_quest)

