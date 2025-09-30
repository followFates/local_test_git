import os

env_vars = dict(os.environ)
print(f"环境变量总数: {len(env_vars)}")
print("-" * 50)

for key, value in sorted(env_vars.items()):
    if any(x in key.upper() for x in ['KEY', 'TOKEN', 'PASSWORD']):
        print(f"{key}: [HIDDEN]")
    else:
        if len(value) > 100:
            print(f"{key}: {value[:97]}...")
        else:
            print(f"{key}: {value}")