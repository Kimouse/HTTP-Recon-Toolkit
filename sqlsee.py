import sqlite3
from urllib.parse import urlparse, urljoin
class sqlsee():
    def __init__(self):
        self.sqlbase = sqlite3.connect('httprt.db')
        self.sqlcursor = self.sqlbase.cursor()
    
    def http_view(self):
        self.sqlcursor.execute('''
        SELECT * From http
        ''')
        for i in self.sqlcursor.fetchall():
                print(f'ID: {i[0]}\nДата и время: {i[1]}\nURL: {i[2]}\nМетод: {i[3]}\nСтатус код: {i[4]}\nВремя ответа: {i[5]}\nТип контента: {i[6]}\nСервер: {i[7]}\nУстановленные куки: {i[8]}\nОтправленные куки: {i[9]}\n')

    def links_view(self):
        self.sqlcursor.execute('SELECT * From links')
        fetch = self.sqlcursor.fetchall()
        main_urls = []
        in_urls = []
        ex_urls = []
        for f in fetch :
            if f[2] not in main_urls:
                main_urls.append(f[2])
            if f[3] not in in_urls:
                in_urls.append(f[3])
            if f [4] not in ex_urls:
                ex_urls.append(f[4])
        for m in main_urls:
            print(f'\nОснованя ссылка: {m}\n')
            mainp = urlparse(m)
            for i in in_urls:
                if i is None:
                    continue
                prep = urljoin(m, i)
                inp = urlparse(prep)
                if mainp.netloc == inp.netloc:
                    print(f'Внутренняя ссылка:{i}')
            for e in ex_urls:
                if e is None:
                    continue
                prep = urljoin(m, e)
                ext = urlparse(prep)
                if mainp.netloc != ext.netloc:
                    print(f'Внешняя ссылка: {e}')
        in_urls.clear()
        main_urls.clear()
        ex_urls.clear()

    def forms_view(self):
        self.sqlcursor.execute('SELECT * From forms')
        for f in self.sqlcursor.fetchall():
            print(f'ID: {f[0]}\nДата и время: {f[1]}\nACTION: {f[2]}\nMETHOD: {f[3]}\nINPUT: {f[4]}\nNAME: {f[5]}\nTYPE: {f[6]}\n')

    def destroy(self):
        while True:
            print('1. Удалить http | 2. Удалить links | 3. Удалить forms | 0. Выход')
            try:
                answ = int(input('Введите варинат цифрой:'))
            except ValueError:
                print('ЦИФРОЙ!')
                continue
            if answ == 1:
                self.sqlcursor.execute('DROP TABLE IF EXISTS http')
                self.sqlbase.commit()
                print('Таблица http удалена!')
            if answ == 2:
                self.sqlcursor.execute('DROP TABLE IF EXISTS links')
                self.sqlbase.commit()
                print('Таблица links удалена!')
            if answ == 3:
                self.sqlcursor.execute('DROP TABLE IF EXISTS forms')
                self.sqlbase.commit()
                print('Таблица forms удалена!')
            if answ == 0:
                break
            else:
                print('Выбран не верный ответ!')