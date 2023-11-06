# -*- coding: utf-8 -*-            
# @Author : ben
# @Time : 2023/11/6 10:33
# 3.导入模块
import requests
from common.logger import Log
# 禁用安全请求警告
import urllib3

urllib3.disable_warnings()
import warnings

warnings.simplefilter("ignore", ResourceWarning)


class Jenkins():
    log = Log()

    def __init__(self,s):
        s = requests.session()  # 全局参数
        self.s = s

    def RtcRelase(self):
        '''释放RTC接口'''
        url = "https://earbuds.dancing-tech.com/api/app/bus/rtcRelease"
        headers = {
            "Accept-Encoding": "gzip",
            "Accept-Language": "zh-CN,zh;q=0.8",
            "User-Agent": "okhttp-okgo/jeasonlzy",
            "Content-Type": "application/x-www-form-urlencoded",
            "ob-channel": "USER_CHANNEL_APP",
            "ob-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJhY2NvdW50SWQiOjMwNDgwODksImFjY291bnROYW1lIjoiMTg5NDgzMDc4NDMiLCJhY2NvdW50VGl0bGUiOiLlpKnlpKnnnaHop4kiLCJhY2NvdW50VHlwZSI6IlVTRVIiLCJhY2NvdW50QXV0aG9yaXR5cyI6IiIsImV4cCI6MjAxMzQ3MzExMiwiaWF0IjoxNjk4MTEzMTEyfQ.-P5xUltaz4CP4ODZMRpnN5w6-Gxda4nKhvlwaZml3lM"
        }
        # get方法其它加个ser-Agent就可以了
        body1 = {
            'userId': '3048089',
            'roomId': 'olacad80383b0b142958ba7dcf6b59e5289',
            'sign': '9C24F5AB97C15A4DCA59FA7EC4E10D61',
            'accountId': '3048089'
        }
        s = requests.session()
        r = s.post(url, headers=headers, data=body1,verify=False)
        # code1 = r.status_code
        # print(code1)
        r1 = r.json()
        r2 = r1['message']
        # print (r.content.decode('utf-8'))
        print(r2)
        return r2


    def uploadImage(self):

        url1 = "https://earbuds.dancing-tech.com/api/app/comment/uploadImage"

        headers1 = {

                "ob-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJhY2NvdW50SWQiOjMwNDgwODksImFjY291bnROYW1lIjoiMTg5NDgzMDc4NDMiLCJhY2NvdW50VGl0bGUiOiLlpKnlpKnnnaHop4kiLCJhY2NvdW50VHlwZSI6IlVTRVIiLCJhY2NvdW50QXV0aG9yaXR5cyI6IiIsImV4cCI6MjAxMzQ3MzExMiwiaWF0IjoxNjk4MTEzMTEyfQ.-P5xUltaz4CP4ODZMRpnN5w6-Gxda4nKhvlwaZml3lM"
            }
        files = {'files': ('1698029451972.jpeg', open(r"D:\1698029451972.jpeg", 'rb'), 'image/jpeg')}
        s = requests.session()
        res1 = s.post(url1, headers=headers1, files=files)
        a = res1.json()
        print(a)
        result = a[0]['id']
        print(result)
        # if u"ss" == result:
        #      print("id符合所需")
        # else:
        #      print("id非我们所需")




if __name__ == "__main__":
    s = requests.session()
    Jenkins(s).RtcRelase()
    Jenkins(s).uploadImage()
