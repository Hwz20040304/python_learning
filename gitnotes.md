# Git 常用操作记录

## 1. 检查文件状态
查看哪些文件已经修改，哪些文件需要提交：
```bash
git status
```

## 2. 将更改的文件添加到 Git 仓库
将所有修改过的文件添加到 Git 仓库，准备提交：
```bash
git add .  # 将所有修改过的文件添加到 Git 仓库
```
如果你只想添加某些文件，可以指定文件名：
```bash
git add <filename>  # 只添加特定的文件
```

## 3. 提交更改
提交你的更改，并为提交添加描述信息：
```bash
git commit -m "描述本次更改的内容"
```

## 4. 推送到 GitHub
将本地的更改推送到远程仓库：
```bash
git push origin main  # 推送到 GitHub 仓库的 main 分支
```

## 5. 拉取远程更改并合并
拉取远程仓库的更新，并将其合并到本地仓库（如果分支发生分歧，需要使用 `--allow-unrelated-histories`）：
```bash
git pull origin main  # 拉取远程仓库的 main 分支
```
如果遇到“拒绝合并历史不同”的错误，使用以下命令：
```bash
git pull origin main --allow-unrelated-histories  # 强制合并历史不同的分支
```

## 6. 查看提交历史
查看提交历史，帮助你了解哪些更改已经提交：
```bash
git log --oneline  # 以简洁的方式查看提交历史
```

## 7. 查看本地分支
查看本地的 Git 分支，并确认当前分支：
```bash
git branch  # 查看当前所在的本地分支
```

## 8. 配置 Git 用户信息
如果你没有设置过 Git 用户名和邮箱，或者想修改它们：
```bash
git config --global user.name "你的用户名"
git config --global user.email "你的邮箱"
```

## 9. 解决合并冲突
如果在合并过程中发生冲突，使用以下命令查看有冲突的文件：
```bash
git status  # 查看冲突文件
```
解决冲突后，标记冲突为已解决并提交：
```bash
git add <conflicted-file>  # 添加解决冲突的文件
git commit -m "解决合并冲突"
```

## 10. 配置 Git 缓冲区大小
如果推送失败，提示“RPC failed; HTTP 400”，尝试增加 Git 的缓冲区大小：
```bash
git config --global http.postBuffer 524288000  # 设置为 500 MB
```

## 11. 查看远程仓库信息
查看当前配置的远程仓库信息：
```bash
git remote -v  # 查看远程仓库的 URL
```
