# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/07/26

# @Author : ben
import requests

from common.get_token import get_token
from common.logger import Log
from testdate.read_json_file import read_json_file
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

    def update_user_data(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['user_update_url']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][0][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Success':

            return response.json()['tip']
        else:

            return f'更新用户信息失败{response.status_code}'
        # print(response.json())

    def update_user_data_null(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['user_update_url']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][1][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Fail':

            return response.json()['tip']
        else:

            return f'更新用户信息为空{response.status_code}'
        # print(response.json())

    def update_user_data_one(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['user_update_url']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][2][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Fail':

            return response.json()['tip']
        else:

            return f'更新用户信息为空{response.status_code}'
        # print(response.json())

    def update_user_data_enought(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['user_update_url']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][3][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Fail':

            return response.json()['tip']
        else:

            return f'更新用户信息失败{response.status_code}'
        # print(response.json())

    def update_user_avatar_success(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['user_update_url']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][4][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Success':

            return response.json()['tip']
        else:

            return f'更新用户头像失败{response.status_code}'
        # print(response.json())

    def update_user_avatar_null(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['user_update_url']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][5][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Success':

            return response.json()['tip']
        else:

            return f'更新用户头像失败{response.status_code}'
        # print(response.json())

    def update_user_avatar_third(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['user_update_url']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][6][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Success':

            return response.json()['tip']
        else:

            return f'更新用户头像失败{response.status_code}'
        # print(response.json())
    def push_switch_list(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['push_switch_list']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][7][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['list'][0]['switchStatus'] == True and response.json()['list'][1]['switchStatus'] == False and response.json()['list'][2]['switchStatus'] == False:

            return response.json()['tip']
        else:

            return f'获取推送列表的初始状态与默认不一致{response.json()['list']}'
        # print(response.json())

    def push_switch_update(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['push_switch_update']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][8][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Success！' :

            return response.json()['tip']
        else:

            return f'设置设备推送开关为开{response.json()}'
        # print(response.json())

    def push_switch_update_01(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['push_switch_update']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][9][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Success！' :

            return response.json()['tip']
        else:

            return f'设置设备推送开关为开{response.json()}'
        # print(response.json())

    def push_switch_update_02(self):

        access_token = get_token()

        base_url = read_json_file(MinePath)['push_switch_update']
        headers ={
            "Content-Type": "application/json",
            "Authorization": "{}".format(access_token)
        }
        body = read_json_file(MinePath)['casedata'][10][2]['reqParam']
        response = self.s.post(url = base_url,
                      json= body,headers=headers)

        if response.json()['tip'] == 'Success！' :

            return response.json()['tip']
        else:

            return f'设置设备推送开关为开{response.json()}'
        # print(response.json())



if __name__ == "__main__":
     s = requests.session()
     Jenkins(s).push_switch_update()
