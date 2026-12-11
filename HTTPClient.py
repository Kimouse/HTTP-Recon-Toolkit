import requests
from sqldb import sqldb
sql = sqldb()
class HTTPClient():
    def study(self):
        self.method = 'GET'
        params = {}
        self.study_questi = input('Введите ссылку для иследования: ')
        tt = self.study_questi.startswith(('http://', 'https://'))
        if not tt:
            self.study_questi = 'https://' + self.study_questi
        try:
            requests.get(self.study_questi)
            self.session = requests.Session()
        except requests.exceptions.SSLError:
            self.session = requests.Session()
            self.session.verify = False
        except requests.exceptions.ConnectionError:
            print('Ошибка соединения с сервером!')
            return
        except requests.exceptions.InvalidURL:
            print('Неверный URL')
            return
        
        print('Нужно ли использовать params?(например per_page:3, page:2)')
        print('1. Да | 2. Нет')
        while True:
            try:
                need_par = int(input('Введите ответ цифрой: '))
                break
            except ValueError:
                print('Введеный ответ не является приемлемым')
        while True:
            if need_par == 1:
                while True:
                    print('0. Для выхода')
                    par_key = input('Введите ключ: ')
                    if par_key == '0':
                        break
                    par_maen = input('Введите значение: ')
                    params[par_key] = par_maen
                self.requestik = requests.Request(
                    'GET',
                    self.study_questi,
                    params=params
                    )
                prepared = self.requestik.prepare()
                self.study_quest = prepared.url
                params.clear()
                break
            elif need_par == 2:
                self.study_quest = self.study_questi
                break
            else:
                print('Не верное значение')
                break
        resp = self.session.get(self.study_quest)
        sql.all_dump(resp, self.study_quest)
    
    def request(self):
        self.response = self.session.options(self.study_quest)
        allowed_met = self.response.headers.get('Allow')
        if allowed_met is not None:
            post_flag = 'POST' in allowed_met
            put_flag = 'PUT' in allowed_met
            patch_flag = 'PATCH' in allowed_met
            delete_flag = 'DELETE' in allowed_met
        else:
            post_flag = None
            put_flag = None
            patch_flag = None
            delete_flag = None
        
        print(f'None - неизвестно | False - Запрещено(Работа с методом не доступна) | True - Разрешено')
        print(f'Доступные методы: \n 1. POST:{post_flag} | 2. PUT:{put_flag} | 3. PATCH:{patch_flag} | 4. DELETE:{delete_flag}')

        
        while True:
            try:
                req_met = int(input('Введите нужный метод цифрой(0.Для выхода): '))
                break
            except ValueError:
                print('Введите цифрой')
        
        data={}
        
        if req_met == 1 and post_flag is not False:
            while True:
                print('0.Закончить составление словаря')
                key = input('Введите ключ значения: ')
                if key == '0':
                    break
                mean = input('Введите значение:')
                try:
                    mean = int(mean)
                except ValueError:
                    pass
                data[key] = mean
            self.response = self.session.post(self.study_quest, json=data)
            data.clear()
            print(f'Ответ сервера: {self.response.status_code}')
            sql.all_dump(self.response, self.study_quest)
        
        if req_met == 2 and put_flag is not False:
            while True:
                print('0.Закончить составление словаря')
                key = input('Введите ключ значения: ')
                if key == '0':
                    break
                mean = input('Введите значение:')
                try:
                    mean = int(mean)
                except ValueError:
                    pass
                data[key] = mean 
            self.response = self.session.put(self.study_quest, json=data)
            data.clear()
            sql.all_dump(self.response, self.study_quest)
        
        if req_met == 3 and patch_flag is not False:
            while True:
                print('0.Закончить составление словаря')
                key = input('Введите ключ значения: ')
                if key == '0':
                    break
                mean = input('Введите значение:')
                try:
                    mean = int(mean)
                except ValueError:
                    pass
                data[key] = mean 
            self.response = self.session.patch(self.study_quest, json=data)
            data.clear()
            sql.all_dump(self.response, self.study_quest)
        
        if req_met == 4 and delete_flag is not False:
            while True:
                print('0.Закончить составление словаря')
                key = input('Введите ключ значения: ')
                if key == '0':
                    break
                mean = input('Введите значение:')
                try:
                    mean = int(mean)
                except ValueError:
                    pass
                data[key] = mean 
            self.response = self.session.delete(self.study_quest, json=data)
            data.clear()
            sql.all_dump(self.response, self.study_quest)

    def header(self):
        self.response = self.session.get(self.study_quest)
        while True:
            print('1. Создать request headers | 2. Просмотр заголовков отправленые сервером | 0. Выход')
            try:
                answ = int(input('Введите вариант цифрой: '))
            except ValueError:
                print('Братишка не мороси давай цифрой')
                continue
            if answ == 1:
                head_data = {}
                while True:
                    print('0. Закончить создание словаря')
                    key_head = input('Введите ключ: ')
                    if key_head == '0':
                        break
                    mean_head = input('Введите значение: ')
                    head_data[key_head] = mean_head
                self.response = self.session.get(self.study_quest, headers=head_data)
                sql.all_dump(self.response, self.study_quest)
                for r in self.response.headers.items():
                     print(f'Имя: {r[0]} Значение: {r[1]}')
                print(f'Ответ сервера: {self.response.status_code}')
                head_data.clear()
            if answ == 2:
                for n in self.response.headers.items():
                        print(f'Имя: {n[0]} Значение: {n[1]}')
            if answ == 0:
                break

    def cookie(self):
        while True:
            print(f'1. Показать куки | 2. Отправить куки | 0. Выход')
            try:
                co_answ = int(input('Введите вариант цифрой: '))
            except ValueError:
                print('Цифрой братишка!')
                continue
            if co_answ == 1:
                self.cook = self.session.get(self.study_quest)
                print(self.cook.headers.get('Set-Cookie'))
                sql.all_dump(self.cook, self.study_quest)
            if co_answ == 2:
                temp_co = {}
                key_co = input('Введите ключ: ')
                mean_co = input('Введите значение: ')
                temp_co[key_co] = mean_co
                self.cook = self.session.get(self.study_quest, cookies=temp_co)
                print(f'Ответ сервера: {self.cook.status_code}')
                sql.all_dump(self.cook, self.study_quest)
                temp_co.clear()
            if co_answ == 0:
                break
        

    def redirects(self):
        self.req = self.session.get(self.study_quest)
        for redirect in self.req.history:
           print(f'URL: {redirect.url} | Статус код: {redirect.status_code}')
        if not self.req.history:
            print('Редиректы не обнаружены!')
        sql.all_dump(self.req, self.study_quest)