import requests

from testdate.read_json_file import read_json_file, readyamlPath

def register_code_fail():
    register_url = read_json_file(readyamlPath)['register_url']

    body = read_json_file(readyamlPath)['casedata'][3][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40024:

        return response.json()['code']
    else:

        return f'The code did not meet expectations{response.status_code}'

    # print(response.json()['code'])

def register_code_null():
    register_url = read_json_file(readyamlPath)['register_url']

    body = read_json_file(readyamlPath)['casedata'][4][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 10010:

        return response.json()['code']
    else:

        return f'Code cannot be empty{response.status_code}'

def register_phone_repeat():
    code_url = read_json_file(readyamlPath)['code_url']

    body = read_json_file(readyamlPath)['casedata'][5][2]['reqParam']

    response = requests.post(url=code_url, json=body)

    if response.json()['code'] == 40030:

        return response.json()['code']
    else:

        return f'结果不符合预期{response.status_code}'

def register_check_phone():
    register_url = read_json_file(readyamlPath)['code_url']

    body = read_json_file(readyamlPath)['casedata'][6][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40030:

        return response.json()['code']
    else:

        return f'结果不符合预期{response.status_code}'

def repeat_code():


    register_url = read_json_file(readyamlPath)['code_url']

    body = read_json_file(readyamlPath)['casedata'][7][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40032:

        return response.json()['code']
    else:

        return f'获取验证码时间不符合限制1分钟{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])

def Jp_register_code_fail():
    register_url = read_json_file(readyamlPath)['jp_register']

    body = read_json_file(readyamlPath)['casedata'][10][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40024:

        return response.json()['code']
    else:

        return f'The code did not meet expectations{response.status_code}'

    # print(response.json())

def Jp_get_email_code():
    register_url = read_json_file(readyamlPath)['Jp_code_get']

    body = read_json_file(readyamlPath)['casedata'][11][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['tip'] == 'Success！':

        return response.json()['tip']
    else:

        return f'The code did not meet expectations{response.status_code}'

    # print(response.json(),type(response.json()['tip']))

def Jp_email_repeat():
    register_url = read_json_file(readyamlPath)['Jp_code_get']

    body = read_json_file(readyamlPath)['casedata'][12][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40030:

        return response.json()['code']
    else:

        return f'The code did not meet expectations{response.status_code}'

    # print(response.json())

def Jp_email_maxtime():
    register_url = read_json_file(readyamlPath)['Jp_code_get']

    body = read_json_file(readyamlPath)['casedata'][13][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40045:

        return response.json()['code']
    else:

        return f'The code did not meet expectations{response.status_code}'

    # print(response.json())

def email_repeat_code():


    register_url = read_json_file(readyamlPath)['Jp_code_get']

    body = read_json_file(readyamlPath)['casedata'][14][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40032:

        return response.json()['code']
    else:

        return f'获取验证码时间不符合限制1分钟{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])

def email_pwd_reset_isregister():


    register_url = read_json_file(readyamlPath)['Jp_code_get']

    body = read_json_file(readyamlPath)['casedata'][15][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40008:

        return response.json()['code']
    else:

        return f'该邮箱已注册{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])

def email_pwd_reset_get_code():


    register_url = read_json_file(readyamlPath)['Jp_code_get']

    body = read_json_file(readyamlPath)['casedata'][16][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['tip'] == 'Success！':

        return response.json()['tip']
    else:

        return f'The code did not meet expectations{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])

def email_pwd_reset_repeat_code():


    register_url = read_json_file(readyamlPath)['Jp_code_get']

    body = read_json_file(readyamlPath)['casedata'][17][2]['reqParam']

    response = requests.post(url=register_url, json=body)

    if response.json()['code'] == 40032:

        return response.json()['code']
    else:

        return f'获取验证码时间不符合限制1分钟{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])

def pwd_reset_phone_isregister():


    pwd_reset_url = read_json_file(readyamlPath)['code_url']

    body = read_json_file(readyamlPath)['casedata'][18][2]['reqParam']

    response = requests.post(url=pwd_reset_url, json=body)

    if response.json()['code'] == 40008:

        return response.json()['code']
    else:

        return f'该邮箱已注册{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])

def pwd_reset_get_code():


    pwd_reset_url = read_json_file(readyamlPath)['code_url']

    body = read_json_file(readyamlPath)['casedata'][19][2]['reqParam']

    response = requests.post(url=pwd_reset_url, json=body)

    if response.json()['tip'] == 'Success！':

        return response.json()['tip']
    else:

        return f'The code did not meet expectations{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])

def pwd_reset_repeat_code():


    pwd_reset_url = read_json_file(readyamlPath)['code_url']

    body = read_json_file(readyamlPath)['casedata'][20][2]['reqParam']

    response = requests.post(url=pwd_reset_url, json=body)

    if response.json()['code'] == 40032:

        return response.json()['code']
    else:

        return f'获取验证码时间不符合限制1分钟{response.status_code}'
    # print(response.json())
    #
    # print(response.json()['code'])








if __name__ == "__main__":
    # code_fail = register_code_fail()
    # code_null = register_code_null()
    # phone_repeat = register_phone_repeat()
    # check_phone = register_check_phone()
    # get_code = repeat_code()
    # Jp_code_fail = Jp_register_code_fail()
    # Jp_register_number_unique = Jp_get_email_code()
    # email_repeat = Jp_email_repeat()
    # email_code_maxtime = Jp_email_maxtime()
    # email_repeat_code = email_repeat_code()
    # email_pwd_reset = email_pwd_reset_isregister()
    email_pwd_reset_get_code = email_pwd_reset_get_code()