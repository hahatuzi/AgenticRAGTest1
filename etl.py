# 输入和输出文件夹路径
import os

# 输入和输出文件夹路径
input_folder = "西游记白话文"
output_folder = "output"

# 确保输出路径是否存在
os.makedirs(output_folder, exist_ok=True)
for file in os.listdir(input_folder):
    if file.endswith(".txt"):
        # 构建输入和输出文件路径
        input_file = os.path.join(input_folder, file)
        output_file = os.path.join(output_folder, file)

        # 读取文件内容
        with open(input_file, "r",encoding="utf-8") as f:
            lines = f.readlines()
        #     去掉每行的前后空格
        lines = [line.strip() for line in lines]
        # 创建新的文件名
        new_filename = lines[0] + ".txt"
        output_file_path = os.path.join(output_folder, new_filename)
        # 替换内容第一行
        lines[0] = new_filename

        # 将修改后的内容写入输出文件中
        with open(output_file_path, "w",encoding="utf-8") as f:
            f.write("\n".join(lines) + '\n')

print("Done")