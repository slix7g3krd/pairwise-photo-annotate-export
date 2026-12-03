# pairwise-photo-annotate-export

## 领域

应用开发

## 主题

图片标注与导出

## 说明

坐标按图像空间、马赛克按原图分辨率、撤销按笔画原子。

## 目录

- `mobile/__init__.py`
- `mobile/annotate.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_annotate.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
