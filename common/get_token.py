# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/04/12

# @Author : ben

import requests

def get_token():

# 定义请求头和请求体
    headers = {
      'Accept': '*/*',
      'Accept-Encoding': 'gzip, deflate, br, zstd',
      'Accept-Language': 'zh-CN,zh;q=0.9',
      'Connection': 'keep-alive',
      'Content-Type': 'application/x-www-form-urlencoded',
      'Host': 'portal-qa.fano.ai',
      'Origin': 'https://portal-qa.fano.ai',
      'Referer': 'https://portal-qa.fano.ai/',
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36',
}

    data = {
      'grant_type': 'password',
      'client_id': 'Portal',
    # 'client_secret': 'your_client_secret',
        'scope':'openid',
      'username': 'ben',
      'password': '123456',
}

    url = 'https://portal-qa.fano.ai/iam/realms/fanolabs/protocol/openid-connect/token'

# 发送 POST 请求
    response = requests.post(url, headers=headers, data=data)

# 打印响应信息
#     print(response.status_code)
    print(response.json()['access_token'])
    return response




if __name__ == "__main__":
    a=get_token()
    print(a.json()['access_token'])