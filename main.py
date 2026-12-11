from APIRecon import API
from sqlsee import sqlsee
from HTMLAnalyzer import HTMLA
from HTTPClient import HTTPClient
from ResponseAnalyzer import RA
hc = HTTPClient()
if not hasattr(hc, 'session'):
    hc.study()
a = API(hc)
se = sqlsee()
ha = HTMLA(hc)
ra = RA(hc)

while True:
    print('1. Меню API RECON | 2. Меню HTML ANALYZER | 3. Меню HTTP CLIENT | 4. Меню RESPONSE ANALYZER | 5. Меню работы с sql | 6. Изменить ссылку для работы | 0. Выход')
    try:
        answ = int(input('Введите вариант цифрой: '))
    except ValueError:
        print('ЦИФРОЙ!')
        continue
    if answ == 1:
        while True:
            print('1. Поиск предположительных API | 2. JSON Analyzer | 0. Выход')
            try:
                answ_ra = int(input('Введите вариант цифрой: '))
            except ValueError:
                print('ЦИФРОЙ!')
                continue
            if answ_ra == 1:
                a.searchapi()
            elif answ_ra == 2:
                a.jsonanalyz()
            elif answ_ra == 0:
                break
            else:
                print('Неверный вариант!')
    elif answ == 2:
        while True:
            print('1. Просмотр внутренних/внешний ссылок | 2. Просмотр форм с ссылкам | 3. Просмотр форм | 0. Выход')
            try:
                answ_ha = int(input('Введите вариант цифрой: '))
            except ValueError:
                print('ЦИФРОЙ!')
                continue
            if answ_ha == 1:
                ha.exlinks()
            elif answ_ha == 2:
                ha.conlinkls()
            elif answ_ha == 3:
                ha.htmlforms()
            elif answ_ha == 0:
                break
            else:
                print('Не верный вариант!')
    elif answ == 3:
        while True:
            print('1. Отправка запроса | 2. Работа с заголовками | 3. Работа с cookie | 4. Просмотр редиректов | 0. Выход')
            try:
                answ_hc = int(input('Введите вариант цифрой: '))
            except ValueError:
                print('ЦИФРОЙ!')
                continue
            if answ_hc == 1:
                hc.request()
            elif answ_hc == 2:
                hc.header()
            elif answ_hc == 3:
                hc.cookie()
            elif answ_hc == 4:
                hc.redirects()
            elif answ_hc == 0:
                break
            else:
                print('Не верный вариант!')
    elif answ == 4:
        while True:
            print('1. Информация о заголовках | 2. Узнать тип объекта | 0. Выход')
            try:
                answ_raa = int(input('Введите вариант цифрой: '))
            except ValueError:
                print('ЦИФРОЙ!')
                continue
            if answ_raa == 1:
                ra.infos()
            elif answ_raa == 2:
                ra.output()
            elif answ_raa == 0:
                break
            else:
                print('Не верный вариант!')
    elif answ == 5:
        while True:
            print('1. Просмотр http(информация о сайте) | 2. Просмотр links(внутренние и внешние ссылки) | 3. Просмотр forms(просмотр основых forms) | 4. Меню очистки таблиц | 0. Выход')
            try:
                answ_sq = int(input('Введите вариант цифрой!'))
            except ValueError:
                print('ЦИФРОЙ!')
                continue
            if answ_sq == 1:
                se.http_view()
            elif answ_sq == 2:
                se.links_view()
            elif answ_sq == 3:
                se.forms_view()
            elif answ_sq == 4:
                se.destroy()
            elif answ_sq == 0:
                break
            else:
                print('Не верный вариент')
    elif answ == 6:
        hc.study()
    elif answ == 0:
        break
    else:
        print('Не верный вариант!')
