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
        r2 = self.jenkins.update_user_avatar_success()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改用户头像为空")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_update_user_avatar_null(self):
        '''验证修改用户头像为默认头像'''
        self.log.info("--------------start-------------")
        r2 = self.jenkins.update_user_avatar_success()
        self.log.info("登陆手机账号15992213991")
        self.log.info("切换到个人中心")
        self.log.info("修改用户头像为空")
        self.log.info("点击确定按钮")
        self.assertEqual(r2, "Success", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

