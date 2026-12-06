# pairwise-ai-task-concurrency

## 领域

应用开发

## 主题

AI 任务队列并发控制

## 说明

调度按槽位、排队按先进先出、重试按去重。

## 目录

- `ai/__init__.py`
- `ai/taskqueue.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_taskqueue.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
