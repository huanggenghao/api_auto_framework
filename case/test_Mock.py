# -*- coding: utf-8 -*-
# @Author : huanggenghao
# @Time : 2024/7/31 15:09
import unittest
from unittest.mock import patch, Mock
import requests

from testdate.read_json_file import read_json_file, readyamlPath


class TestUserRegistrationFlow(unittest.TestCase):


    def setUp(self):
        self.merchantId = "100000000000000000"
        self.account = "15992213991"
        self.password = "abcd1234"
        self.lang = "zh_CN"
        # self.uuid = "yourUUID"  # 可选


    def perform_user_flow(self, operation_type,mock_post):
        # Step 1: 模拟获取验证码的接口返回值
        get_code_url = read_json_file(readyamlPath)['code_url']
        get_code_params = {
            "merchantId": self.merchantId,
            "account": self.account,
            "type": operation_type,  # 注册验证码
            "lang": self.lang,
            # "uuid": self.uuid
        }

        # 模拟获取验证码接口的返回值
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {
            "message": "Verification code sent successfully"
        }

        # 调用获取验证码接口
        get_code_response = requests.post(get_code_url, params=get_code_params)
        self.assertEqual(get_code_response.status_code, 200, "Failed to get verification code")
        confirmation_data = get_code_response.json()
        self.assertIn("message", confirmation_data, "No confirmation message in response")

        # Step 2: 使用模拟的验证码进行注册
        # 模拟返回的验证码值
        verification_code = "mock_verification_code"

        if operation_type == 'REGISTER':

            register_url = read_json_file(readyamlPath)['register_url']
            register_payload = {
            "merchantId": self.merchantId,
            "account": self.account,
            "code": verification_code,
            "password": self.password
            }

            # 模拟注册接口的返回值
            mock_post.return_value.status_code = 201
            mock_post.return_value.json.return_value = {
                "message": "User registered successfully"
            }

            # 调用注册接口
            register_response = requests.post(register_url, json=register_payload)
            self.assertEqual(register_response.status_code, 201, "Failed to register user")
            register_data = register_response.json()
            self.assertIn("message", register_data, "No registration success message in response")
        elif operation_type == 'PWD_RESET':

            reset_password_url = read_json_file(readyamlPath)['reset_password']
            reset_payload = {
                "merchantId": self.merchantId,
                "account": self.account,
                "code": verification_code,
                "password": self.password
            }

            # 模拟重置密码接口的返回值
            mock_post.return_value.status_code = 201
            mock_post.return_value.json.return_value = {
                "message": "User reset password successfully"
            }

            # 调用重置密码接口
            reset_password_url_response = requests.post(reset_password_url, json=reset_payload)
            self.assertEqual(reset_password_url_response.status_code, 201, "Failed to reset password")
            reset_password_url_data = reset_password_url_response.json()
            self.assertIn("message", reset_password_url_data, "No reset password success message in response")
        elif operation_type == 'LOGOFF':
            user_logoff_url = read_json_file(readyamlPath)['user_logoff']
            logoff_payload = {
                "merchantId": self.merchantId,
                "account": self.account,
                "code": verification_code,
                "password": self.password
            }

            # 模拟注销账号接口的返回值
            mock_post.return_value.status_code = 201
            mock_post.return_value.json.return_value = {
                "message": "User logoff account successfully"
            }

            # 调用注销账号接口
            user_logoff_url_response = requests.post(user_logoff_url, json=logoff_payload)
            self.assertEqual(user_logoff_url_response.status_code, 201, "Failed to logoff account")
            user_logoff_url_data = user_logoff_url_response.json()
            self.assertIn("message", user_logoff_url_data, "No logoff account success  in response")
        elif operation_type == 'LOGIN':
            user_LOGIN_url = read_json_file(readyamlPath)['user_logoff']
            LOGIN_payload = {
                "merchantId": self.merchantId,
                "account": self.account,
                "code": verification_code,
                "password": self.password
            }

            # 模拟登陆账号接口的返回值
            mock_post.return_value.status_code = 201
            mock_post.return_value.json.return_value = {
                "message": "User LOGIN account successfully"
            }

            # 调用登陆账号接口
            user_LOGIN_url_response = requests.post(user_LOGIN_url, json=LOGIN_payload)
            self.assertEqual(user_LOGIN_url_response.status_code, 201, "Failed to LOGIN account")
            user_LOGIN_url_data = user_LOGIN_url_response.json()
            self.assertIn("message", user_LOGIN_url_data, "No LOGIN account success  in response")





    @patch('requests.post')
    def test_user_register(self, mock_post):
        '''模拟获取验证码注册账号'''
        self.perform_user_flow("REGISTER",mock_post)

    @patch('requests.post')
    def test_user_reset(self, mock_post):
        '''模拟获取验证码重置账号'''
        self.perform_user_flow("PWD_RESET",mock_post)
    @patch('requests.post')
    def test_user_logoff(self, mock_post):
        '''模拟获取验证码注销账号'''
        self.perform_user_flow("LOGOFF",mock_post)

    @patch('requests.post')
    def test_user_login(self, mock_post):
        '''模拟获取验证码登陆账号'''
        self.perform_user_flow("LOGIN",mock_post)


