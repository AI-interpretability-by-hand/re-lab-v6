# V6 · Comparing architectures under matched training

**跨架构比较与训练条件控制**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#V6) · Python 3.12 · NumPy 2.3.5

从模型 A 到模型 B 的线性映射解释了约 96% 的留出激活方差。沿映射后的方向干预，动作分数却朝相反方向移动。问题出在哪一步？

A linear map from A to B explains about 96% of held-out activation variance. Editing along the transferred direction moves the action score the wrong way. Where did the prediction break?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO r2`。求总残差平方和与逐列中心化后总平方和的比值，再从 1 中减去它。 将 `todo("r2")` 替换为你的表达式。

Find `# TODO r2` in `lab.py`. Compute one minus the ratio of total squared residuals to the total column-centered sum of squares. Replace `todo("r2")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

把格式信号幅度从 10 改到 100，总分和目标分数各怎样变化？

Raise the format amplitude from 10 to 100. Compare pooled and target scores.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
