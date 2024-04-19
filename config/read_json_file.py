# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/04/11

# @Author : ben

import json
import os

read_yaml_path  = os.path.dirname(os.path.realpath(__file__))

readyamlPath = os.path.join(read_yaml_path, "case_number.json")

def read_json_file(file_path):


      with open(file_path, 'r', encoding='utf-8') as file:
        data1 = json.load(file)
        return data1








if __name__ == '__main__':

   data1 = read_json_file(readyamlPath)

   print(data1['casedata'][0][2]['reqParam'])
   # print(data1['headers'])
   print(data1['url'])
