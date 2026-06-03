#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试S3上传功能 - TDD模式
测试目标：验证能否将1.txt上传到S3存储桶 jiangjimjim
"""
import unittest
import time
import signal
import sys
import os
from dotenv import load_dotenv  # 导入dotenv用于加载.env文件

# 自动加载.env文件中的环境变量
load_dotenv()

BUCKET_NAME = "jiangjimjim"
REGION = "us-east-2"
FILE_NAME = "1.txt"
TIMEOUT_SECONDS = 30


class TimeoutError(Exception):
    """超时异常"""
    pass


def timeout_handler(signum, frame):
    """信号处理器，用于实现超时功能"""
    raise TimeoutError(f"操作超时，超过了 {TIMEOUT_SECONDS} 秒")


class TestS3Upload(unittest.TestCase):
    """测试S3上传功能"""

    def setUp(self):
        """测试前设置：验证文件存在"""
        self.file_path = os.path.join(os.path.dirname(__file__), FILE_NAME)
        if not os.path.exists(self.file_path):
            self.skipTest(f"测试文件 {self.file_path} 不存在，跳过测试")

    def test_file_exists(self):
        """测试1：验证1.txt文件存在"""
        self.assertTrue(os.path.exists(self.file_path), f"文件 {self.file_path} 应该存在")
        print(f"✓ 文件 {self.file_path} 存在")

    def test_upload_with_timeout(self):
        """测试2：测试上传功能（带超时机制）"""
        # 设置超时信号处理
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(TIMEOUT_SECONDS)  # 设置30秒超时

        try:
            # 导入boto3库，用于S3操作
            import boto3
            from botocore.exceptions import ClientError, NoCredentialsError

            # 打印测试开始信息
            print(f"\n开始S3上传测试...")
            print(f"Bucket: {BUCKET_NAME}")
            print(f"区域: {REGION}")
            print(f"文件: {self.file_path}")

            # 创建S3客户端，使用硬编码的区域
            s3_client = boto3.client("s3", region_name=REGION)

            # 打开文件并上传到S3
            with open(self.file_path, "rb") as file_data:
                # upload_fileobj方法：上传文件对象到S3
                # 参数1: file_data - 文件对象
                # 参数2: BUCKET_NAME - 存储桶名称
                # 参数3: FILE_NAME - S3中的对象键名
                s3_client.upload_fileobj(file_data, BUCKET_NAME, FILE_NAME)

            print(f"✓ 成功上传 {FILE_NAME} 到 S3 存储桶 {BUCKET_NAME}")
            signal.alarm(0)  # 取消超时信号

        except TimeoutError as e:
            self.fail(f"上传操作超时: {e}")
        except NoCredentialsError:
            self.fail("AWS凭证未配置，请配置AWS_ACCESS_KEY_ID和AWS_SECRET_ACCESS_KEY环境变量")
        except ClientError as e:
            self.fail(f"S3客户端错误: {e}")
        except Exception as e:
            self.fail(f"上传失败: {e}")
        finally:
            signal.alarm(0)  # 确保取消超时信号


if __name__ == "__main__":
    # 运行测试
    unittest.main(verbosity=2)