from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("meihuayishu")  # 注意改成全小写
except PackageNotFoundError:
    __version__ = "unknown"