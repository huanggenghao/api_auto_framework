# -*- coding: utf-8 -*-            
# @Author : ben
# @Time : 2023/11/6 10:32

# 3.导入模块
import unittest
import requests
import warnings

from case import login
from case.login import Jenkins
from common.logger import Log
from ddt import ddt, data, unpack, file_data


@ddt
class Test(unittest.TestCase):
    log = Log()
    def setUp(self):
        warnings.simplefilter("ignore", ResourceWarning)
        s = requests.session()
        self.jenkins = Jenkins(s)

    def test_01_rtcRelease(self):
        '''释放抢麦测试用例'''
        self.log.info("--------------start-------------")
        jk = Jenkins(self)
        r2 = jk.RtcRelase()
        # t = self.jenkins.RtcRelase()
        self.log.info("先释放当前麦克风")
        self.log.info("判断是否抢麦成功")
        self.assertEqual(r2, "成功",msg='释放麦克风接口成功')  # 拿结果断言
        self.log.info("--------------end-------------")

    def test_02_uploadImage(self):
        '''上传图片测试用例'''
        jk1 = Jenkins(self)
        result = jk1.uploadImage()
        if u"ss" == result:
             print("id符合所需")
        else:
             print("id非我们所需")

    def test_03_countUnreadNotifications(self):
        '''获取通知中心测试用例'''
        jk2 = Jenkins(self)
        result = jk2.check_countUnreadNotifications()
        print(result)


    @data({"name": "peter", "age": 18, "addr": "chengdu"}, {"name": "lily", "age": 19, "addr": "chengdu"})
    @unpack
    # @unpac拆分，相当于把数据的最外层结构去掉，data装饰器传过来的数据进行拆分++++++++++++++++++++++++++++++++++++++
    def test_07(self, name, age, addr):
        print(name, age, addr)
        # peter 18 chengdu
        # lily 19 chengdu
    @file_data("./data/config.json")
    def test_10(self,**testdata):# **testdata：将提取到的数据存放在空字典testdata中
        # 再从字典testdata中单独提取参数
        name = testdata['name']
        age = testdata['age']
        addr = testdata['addr']
        print(name, age, addr)





# if __name__ == "__main__":
#     unittest.main()

