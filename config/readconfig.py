# -*- coding: utf-8 -*-            
# @Author : ben
# @Time : 2023/11/6 10:36

# 3.导入模块
import os
import codecs
import configparser

cur_path  = os.path.dirname(os.path.realpath(__file__))
configPath = os.path.join(cur_path, "cfg.ini")
conf = configparser.ConfigParser()
conf.read(configPath,encoding="utf-8")

smpt_server = conf.get("email", "smtp_server")
port = conf.get("email", "port")
sender = conf.get("email", "sender")
psw = conf.get("email", "psw")
receiver = conf.get("email", "receiver")

