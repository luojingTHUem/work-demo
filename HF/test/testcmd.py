#!/usr/bin/python
# -*- coding: UTF-8 -*-
import os


def get_env_var(varname, default=None):
    # 读取环境变量，若变量不存在则返回 默认值 'null'
    var = os.getenv(varname, default)
    if not var:
        print('This Envrionment does not exist!')
        return
    return var


if __name__ == '__main__':
    var = get_env_var('PATH')
    paths = var.strip().split(';')
    invalid_paths = []
    for path in paths:
        if not os.path.exists(path):
            invalid_paths.append(path)
            print(path)
