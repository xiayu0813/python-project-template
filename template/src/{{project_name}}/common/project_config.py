# 工程相关信息，统一入口
from pathlib import Path


# 相对于工程根目录的文件夹
src_dir = Path("src")
data_dir = Path("data")
log_dir = Path("log")

def get_project_path() -> Path:
    file_path = Path(__file__).resolve()
    file_dir = file_path.parent
    # 逐级向上找，直到找到包含src目录的路径
    while file_dir != file_dir.parent:
        if (file_dir / src_dir).exists():
            return file_dir
        file_dir = file_dir.parent
    raise RuntimeError("Project root directory not found.")

# 相对于源码的文件夹
file_path = Path(__file__).resolve()
common_path = file_path.parent                # common 文件夹
source_path = common_path.parent              # common 的上一级文件夹

# 绝对路径
project_path = get_project_path()
project_name = project_path.name
data_path = project_path / data_dir
log_path = project_path / log_dir
src_path = project_path / src_dir


if __name__ == "__main__":
    print(f"file_path: {file_path}")
    print(f"common_path: {common_path}")
    print(f"source_path: {source_path}")
    
    print(f"project_path: {project_path}")
    print(f"data_path: {data_path}")
    print(f"log_path: {log_path}")
    print(f"src_path: {src_path}")
    
    print(f"project_name: {project_name}")