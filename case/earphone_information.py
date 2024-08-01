# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/07/31

# @Author : huanggenghao

import requests

from common.get_token import get_token
from common.logger import Log
from testdate.read_json_file import read_json_file, earphonePath
# 禁用安全请求警告
import urllib3

from testdate.read_json_file import MinePath

urllib3.disable_warnings()
import warnings

warnings.simplefilter("ignore", ResourceWarning)


class Jenkins():
    log = Log()

    def __init__(self,s):
        s = requests.session()  # 全局参数
        self.s = s

    def earphone_information_flow(self, earphone_type):
        access_token = get_token()
        earphone_information_url = read_json_file(earphonePath)['earphone_information']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        if earphone_type == 925994607524962304:
            body = read_json_file(earphonePath)['casedata'][0][2]['reqParam']
            response = self.s.post(url=earphone_information_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'获取h5耳机说明书失败{response.status_code}'
            # print(response.json())
        elif earphone_type == 927442686274351104:
            body = read_json_file(earphonePath)['casedata'][1][2]['reqParam']
            response = self.s.post(url=earphone_information_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'获取t3 pro耳机说明书失败{response.status_code}'
            # print(response.json())
        elif earphone_type == 927443095978160128:
            body = read_json_file(earphonePath)['casedata'][2][2]['reqParam']
            response = self.s.post(url=earphone_information_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'获取h6 pro耳机说明书失败{response.status_code}'
            # print(response.json())
        elif earphone_type == 934671368550416384:
            body = read_json_file(earphonePath)['casedata'][3][2]['reqParam']
            response = self.s.post(url=earphone_information_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'获取p3耳机说明书失败{response.status_code}'
            # print(response.json())
        elif earphone_type == 925997015143538688:
            body = read_json_file(earphonePath)['casedata'][4][2]['reqParam']
            response = self.s.post(url=earphone_information_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'获取mac 5c耳机说明书失败{response.status_code}'
            # print(response.json())
        elif earphone_type == 925995115073495040:
            body = read_json_file(earphonePath)['casedata'][5][2]['reqParam']
            response = self.s.post(url=earphone_information_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'获取mac 5耳机说明书失败{response.status_code}'
            # print(response.json())
        elif earphone_type == 925994896852246528:
            body = read_json_file(earphonePath)['casedata'][6][2]['reqParam']
            response = self.s.post(url=earphone_information_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'获取t6耳机说明书失败{response.status_code}'
            # print(response.json())





if __name__ == "__main__":
     s = requests.session()
     r2 = Jenkins(s).earphone_information_flow(925994607524962304)
     print(r2)