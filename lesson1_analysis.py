import pandas as pd

def lesson1_demo():
    # 构造一个小的 DataFrame（示例数据）
    data = {
        "name": ["Alice", "Bob", "Charlie", "Diana"],
        "age": [25, 30, 35, 40],
        "score": [85, 92, 78, 90],
    }
    df = pd.DataFrame(data)

    # 常用快速检查
    print("=== df.head() ===")
    print(df.head(), end="\n\n")

    print("=== df.info() ===")
    df.info()
    print()

    print("=== df.describe() ===")
    print(df.describe(), end="\n\n")

    # 选列与过滤示例
    print("=== 选取列 'age' ===")
    print(df["age"], end="\n\n")

    print("=== 筛选 age > 30 的行 ===")
    print(df[df["age"] > 30], end="\n\n")

    # 读写 CSV 示例（取消注释后使用）
    # df2 = pd.read_csv("your_data.csv")
    # print(df2.head())
    # df.to_csv("lesson1_output.csv", index=False)

if __name__ == "__main__":
    lesson1_demo()