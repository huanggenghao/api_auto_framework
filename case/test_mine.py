# !/usr/bin/env python

# -*- coding: utf-8 -*-

# @Time : 2024/07/26

# @Author : huanggenghao

import unittest
import warnings

import requests

from case.Mine import Jenkins
from common.logger import Log


class TestJenkins(unittest.TestCase):
    log = Log()

    def setUp(self):
        warnings.simplefilter("ignore", ResourceWarning)
        s = requests.session()
        self.jenkins = Jenkins(s)

    def test_update_user_data(self):
        '''验证更新用户名称'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_data()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改昵称信息为13570368266")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_update_user_data_null(self):
        '''验证更新用户名称为空'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_data_null()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改昵称信息为空")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_update_user_data_one(self):
        '''验证更新用户名称为1'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_data_one()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改昵称信息为1")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_update_user_data_enought(self):
        '''验证更新用户名称为111111111111111111111111111111111'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_data_enought()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改昵称信息为1111111111111111111111111111111111")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_update_user_avatar_success(self):
        '''验证修改用户头像'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_avatar_success()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改用户头像")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_update_user_avatar_null(self):
        '''验证修改用户头像为默认头像'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_avatar_null()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改用户头像为空")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_update_user_avatar_third(self):
        '''验证修改用户昵称为30个字符'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_avatar_third()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改用户昵称刚好30个字符")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_push_switch_list(self):
        '''验证获取推送开关列表默认状态'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.push_switch_list()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入消息设置界面")
        self.log.info("查看消息设置默认值")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_push_switch_update(self):
        '''设备推送开关为开'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.push_switch_update()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入消息设置界面")
        self.log.info("设置推送开关为开")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_push_switch_update_01(self):
        '''设置设备分享为为关'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.push_switch_update_01()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入消息设置界面")
        self.log.info("设置设备分享为关")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_push_switch_update_02(self):
        '''设置系统通知为关'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.push_switch_update_02()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入消息设置界面")
        self.log.info("设置系统通知为关")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_android_china(self):
        '''检查安卓处于中文下检测到版本更新'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_android_china()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_android_china_invail(self):
        '''检查安卓处于中文下相同的versioncode检测不到新版本'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_android_china_invail()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "当前版本已经是最新！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_android_china_error(self):
        '''检查安卓处于中文下应用版本比较异常'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_android_china_error()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "应用版本比较异常！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_android_english(self):
        '''检查安卓处于英文下检测到版本更新'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_android_english()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("切换成英语")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_android_china_invail(self):
        '''检查安卓处于英文下相同的versioncode检测不到新版本'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_android_english_invail()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("切换成英语")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "当前版本已经是最新！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_android_china_error(self):
        '''检查安卓处于英文下应用版本比较异常'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_android_english_error()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("切换成英语")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "应用版本比较异常！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_check_version_update_ios_china(self):
        '''检查苹果处于中文下检测到版本更新'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_ios_china()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_ios_china_invail(self):
        '''检查苹果处于中文下相同的versioncode检测不到新版本'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_ios_china_invail()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "当前版本已经是最新！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_ios_china_error(self):
        '''检查苹果处于中文下应用版本比较异常'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_ios_china_error()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "应用版本比较异常！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_ios_english(self):
        '''检查苹果处于英文下检测到版本更新'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_ios_english()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("切换成英语")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_ios_china_invail(self):
        '''检查苹果处于英文下相同的versioncode检测不到新版本'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_ios_english_invail()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("切换成英语")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "当前版本已经是最新！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_check_version_update_ios_china_error(self):
        '''检查苹果处于英文下应用版本比较异常'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.check_version_update_ios_english_error()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换我的")
        self.log.info("切换成英语")
        self.log.info("进入关于界面")
        self.log.info("点击APP版本")
        self.assertEqual(r2, "应用版本比较异常！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

