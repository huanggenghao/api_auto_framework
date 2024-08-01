# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/07/26

# @Author : ben

import json
import os

read_yaml_path  = os.path.dirname(os.path.realpath(__file__))

readyamlPath = os.path.join(read_yaml_path, "register_login.json")

MinePath = os.path.join(read_yaml_path, "Mine.json")

earphonePath = os.path.join(read_yaml_path,"earphone.json")

information_centerPath = os.path.join(read_yaml_path,"information_center.json")

def read_json_file(file_path):


      with open(file_path, 'r', encoding='utf-8') as file:
        data1 = json.load(file)
        return data1




if __name__ == '__main__':

   data1 = read_json_file(earphonePath)
   # data2 = read_json_file(MinePath)

   # print(data1['casedata'][0][2]['reqParam'])
   # print(data2['casedata'][0][2]['reqParam'])
   print(data1['casedata'][0][2]['reqParam'])

   # print(data1['headers'])
   # print(data1['url'])
