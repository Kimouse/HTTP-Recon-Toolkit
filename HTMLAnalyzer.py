from HTTPClient import HTTPClient
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib.parse import urlparse
from sqldb import sqldb
sql = sqldb()
v = HTTPClient()
class HTMLA():
    def __init__(self,http):
        if not hasattr(v, 'session'):
            self.v = http

    def exlinks(self):
        v = self.v
        internal_links = []
        external_links =[]
        dumper = v.session.get(v.study_quest)
        finder = dumper.text
        sql.all_dump(dumper,v.study_quest)
        soup = BeautifulSoup(finder, 'html.parser')
        links = soup.find_all('a')
        for link in links:
            finded = link.get('href')
            if not finded:
                continue
            inex_link = urljoin(v.study_quest, finded)
            netmain = urlparse(v.study_quest)
            netwoin = urlparse(inex_link)
            if netmain.netloc == netwoin.netloc:
                internal_links.append(finded)
            if netmain.netloc != netwoin.netloc:
                external_links.append(finded)
        while True:
            print('1. Отобразить внутринние ссылки | 2. Отобразить внешние ссылки | 0. Выход')
            try:
                answ = int(input('Введите вариант цифрой: '))
            except ValueError:
                print('Цифровое значение!')
                continue
            if answ == 1:
                for inte in internal_links:
                    print(f'Внутренняя ссылка: {inte}')
            if answ == 2:
                for exte in external_links:
                    print(f'Внешняя ссылка: {exte}')
            if answ == 0:
                internal_links.clear()
                external_links.clear()
                break

    def conlinkls(self):
        v = self.v
        dump = v.session.get(v.study_quest)
        text = dump.text
        sql.all_dump(dump,v.study_quest)
        soup = BeautifulSoup(text, 'html.parser')
        
        scripts = soup.find_all('script')
        link_href_rel =  soup.find_all('link')
        img_src = soup.find_all('img')
        iframe_src = soup.find_all('iframe')
        
        sc_l = []
        lhr_h_l = []
        lhr_r_l = []
        ims_l = []
        ifs_l = []

        for tag in scripts + link_href_rel + img_src + iframe_src:
            if tag.name == 'script':
                sc_l.append(tag.get('src'))
            elif tag.name == 'link':
                lhr_h_l.append(tag.get('href'))
                lhr_r_l.append(tag.get('rel'))
            elif tag.name == 'img':
                ims_l.append(tag.get('src'))
            elif tag.name == 'iframe':
                ifs_l.append(tag.get('src'))
        while True:
            print('1. Вывести <scripts><src> | 2. Вывести <link><href/rel> | 3. Вывевести <img><src> | 4. Вывести <iframe><src> | 0. Выход')
            try:
                answ = int(input('Введите значение цифрой: '))
            except ValueError:
                print('ЦИФРОЙ!')
                continue
            if answ == 1:
                for scl in sc_l:
                    print(scl)
            elif answ == 2:
                for lhrh,lhrr in zip(lhr_h_l, lhr_r_l):
                    print(f'HREF: {lhrh} | REL: {lhrr}')
            elif answ == 3:
                for ims in ims_l:
                    print(ims)
            elif answ == 4:
                for ifsl in ifs_l:
                    print(ifsl)
            elif answ == 0:
                sc_l.clear()
                lhr_r_l.clear()
                lhr_h_l.clear()
                ims_l.clear()
                ifs_l.clear()
                break

    def htmlforms(self):
        v = self.v
        selinkdump = v.session.get(v.study_quest)
        selink = selinkdump.text
        sql.all_dump(selinkdump,v.study_quest)
        soup = BeautifulSoup(selink, 'html.parser')
        data_form = {
        'vaf_l':[],
        'vai_l':[],
        'vab_l':[],
        'vaf_a_l':[],
        'vaf_m_l':[],
        'vai_t_l':[],
        'vai_n_l':[],
        'vai_p_l':[],
        'vab_t_l':[]
        }

        vaform = soup.find_all('form')
        vainput = soup.find_all('input')
        vabutton = soup.find_all('button')
        for tag in vaform + vainput + vabutton:
            if tag.name == 'form':
                data_form['vaf_l'].append(tag)
                data_form['vaf_a_l'].append(tag.get('action'))
                data_form['vaf_m_l'].append(tag.get('method'))
            elif tag.name == 'input':
                data_form['vai_l'].append(tag)
                data_form['vai_t_l'].append(tag.get('type'))
                data_form['vai_n_l'].append(tag.get('name'))
                data_form['vai_p_l'].append(tag.get('placeholder'))
            elif tag.name == 'button':
                data_form['vab_l'].append(tag)
                data_form['vab_t_l'].append(tag.get('type'))

        while True:
            print('1. Отобразить <form>(action)(method) | 2. Отобразить <input>(type)(name)(placeholder) | 3. Отобразить <button>(type) | 0. Выход')
            try:
                answ = int(input('Введите значение цифрой!'))
            except ValueError:
                print('Цифрой!')
                continue
            if answ == 1:
                print(f'FORM: {data_form['vaf_l']} | ACTION: {data_form['vaf_a_l']} | METHOD: {data_form['vaf_m_l']}')
            if answ == 2:
                print(f'INPUT: {data_form['vai_l']} | TYPE: {data_form['vai_t_l']} | NAME: {data_form["vai_n_l"]}, PLACEHOLDER: {data_form['vai_p_l']}')
            if answ == 3:
                print(f'BUTTON {data_form['vab_l']} | TYPE: {data_form['vab_t_l']}')
            if answ == 0:
                break
                