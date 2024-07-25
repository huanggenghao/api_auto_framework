# -*- coding: utf-8 -*-            
# @Author : ben
# @Time : 2024/4/3 10:33
# 3.导入模块

import requests
from common.logger import Log
from config.read_json_file import read_json_file
# 禁用安全请求警告
import urllib3
from common.get_token import get_token

from config.read_json_file import readyamlPath

urllib3.disable_warnings()
import warnings

warnings.simplefilter("ignore", ResourceWarning)


class Jenkins():
    log = Log()

    def __init__(self,s):
        s = requests.session()  # 全局参数
        self.s = s


    def check_login_passage_error(self):

        # access_token = get_token()

        base_url = read_json_file(readyamlPath)['login_url']
        # headers ={
        #     "Content-Type": "application/json",
        #     "Authorization": "{}".format(access_token)
        # }
        body = read_json_file(readyamlPath)['casedata'][0][2]['reqParam']
        res2 = self.s.post(url = base_url,
                      json= body)


        if res2.json()['code'] == 20006:

            code1 =res2.json()['code']

            return code1
        else:
            return f'The result did not meet expectations{res2.status_code}'

    def check_login_passage_null(self):

        # access_token = get_token()

        base_url = read_json_file(readyamlPath)['login_url']

        body = read_json_file(readyamlPath)['casedata'][1][2]['reqParam']
        res2 = self.s.post(url = base_url,
                      json= body)

        if res2.json()['code'] == 10010:

            code2 =res2.json()['code']

            return code2
        else:
            return f'The result did not meet expectations{res2.status_code}'

    def check_login_passage_exist(self):

        # access_token = get_token()

        base_url = read_json_file(readyamlPath)['login_url']

        body = read_json_file(readyamlPath)['casedata'][2][2]['reqParam']
        res2 = self.s.post(url = base_url,
                      json= body)

        # print(res2.status_code,res2.json()['code'])

        if res2.json()['code'] == 40008:

            code3 =res2.json()['code']

            return code3
        else:
            return f'The result did not meet expectations{res2.status_code}'



if __name__ == "__main__":
     s = requests.session()
     Jenkins(s).check_login_passage_error()
     Jenkins(s).check_login_passage_null()
     Jenkins(s).check_login_passage_exist()
