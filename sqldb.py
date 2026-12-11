import sqlite3
from datetime import datetime 
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from itertools import zip_longest

class sqldb():
    def __init__(self):
        self.datetime = datetime.now()
        self.http = sqlite3.connect('httprt.db')
        self.forms = sqlite3.connect('httprt.db')
        self.links = sqlite3.connect('httprt.db')
        self.httpcursor = self.http.cursor()
        self.formscursor = self.forms.cursor()
        self.linkscursor = self.links.cursor()
        
        self.httpcursor.execute('''CREATE TABLE IF NOT EXISTS http (
        id INTEGER PRIMARY KEY,
        DATE_TIME TEXT,
        URL TEXT,
        METHOD TEXT,
        STATUS_CODE TEXT,
        TIME_ANSWER TEXT,
        CONTENT_TYPE TEXT,
        SERVER TEXT,
        SET_COOKIE TEXT,
        REQ_COOKIE TEXT
        )''')
        self.http.commit()

        self.linkscursor.execute('''CREATE TABLE IF NOT EXISTS links (
        id INTEGER PRIMARY KEY,
        DATE_TIME TEXT,
        MAIN_URL TEXT,
        INTERNAL_URL TEXT,
        EXTERNAL_URL TEXT
        )''')
        self.links.commit()
    
        self.formscursor.execute('''CREATE TABLE IF NOT EXISTS forms (
        id INTEGER PRIMARY KEY,
        DATE_TIME TEXT,
        ACTION TEXT,
        METHOD TEXT,
        INPUT TEXT,
        NAME TEXT,
        TYPE TEXT
        )''')
        self.forms.commit()
    
    def add_http_sql(self, datetime, url, method, statuscode, timeanswer, contenttype, server, setcookie, reqcookie):
        self.httpcursor.execute('''
        INSERT INTO http(DATE_TIME, URL, METHOD, STATUS_CODE, TIME_ANSWER, CONTENT_TYPE, SERVER, SET_COOKIE, REQ_COOKIE)
        VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''',(datetime, url, method, statuscode, timeanswer, contenttype, server, setcookie, reqcookie))
        self.http.commit()

    def add_links_sql(self, datetime, mainurl, internalurl, externalurl):
        self.linkscursor.execute('''
        INSERT INTO links(DATE_TIME, MAIN_URL, INTERNAL_URL, EXTERNAL_URL)
        VALUES(?, ?, ?, ?)
        ''',(datetime, mainurl, internalurl, externalurl))
        self.links.commit()

    def add_forms_sql(self, datetime, action, method, input, name, type):
        self.formscursor.execute('''
        INSERT INTO forms(DATE_TIME, ACTION, METHOD, INPUT, NAME, TYPE)
        VALUES(?, ?, ?, ?, ?, ?)
        ''',(datetime, action, method, input, name, type))
        self.forms.commit()
    
    def add_http(self, response,target):
        self.datetime = datetime.now()
        self.seska = response
        self.target = target
        self.method = self.seska.request.method
        self.status_code = self.seska.status_code
        self.time_answer = self.seska.elapsed.total_seconds()
        self.content_type = self.seska.headers.get('Content-Type')
        self.server = self.seska.headers.get('Server')
        self.set_cookie = str(self.seska.headers.get('Set-Cookie'))
        self.req_cookie = self.seska.request.headers.get('Cookie')
        
        
        self.add_http_sql(self.datetime, self.target, self.method, self.status_code, self.time_answer, self.content_type, self.server, self.set_cookie, self.req_cookie)
    
    def add_links(self, response, target):
        self.datetime = datetime.now()
        internal_link = []
        external_link = []
        
        objectf = response
        soup = BeautifulSoup(objectf.text, 'html.parser')
        main_tag = soup.find_all('a')
        main_link = (target)
        pars_main_link = urlparse(main_link)
        
        for main in main_tag:
            finded_link = main.get('href')
            if not finded_link:
                continue
            comp_finded_link = urljoin(main_link, finded_link)
            pars_comp_finded_link = urlparse(comp_finded_link)
            if pars_comp_finded_link.netloc == pars_main_link.netloc:
                internal_link.append(finded_link)
            if pars_comp_finded_link.netloc != pars_main_link.netloc:
                external_link.append(finded_link)
        
        for i, e in zip_longest(internal_link, external_link):
            if i is None:
                i = None
            if i is not None:
                i = str(i)
            self.add_links_sql(
                datetime=self.datetime, 
                mainurl=target,
                internalurl=i,
                externalurl=e
                )
        internal_link.clear()
        external_link.clear()

    def add_form(self, response):
        self.datetime = datetime.now()
        objectl = response
        soup = BeautifulSoup(objectl.text, 'html.parser')
        
        action_l = []
        method_l = []
        input_l = []
        name_l = []
        type_l = []
        
        form = soup.find_all('form')
        for f in form:
            action_l.append(f.get('action'))
            method_l.append(f.get('method'))

        
        inputs = soup.find_all('input')
        for i in inputs:
            name_l.append(i.get('name'))
            type_l.append(i.get('type'))
            input_l.append(str(i))

        for act, met, inp, nam, typ in zip_longest(action_l, method_l, input_l, name_l, type_l):
            self.add_forms_sql(self.datetime, act, met, inp, nam, typ)

    def all_dump(self, response, target):
        self.add_http(response, target)
        self.add_links(response, target)
        self.add_form(response)