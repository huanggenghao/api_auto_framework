# -*- coding: utf-8 -*-            
# @Author : ben
# @Time : 2024/7/23 10:32

# 3.导入模块
import unittest
import requests
import warnings

from ddt import ddt

from case.login import Jenkins
from case.register import register_code_fail, register_code_null, register_phone_repeat, repeat_code, \
    Jp_register_code_fail, Jp_get_email_code, Jp_email_repeat, Jp_email_maxtime, email_repeat_code, \
    email_pwd_reset_isregister, email_pwd_reset_get_code, email_pwd_reset_repeat_code, \
    pwd_reset_phone_isregister, pwd_reset_get_code, pwd_reset_repeat_code
from common.logger import Log


class TestJenkins(unittest.TestCase):
    log = Log()

    def setUp(self):
        warnings.simplefilter("ignore", ResourceWarning)
        s = requests.session()
        self.jenkins = Jenkins(s)

    def test_check_login_passage_error(self):
        '''验证错误的密码登陆'''
        self.log.info("--------------start-------------")
        try:
            r2 = self.jenkins.check_login_passage_error()
            # print(type(r2))
            self.log.info("先输入手机号码")
            self.log.info("再输入错误密码")
            self.assertEqual(str(r2), "20006", msg='错误密码测试用例不通过')
        except Exception as E:
            self.fail(f"Test failed: {E}")
        finally:
            self.log.info("--------------end-------------")

    def test_check_login_passage_null(self):
        '''验证空密码登陆'''
        self.log.info("--------------start-------------")
        jk = Jenkins(self)
        r2 = jk.check_login_passage_null()
        self.log.info("先输入手机号码")
        self.log.info("再输入空密码")
        self.assertEqual(str(r2), "10010",msg='空密码测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_check_login_passage_exist(self):
        '''验证未注册手机号码登陆'''
        self.log.info("--------------start-------------")
        jk = Jenkins(self)
        r2 = jk.check_login_passage_exist()
        self.log.info("先输入未注册手机号码")
        self.log.info("再输入正确密码")
        self.assertEqual(str(r2), "40008",msg='未注册手机号码测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_register_code_fail(self):
        '''错误验证码注册手机账号'''
        self.log.info("--------------start-------------")
        r2 = register_code_fail()
        self.log.info("先输入正确的手机号码")
        self.log.info("输入错误的验证码")
        self.log.info("点击注册按钮")
        self.assertEqual(str(r2), "40024",msg='错误验证码注册账号测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_register_code_null(self):
        '''验证未注册手机号码登陆'''
        self.log.info("--------------start-------------")
        r2 = register_code_null()
        self.log.info("先输入未注册手机号码")
        self.log.info("不输入验证码")
        self.log.info("点击注册按钮")
        self.assertEqual(str(r2), "10010",msg='未注册手机号码测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_register_phone_repeat(self):
        '''验证重复手机号码进行注册'''
        self.log.info("--------------start-------------")
        r2 = register_phone_repeat()
        self.log.info("先输入已注册手机号码")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(str(r2), "40030",msg='重复手机号码进行注册测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_register_phone_repeat(self):
        '''验证手机号码格式'''
        self.log.info("--------------start-------------")
        r2 = register_phone_repeat()
        self.log.info("先输入不符合规则手机号码")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(str(r2), "40030",msg='手机号码格式测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_repeat_code(self):
        '''重复获取手机验证码'''
        self.log.info("--------------start-------------")
        r2 = repeat_code()
        r2 = repeat_code()
        self.log.info("先输入符合规则手机号码")
        self.log.info("点击获取验证码按钮")
        self.log.info("再次获取验证码按钮")
        self.assertEqual(str(r2), "40032",msg='重复获取手机验证码测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")



    def test_check_login_passage_success(self):
        '''日本服务器邮箱登陆'''
        self.log.info("--------------start-------------")
        jk = Jenkins(self)
        r2 = jk.check_login_passage_success()
        self.log.info("先输入符合规则邮箱")
        self.log.info("输入正确的密码")
        self.log.info("点击登陆按钮")
        self.assertEqual(str(r2), "0",msg='日本邮箱登陆测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_exchange_country_list(self):
        '''切换日本服务器'''
        self.log.info("--------------start-------------")
        jk = Jenkins(self)
        r2 = jk.exchange_country_list()
        self.log.info("进入国家列表/地区界面")
        self.log.info("输入日本")
        self.log.info("点击搜索按钮")
        self.assertEqual(r2, "日本",msg='切换日本节点测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_Jp_register_code_fail(self):
        '''错误验证码注册邮箱账号'''
        self.log.info("--------------start-------------")
        r2 = Jp_register_code_fail()
        self.log.info("先输入未注册的邮箱")
        self.log.info("输入错误的验证码")
        self.log.info("输入两次一致的密码")
        self.log.info("点击完成注册按钮")
        self.assertEqual(str(r2), "40024", msg='错误验证码注册账号测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_Jp_get_email_code(self):
        '''验证正常获取邮箱验证码'''
        self.log.info("--------------start-------------")
        r2 = Jp_get_email_code()
        self.log.info("先输入未注册的邮箱")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(r2, "Success！", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_Jp_email_repeat(self):
        '''验证已注册邮箱重新去注册'''
        self.log.info("--------------start-------------")
        r2 = Jp_email_repeat()
        self.log.info("先输入已注册的邮箱")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(str(r2), "40030", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_Jp_email_maxtime(self):
        '''验证请求验证码已达上限'''
        self.log.info("--------------start-------------")
        r2 = Jp_email_maxtime()
        self.log.info("先输入未注册的邮箱")
        self.log.info("第5次点击获取验证码按钮")
        self.assertEqual(str(r2), "40045", msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_email_repeat_code(self):
        '''重复获取邮箱验证码'''
        self.log.info("--------------start-------------")
        r2 = email_repeat_code()
        r2 = email_repeat_code()
        self.log.info("先输入符合规则邮箱")
        self.log.info("点击获取验证码按钮")
        self.log.info("再次获取验证码按钮")
        self.assertEqual(str(r2), "40032",msg='重复获取邮箱验证码测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_email_pwd_reset_isregister(self):
        '''未注册的邮箱重置密码'''
        self.log.info("--------------start-------------")
        r2 = email_pwd_reset_isregister()
        self.log.info("先进入重置密码界面")
        self.log.info("输入未注册的邮箱")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(str(r2), "40008",msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_email_pwd_reset_get_code(self):
        '''验证正常获取邮箱验证码'''
        self.log.info("--------------start-------------")
        r2 = email_pwd_reset_get_code()
        self.log.info("先输入已注册的邮箱")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(r2, "Success！", msg='邮箱未注册测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_email_pwd_reset_repeat_code(self):
        '''验证重置密码界面重复获取邮箱验证码'''
        self.log.info("--------------start-------------")
        r2 = email_pwd_reset_repeat_code()
        r2 = email_pwd_reset_repeat_code()
        self.log.info("先输入未注册的邮箱")
        self.log.info("点击获取验证码按钮")
        self.log.info("再次点击获取验证码按钮")
        self.assertEqual(str(r2), "40032", msg='邮箱可以重复获取验证码测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_pwd_reset_phone_isregister(self):
        '''未注册的手机号码重置密码'''
        self.log.info("--------------start-------------")
        r2 = pwd_reset_phone_isregister()
        self.log.info("先进入重置密码界面")
        self.log.info("输入未注册的邮箱")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(str(r2), "40008",msg='测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")


    def test_pwd_reset_get_code(self):
        '''重置密码界面正常获取手机验证码'''
        self.log.info("--------------start-------------")
        r2 = pwd_reset_get_code()
        self.log.info("先输入已注册的手机号码")
        self.log.info("点击获取验证码按钮")
        self.assertEqual(r2, "Success！", msg='手机号码未注册测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_pwd_reset_repeat_code(self):
        '''验证重置密码界面重复获取手机验证码'''
        self.log.info("--------------start-------------")
        r2 = pwd_reset_repeat_code()
        r2 = pwd_reset_repeat_code()
        self.log.info("先输入已注册的手机号码")
        self.log.info("点击获取验证码按钮")
        self.log.info("再次点击获取验证码按钮")
        self.assertEqual(str(r2), "40032", msg='邮箱可以重复获取验证码测试用例不通过')  # 拿结果断言
        self.log.info("--------------end-------------")








if __name__ == "__main__":
    unittest.main()

