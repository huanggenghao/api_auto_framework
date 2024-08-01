# !/usr/bin/env python
import unittest
import warnings

import requests

from case.information_center import Jenkins
from common.logger import Log


# -*- coding: utf-8 -*-

# @Time : 2024/08/1

# @Author : huanggenghao



class TestJenkins(unittest.TestCase):
    log = Log()

    def setUp(self):
        warnings.simplefilter("ignore", ResourceWarning)
        s = requests.session()
        self.jenkins = Jenkins(s)

    def test_system_all_read(self):
        '''系统通知点击全部已读'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.information_center(1,'zh_CN')
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到首页")
        self.log.info("进入消息中心")
        self.log.info("系统通知点击全部已读按钮")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_device(self):
        '''设备推送点击全部已读'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.information_center(3,'zh_CN')
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到首页")
        self.log.info("进入消息中心")
        self.log.info("设备推送点击全部已读")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_device_sharing(self):
        '''设备分享点击全部已读'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.information_center(4,'zh_CN')
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到首页")
        self.log.info("进入消息中心")
        self.log.info("设备分享点击全部已读")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_system_all_read_english(self):
        '''系统通知点击全部已读'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.information_center(1,'en_US')
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到首页")
        self.log.info("进入消息中心")
        self.log.info("系统通知点击全部已读按钮")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_device_english(self):
        '''设备推送点击全部已读'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.information_center(3,'en_US')
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到首页")
        self.log.info("进入消息中心")
        self.log.info("设备推送点击全部已读")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_device_sharing_english(self):
        '''设备分享点击全部已读'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.information_center(4,'en_US')
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到首页")
        self.log.info("进入消息中心")
        self.log.info("设备分享点击全部已读")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
