# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/07/23

# @Author : huanggenghao

import requests

def get_token():

# 定义请求头和请求体

    json = {
      'account': '15992213991',
      'password': 'abcd1234',
      'merchantId':'100000000000000000',
      'phoneCode': '86'
}

    url = 'https://dpt-cn-dev.ugreeniot.com/app/user/login'
# 发送 POST 请求
    response = requests.post(url, json=json)

# 打印响应信息
    token = response.json()['info']['token']
    # print(token)
    return token





if __name__ == "__main__":
    print(get_token())