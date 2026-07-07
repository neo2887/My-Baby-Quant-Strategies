import os
import sys

# 【核心修复：彻底清除可能存在的代理环境变量残留】
os.environ.pop('http_proxy', None)
os.environ.pop('https_proxy', None)
os.environ.pop('all_proxy', None)
os.environ['HTTP_PROXY'] = ''
os.environ['HTTPS_PROXY'] = ''

import akshare as ak
import matplotlib.pyplot as plt

print("正在获取股票数据...")
# 获取平安银行（000001）的历史日K线数据
stock_df = ak.stock_zh_a_hist(symbol="000001", period="daily", start_date="20250101", end_date="20260101", adjust="qfq")

# 打印前5行看看
print(stock_df.head())

# 简单画个收盘价走势图
stock_df['收盘'] = stock_df['收盘'].astype(float)
stock_df.set_index('日期', inplace=True)
stock_df['收盘'].plot(title="Ping An Bank Close Price")
plt.show()