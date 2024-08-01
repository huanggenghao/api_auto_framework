# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/08/1

# @Author : huanggenghao

import requests

from common.get_token import get_token
from common.logger import Log
from testdate.read_json_file import read_json_file, information_centerPath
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

    def information_center(self, information_type,language):
        access_token = get_token()
        information_center_url = read_json_file(information_centerPath)['information_center']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        if information_type == 1 and language == 'zh_CN':
            body = read_json_file(information_centerPath)['casedata'][0][2]['reqParam']
            response = self.s.post(url=information_center_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'系统通知全部已读失败{response.status_code}'
            # print(response.json())
        elif information_type == 3 and language == 'zh_CN':
            body = read_json_file(information_centerPath)['casedata'][1][2]['reqParam']
            response = self.s.post(url=information_center_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'设备推送全部已读失败{response.status_code}'
            # print(response.json())
        elif information_type == 4 and language == 'zh_CN':
            body = read_json_file(information_centerPath)['casedata'][2][2]['reqParam']
            response = self.s.post(url=information_center_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'设备分享全部已读失败{response.status_code}'
            # print(response.json())
        elif information_type == 1 and language == 'en_US':
            body = read_json_file(information_centerPath)['casedata'][3][2]['reqParam']
            response = self.s.post(url=information_center_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'系统通知全部已读失败{response.status_code}'
            # print(response.json())
        elif information_type == 3 and language == 'en_US':
            body = read_json_file(information_centerPath)['casedata'][4][2]['reqParam']
            response = self.s.post(url=information_center_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'设备推送全部已读失败{response.status_code}'
            # print(response.json())
        elif information_type == 4 and language == 'en_US':
            body = read_json_file(information_centerPath)['casedata'][5][2]['reqParam']
            response = self.s.post(url=information_center_url,
                                   json=body, headers=headers)

            if response.json()['tip'] == 'Success！':

                return response.json()['tip']
            else:

                return f'设备分享全部已读失败{response.status_code}'
            # print(response.json())





if __name__ == "__main__":
     s = requests.session()
     r2 = Jenkins(s).information_center(1,'zh_CN')
     print(r2)