# !/usr/bin/env python
import unittest
import warnings

import requests

from case.earphone_information import Jenkins
from common.logger import Log


# -*- coding: utf-8 -*-

# @Time : 2024/07/31

# @Author : huanggenghao



class TestJenkins(unittest.TestCase):
    log = Log()

    def setUp(self):
        warnings.simplefilter("ignore", ResourceWarning)
        s = requests.session()
        self.jenkins = Jenkins(s)

    def test_get_h5_information(self):
        '''获取h5耳机说明书'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.earphone_information_flow(925994607524962304)
        self.log.info("登陆手机账号15992213991")
        self.log.info("连接h5耳机")
        self.log.info("进入更多")
        self.log.info("查看h5耳机说明书")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_get_t3_pro_information(self):
        '''获取t3 pro耳机说明书'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.earphone_information_flow(927442686274351104)
        self.log.info("登陆手机账号15992213991")
        self.log.info("连接t3 pro耳机")
        self.log.info("进入更多")
        self.log.info("查看t3 pro耳机说明书")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_get_h6_pro_information(self):
        '''获取h6 pro耳机说明书'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.earphone_information_flow(927443095978160128)
        self.log.info("登陆手机账号15992213991")
        self.log.info("连接h6 pro耳机")
        self.log.info("进入更多")
        self.log.info("查看h6 pro耳机说明书")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_get_p3_information(self):
        '''获取p3耳机说明书'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.earphone_information_flow(934671368550416384)
        self.log.info("登陆手机账号15992213991")
        self.log.info("连接p3耳机")
        self.log.info("进入更多")
        self.log.info("查看p3耳机说明书")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_get_max5c_information(self):
        '''获取max 5c耳机说明书'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.earphone_information_flow(925997015143538688)
        self.log.info("登陆手机账号15992213991")
        self.log.info("连接mac 5c耳机")
        self.log.info("进入更多")
        self.log.info("查看mac 5c耳机说明书")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_get_mac5_information(self):
        '''获取mac5耳机说明书'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.earphone_information_flow(925995115073495040)
        self.log.info("登陆手机账号15992213991")
        self.log.info("连接mac5耳机")
        self.log.info("进入更多")
        self.log.info("查看mac5耳机说明书")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")
    def test_get_t6_information(self):
        '''获取t6耳机说明书'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.earphone_information_flow(925994896852246528)
        self.log.info("登陆手机账号15992213991")
        self.log.info("连接t6耳机")
        self.log.info("进入更多")
        self.log.info("查看t6耳机说明书")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")