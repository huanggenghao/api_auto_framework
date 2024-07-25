# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/04/10

# @Author : ben


# import os
#
# import yaml
#
# config_yaml_path  = os.path.dirname(os.path.realpath(__file__))
#
# configyamlPath = os.path.join(config_yaml_path, "config.yaml")
#
#
# class GetYamlData:
#
#
#    def __init__(self, fileDir):
#
#
#       self.fileDir = fileDir
#
#
#    def get_yaml_data(self):
#     """
#     获取 yaml 中的数据
#     :param: fileDir:
#     :return:
#     """
#
#     if os.path.exists(self.fileDir):
#
#        data = open(self.fileDir, 'r', encoding='utf-8')
#
#        res = yaml.load(data, Loader=yaml.FullLoader)
#
#        return res
#
#     else:
#
#        raise FileNotFoundError("文件路径不存在")
#
#
#
#
#
#
#
# if __name__ == '__main__':
#
#  data = GetYamlData(configyamlPath).get_yaml_data()
#
#  print(data['host'])
#
