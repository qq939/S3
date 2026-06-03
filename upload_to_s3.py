#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 自动加载.env文件中的环境变量
from dotenv import load_dotenv
load_dotenv()
# 这些参数硬编码在文件最上方，便于修改和维护
# 具体使用位置请查看下面的upload_file_to_s3函数

BUCKET_NAME = "jiangjimjim"  # 第35行：S3存储桶名称，从URL提取
REGION = "us-east-2"  # 第36行：AWS区域，从URL提取
FILE_NAME = "1.txt"  # 第38行：要上传的文件名


def upload_file_to_s3():
    """
    简单的S3文件上传函数
    使用boto3库将本地文件上传到AWS S3存储桶
    """
    # 导入boto3库 - AWS SDK for Python，用于操作AWS服务
    import boto3

    # 打印上传信息，方便调试
    print(f"准备上传文件到 S3 存储桶: {BUCKET_NAME}")
    print(f"区域: {REGION}")
    print(f"文件名: {FILE_NAME}")

    # 创建S3客户端
    # boto3.client() - 创建AWS服务的低级别客户端
    # 参数"s3" - 指定要使用的服务，这里是S3
    # region_name=REGION - 指定AWS区域，使用硬编码的us-east-2
    s3_client = boto3.client("s3", region_name=REGION)

    # 打开本地文件
    # open() - Python内置函数，打开文件
    # 参数"rb" - 以二进制读取模式打开
    with open(FILE_NAME, "rb") as file_data:
        # 调用S3客户端的上传方法
        # upload_fileobj() - 将文件对象上传到S3
        # 参数1: file_data - 打开的文件对象
        # 参数2: BUCKET_NAME - 目标存储桶名称（硬编码）
        # 参数3: FILE_NAME - S3中保存的文件名（硬编码）
        s3_client.upload_fileobj(file_data, BUCKET_NAME, FILE_NAME)

    # 上传成功
    print(f"✓ 成功上传 {FILE_NAME} 到 {BUCKET_NAME}")


# 主程序入口
if __name__ == "__main__":
    # 调用上传函数
    upload_file_to_s3()